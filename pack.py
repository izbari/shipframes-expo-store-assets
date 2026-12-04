"""Package finished portrait store images from an Expo project for fastlane."""
import argparse
import re
import struct
import zipfile
from pathlib import Path


def package(folder, destination, locale):
    if not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,4})?", locale):
        raise ValueError("Use a store locale such as en-US or tr-TR")
    entries = []
    for platform, target in [
        ("ios", f"fastlane/screenshots/{locale}"),
        ("android", f"fastlane/metadata/android/{locale}/images/phoneScreenshots"),
    ]:
        for file in sorted((folder / platform).glob("*.png")):
            with file.open("rb") as image:
                header = image.read(24)
            if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
                raise ValueError(f"Invalid PNG header in {file}")
            w, h = struct.unpack(">II", header[16:])
            if not 0 < w < h:
                raise ValueError(f"Expected a portrait capture in {file}")
            entries.append((file, f"{target}/{file.name}"))
    if not entries:
        raise ValueError("Place PNGs in store-assets/ios or store-assets/android first")
    import tempfile
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as temp:
        staging = Path(temp.name)
    try:
        with zipfile.ZipFile(staging, "w") as archive:
            for file, name in entries:
                archive.write(file, name)
        staging.replace(destination)
    finally:
        staging.unlink(missing_ok=True)
    print(f"{len(entries)} screenshots packaged in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("store-assets"))
    parser.add_argument("--output", type=Path, default=Path("store-assets.zip"))
    parser.add_argument("--locale", default="en-US")
    args = parser.parse_args()
    package(args.input, args.output, args.locale)
