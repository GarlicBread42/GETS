#!/usr/bin/env python3
"""Build the GETS NewGRF using the version from VERSION."""

from pathlib import Path
import os
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
VERSION_FILE = ROOT / "VERSION"
VERSION_PATTERN = re.compile(r"\d+\.\d+(?:\.\d+)?(?:-[0-9A-Za-z.-]+)?\Z")


def read_version() -> str:
    version = os.environ.get("GETS_BUILD_VERSION")
    if version is None:
        version = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not VERSION_PATTERN.fullmatch(version):
        raise ValueError(f"Invalid version in {VERSION_FILE}: {version!r}")
    return version


def main() -> int:
    version = read_version()
    output = ROOT / f"gets{version}.grf"

    subprocess.run(
        [sys.executable, "nml_patcher.py", "-f", "GETS2.pnml", "-o", "GETS2.nml"],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, "nmlc", "GETS2.nml", "-o", output.name],
        cwd=ROOT,
        check=True,
    )
    print(f"Built {output.name}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        raise SystemExit(1)
