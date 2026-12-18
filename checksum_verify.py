"""Verify SHA-256 release manifests."""
import argparse
import hashlib
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        lines = args.manifest.read_text(encoding="utf-8").splitlines()
        entries = []
        for line in lines:
            match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *](.+)", line)
            if not match:
                raise ValueError(f"invalid manifest line: {line!r}")
            entries.append(match.groups())
        if not entries:
            raise ValueError("empty manifest")
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))
    failed = False
    for expected, filename in entries:
        try:
            digest = hashlib.sha256()
            with open(filename, "rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            ok = digest.hexdigest() == expected.lower()
        except OSError:
            ok = False
        print(f"{filename}: {'OK' if ok else 'FAILED'}")
        failed |= not ok
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
