"""Veilnexa Windows launcher: a portable, loopback-only local session."""
from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import os
from pathlib import Path
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import time
from urllib.request import ProxyHandler, build_opener
import webbrowser


ADDRESS = "127.0.0.1"


class _BasicLimit(ctypes.Structure):
    _fields_ = [
        ("process_time", ctypes.c_longlong), ("job_time", ctypes.c_longlong),
        ("flags", wintypes.DWORD), ("min_working_set", ctypes.c_size_t),
        ("max_working_set", ctypes.c_size_t), ("process_count", wintypes.DWORD),
        ("affinity", ctypes.c_size_t), ("priority", wintypes.DWORD),
        ("scheduling", wintypes.DWORD),
    ]


class _JobLimit(ctypes.Structure):
    _fields_ = [
        ("basic", _BasicLimit), ("io", ctypes.c_ulonglong * 6),
        ("memory", ctypes.c_size_t * 4),
    ]


class ProcessJob:
    """Ensure the packaged server and its subprocesses cannot outlive the launcher."""

    def __init__(self):
        self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        self.kernel.CreateJobObjectW.argtypes = (ctypes.c_void_p, wintypes.LPCWSTR)
        self.kernel.CreateJobObjectW.restype = wintypes.HANDLE
        self.kernel.SetInformationJobObject.argtypes = (
            wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD,
        )
        self.kernel.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
        self.kernel.OpenProcess.restype = wintypes.HANDLE
        self.kernel.AssignProcessToJobObject.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
        self.kernel.CloseHandle.argtypes = (wintypes.HANDLE,)
        self.handle = self.kernel.CreateJobObjectW(None, None)
        if not self.handle:
            raise ctypes.WinError(ctypes.get_last_error())
        limits = _JobLimit()
        limits.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not self.kernel.SetInformationJobObject(self.handle, 9, ctypes.byref(limits), ctypes.sizeof(limits)):
            error = ctypes.WinError(ctypes.get_last_error())
            self.close()
            raise error

    def attach(self, pid):
        handle = self.kernel.OpenProcess(0x101, False, pid)  # SET_QUOTA | TERMINATE
        if not handle:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            if not self.kernel.AssignProcessToJobObject(self.handle, handle):
                raise ctypes.WinError(ctypes.get_last_error())
        finally:
            self.kernel.CloseHandle(handle)

    def close(self):
        if self.handle:
            self.kernel.CloseHandle(self.handle)
            self.handle = None


def packaged_paths(root):
    return (
        root / "runtime" / "python.exe",
        root / "app" / "app.py",
        root / "ocr" / "tesseract.exe",
        root / "ocr" / "tessdata",
    )


def packaged_env(ocr, tessdata):
    excluded = ("STREAMLIT_", "PYTHON", "DOCSHIELD_", "TESSDATA_", "TESSERACT_")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(excluded)}
    system_root = Path(env.get("SystemRoot", r"C:\Windows"))
    env.update(
        PATH=os.pathsep.join(map(str, (ocr.parent, system_root / "System32", system_root))),
        DOCSHIELD_MODE="local",
        DOCSHIELD_TESSERACT_CMD=str(ocr),
        TESSDATA_PREFIX=os.path.relpath(tessdata, start=ocr.parent.parent / "app"),
        OMP_THREAD_LIMIT="1",
    )
    return env


def available_port():
    with socket.socket() as sock:
        sock.bind((ADDRESS, 0))
        return sock.getsockname()[1]


def owns_local_listener(port, pid):
    """Read Windows' listener table to avoid opening a racing process's web page."""
    fn = ctypes.WinDLL("iphlpapi", use_last_error=True).GetExtendedTcpTable
    fn.argtypes = (
        ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD), wintypes.BOOL,
        wintypes.ULONG, ctypes.c_int, wintypes.ULONG,
    )
    fn.restype = wintypes.DWORD
    length = wintypes.DWORD()
    for _ in range(3):
        table = ctypes.create_string_buffer(length.value) if length.value else None
        result = fn(table, ctypes.byref(length), False, socket.AF_INET, 3, 0)
        if result == 122:  # ERROR_INSUFFICIENT_BUFFER
            continue
        if result != 0 or table is None:
            raise OSError(int(result), "Windows dinleyici tablosu okunamadı.")
        rows = struct.unpack_from("<I", table)[0]
        for idx in range(rows):
            row = struct.unpack_from("<6I", table, 4 + idx * 24)
            state, ip, raw_port, _, _, owner = row
            if (
                state == 2 and owner == pid and socket.ntohs(raw_port & 0xFFFF) == port
                and struct.pack("<I", ip) == socket.inet_aton(ADDRESS)
            ):
                return True
        return False
    return False


def healthy(port, process, deadline):
    opener = build_opener(ProxyHandler({}))
    while process.poll() is None and time.monotonic() < deadline:
        if owns_local_listener(port, process.pid):
            try:
                with opener.open(f"http://{ADDRESS}:{port}/_stcore/health", timeout=1) as response:
                    if response.status == 200 and response.read(32).strip() == b"ok":
                        return owns_local_listener(port, process.pid)
            except OSError:
                pass
        time.sleep(0.15)
    return False


def stop(process):
    if process.poll() is not None:
        return
    try:
        process.send_signal(signal.CTRL_BREAK_EVENT)
        process.wait(timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        process.kill()
        process.wait(timeout=5)


def serve(root, no_browser):
    python, app, ocr, tessdata = packaged_paths(root)
    if not all(path.is_file() for path in (python, app, ocr, tessdata / "tur.traineddata", tessdata / "eng.traineddata")):
        raise RuntimeError("Bazı program dosyaları eksik. ZIP içeriğinin tamamını yeni bir klasöre çıkartın.")
    # Frozen launcher sets its DLL search directory. Use the child runtime's own DLLs.
    if getattr(sys, "frozen", False):
        if not ctypes.WinDLL("kernel32", use_last_error=True).SetDllDirectoryW(None):
            raise ctypes.WinError(ctypes.get_last_error())
    for _ in range(3):
        port = available_port()
        with tempfile.TemporaryFile() as startup_log, subprocess.Popen(
            [str(python), "-X", "utf8", "-m", "streamlit", "run", str(app),
             # The embedded runtime uses a nonstandard package directory.
             "--global.developmentMode", "false",
             "--server.address", ADDRESS, "--server.port", str(port),
             "--server.headless", "true", "--server.fileWatcherType", "none",
             "--server.enableCORS", "true", "--server.enableXsrfProtection", "true",
             "--server.maxUploadSize", "10", "--browser.gatherUsageStats", "false"],
            cwd=app.parent, env=packaged_env(ocr, tessdata),
            stdin=subprocess.DEVNULL,
            stdout=startup_log if no_browser else subprocess.DEVNULL,
            stderr=subprocess.STDOUT if no_browser else subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
        ) as process:
            job = None
            try:
                job = ProcessJob()
                job.attach(process.pid)
                if not healthy(port, process, time.monotonic() + 45):
                    if no_browser:
                        size = startup_log.seek(0, os.SEEK_END)
                        startup_log.seek(max(0, size - 4096))
                        print(f"Packaged startup attempt failed (code={process.poll()}):", flush=True)
                        print(startup_log.read().decode("utf-8", errors="backslashreplace"), flush=True)
                    continue  # If ownership changed, use a different available port.
                url = f"http://{ADDRESS}:{port}"
                print(f"Veilnexa hazır: {url}", flush=True)
                if not no_browser:
                    try:
                        if not webbrowser.open(url):
                            print("Tarayıcı açılamadı. Yukarıdaki adresi tarayıcıya yapıştırın.")
                    except OSError:
                        print("Tarayıcı açılamadı. Yukarıdaki adresi tarayıcıya yapıştırın.")
                print("Kapatmak için bu pencereye dönüp Enter'a basın.", flush=True)
                try:
                    input()
                except (KeyboardInterrupt, EOFError):
                    pass
                return
            finally:
                try:
                    stop(process)
                finally:
                    if job is not None:
                        job.close()
    raise RuntimeError("Veilnexa başlatılamadı. ZIP içeriğini yeniden çıkartıp tekrar deneyin.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true", help="Yalnız otomatik yerel doğrulama için.")
    args = parser.parse_args()
    if args.no_browser and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    try:
        root = Path(sys.executable).resolve().parent
        serve(root, args.no_browser)
    except (RuntimeError, OSError, subprocess.SubprocessError):
        if not args.no_browser:
            print("Veilnexa açılamadı. ZIP dosyasının tamamını yeni bir klasöre çıkartıp yeniden deneyin.")
            try:
                input("Kapatmak için Enter'a basın.")
            except (KeyboardInterrupt, EOFError):
                pass
        else:
            raise
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
