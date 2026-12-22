#!/usr/bin/env python3
"""Copy the pre-rendered corgi scene to the output directory (stdlib only)."""
import os
import shutil


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "scene.png"),
                    os.path.join(dest_dir, "entry.png"))


if __name__ == "__main__":
    main()
