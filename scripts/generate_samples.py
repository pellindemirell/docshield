"""Generate only fictional, checksum-invalid public identifiers. Never query registries."""
import json
import math
from pathlib import Path
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / "assets/fonts/NotoSans-Regular.ttf"
SEED = 20261201


def transform_box(box, scale):
    return {k: int(math.floor(v * scale) if k in ("x1", "y1") else math.ceil(v * scale))
            for k, v in box.items()}


def generate():
    samples = []
    variants = ["clean", "clean", "spaced", "blurred", "low_resolution",
                "exif", "rotated", "multiline", "punctuation", "negative"]
    templates = ["Müşteri formu", "Örnek fatura", "Destek mesajı", "Belge paylaşımı"]
    for index in range(40):
        split = "development" if index < 20 else "holdout"
        seed = SEED + index if split == "development" else SEED + 10000 + index
        rng = random.Random(seed)
        variant = variants[index % len(variants)]
        sample_id = f"sample-{index + 1:02d}"
        public = index < 5
        folder = "public" if public else "fixtures"
        image = Image.new("RGB", (1200, 800), "#ffffff")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype(str(FONT), 27)
        small = ImageFont.truetype(str(FONT), 21)
        heading = ImageFont.truetype(str(FONT), 40)
        draw.rectangle((0, 0, 1200, 12), fill="#087F8C")
        draw.text((64, 48), "DOCSHIELD / KURGUSAL ÖRNEK", fill="#172B45", font=small)
        draw.text((64, 105), templates[index // 10], fill="#172B45", font=heading)
        draw.text((64, 178), "Yalnız test içindir. Gerçek kişi veya hesap bilgisi değildir.", fill="#475569", font=small)
        annotations = []
        fields = [
            ("tckn", "T.C. Kimlik:", "10000000000"),
            ("iban_tr", "IBAN:", "TR00 0000 0000 0000 0000 0000 00"),
            ("phone_tr", "Telefon:", "+90 (555) 010 20 30"),
            ("email", "E-posta:", f"ornek{rng.randrange(10, 99)}@example.org"),
        ]
        if variant == "negative":
            fields = []
            draw.text((64, 285), "Tarih: 01.12.2026    Fatura: 202612011234", fill="#172B45", font=font)
            draw.text((64, 355), "Bu belgede tespit edilecek hassas alan yok.", fill="#172B45", font=font)
        for row, (kind, label, value) in enumerate(fields):
            x, y = 300 + rng.randrange(-16, 17), 270 + row * 80
            draw.text((64, y), label, fill="#475569", font=font)
            if variant == "spaced" and kind == "tckn":
                value = "100 000 000 00"
            parts = [value]
            if variant == "multiline" and kind == "email":
                parts = [value.split("@")[0], "@example.org"]
            if variant == "punctuation":
                parts = ["(" + value + ");"]
            boxes = []
            for part_index, part in enumerate(parts):
                py = y + part_index * 35
                left, top, right, bottom = draw.textbbox((x, py), part, font=font)
                draw.text((x, py), part, fill="#172B45", font=font)
                boxes.append(dict(x1=left, y1=top, x2=right, y2=bottom))
            annotations.append({"kind": kind, "boxes": boxes})
        draw.line((64, 675, 1136, 675), fill="#D5DFE8", width=2)
        draw.text((64, 707), "KURGU · Kimlik ve IBAN checksum değerleri bilerek geçersizdir.", fill="#475569", font=small)
        if variant == "blurred":
            image = image.filter(ImageFilter.GaussianBlur(1.5))
        if variant == "low_resolution":
            image = image.resize((600, 400), Image.Resampling.LANCZOS)
            for entry in annotations:
                entry["boxes"] = [transform_box(b, .5) for b in entry["boxes"]]
        if variant == "rotated":
            image = image.transpose(Image.Transpose.ROTATE_90)
            for entry in annotations:
                entry["boxes"] = [dict(x1=b["y1"], y1=1200-b["x2"], x2=b["y2"], y2=1200-b["x1"]) for b in entry["boxes"]]
        suffix = ".jpg" if variant == "exif" else ".png"
        relative = f"{folder}/{sample_id}{suffix}"
        destination = ROOT / "data/sample" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        width, height = image.size
        if variant == "exif":
            exif = Image.Exif()
            exif[274] = 6
            exif[315] = "DocShield synthetic generator"
            image.transpose(Image.Transpose.ROTATE_90).save(destination, quality=94, exif=exif)
        else:
            image.save(destination)
        samples.append(dict(sample_id=sample_id, title=f"{templates[index // 10]} · {variant}",
                            image_path=relative, width=width, height=height, expected=annotations,
                            variant=variant, seed=seed, split=split, public=public))
    manifest = {"version": 1, "seed": SEED, "samples": samples}
    (ROOT / "data/sample/manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(samples)} fictional samples; public={sum(s['public'] for s in samples)}")


if __name__ == "__main__":
    generate()
