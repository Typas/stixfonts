#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = [
#     "appdirs==1.4.4",
#     "attrs==25.3.0",
#     "axisregistry==0.4.12",
#     "booleanoperations==0.9.0",
#     "brotli==1.1.0",
#     "cffsubr==0.3.0",
#     "fontMath==0.9.4",
#     "fonttools[ufo,woff]==4.56.0",
#     "fs==2.4.16",
#     "protobuf==3.20.3",
#     "psautohint==2.4.0",
#     "pyclipper==1.3.0.post6",
#     "pyyaml==6.0.2",
#     "setuptools==80.10.2",
#     "six==1.17.0",
#     "skia-pathops==0.8.0.post2",
#     "ttfautohint-py==0.5.1",
#     "ufo2ft==3.4.2",
#     "ufoLib2==0.17.1",
#     "uharfbuzz==0.46.0",
#     "zopfli==0.2.3.post1",
# ]
# ///
"""Build the STIX Two fonts via the Tiro builder.

Self-contained replacement for the stale build.sh. Run with: `uv run build.py`
"""

import sys
from argparse import ArgumentParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = ArgumentParser(description="Build the STIX Two fonts.")
    parser.add_argument(
        "project",
        nargs="?",
        default=str(ROOT / "STIXbuild.yml"),
        help="Tiro project YAML file (default: STIXbuild.yml).",
    )
    parser.add_argument("-q", "--quiet", action="store_true", help="Be quiet.")
    options = parser.parse_args()

    sys.path.insert(0, str(ROOT / "tools"))
    import tirobuild

    args = [options.project]
    if options.quiet:
        args.append("--quite")
    return tirobuild.main(args) or 0


if __name__ == "__main__":
    sys.exit(main())
