#!/usr/bin/env python

""" unpack_iso.py


"""

import os
import sys

from common import ISOROOT_DIR, configure_logger, execute, is_root_or_die


def main():
    if len(sys.argv) != 2:
        sys.exit(1)

    configure_logger()
    is_root_or_die()

    setup_isoroot_dir()

    filename = os.path.abspath(sys.argv[1])

    unpack_iso(filename)


def setup_isoroot_dir():
    if os.path.exists(ISOROOT_DIR):
        execute(f"rm -rf {ISOROOT_DIR}")

    execute(f"mkdir -p {ISOROOT_DIR}")


def unpack_iso(filename):
    execute(f"xorriso -osirrox on -indev {filename} -extract / {ISOROOT_DIR}")


if __name__ == "__main__":
    main()
