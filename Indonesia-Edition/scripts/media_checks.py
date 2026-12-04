"""Basic media checks; measurements are not platform compliance certification."""
import argparse
import json
from pathlib import Path


def image_info(path):
    try:
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError("Pillow is required for image inspection") from exc
    with Image.open(path) as im:
        return {"width": im.width, "height": im.height, "format": im.format,
                "bytes": Path(path).stat().st_size,
                "note": "Compare with the current Seller Center requirements."}


def video_estimate(text, words_per_second=2.5):
    if words_per_second <= 0:
        raise ValueError("words_per_second must be positive")
    words = len(text.split())
    return {"word_count": words, "estimated_seconds": round(words / words_per_second, 2),
            "note": "Estimate only; time an actual Bahasa Indonesia voiceover."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    img = sub.add_parser("image")
    img.add_argument("path")
    vid = sub.add_parser("video")
    vid.add_argument("text_file")
    vid.add_argument("--wps", type=float, default=2.5)
    a = p.parse_args()
    if a.command == "image":
        result = image_info(a.path)
    else:
        result = video_estimate(Path(a.text_file).read_text(encoding="utf-8"), a.wps)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
