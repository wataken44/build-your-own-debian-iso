#!/usr/bin/env python

""" pack_iso.py


"""

import os
import sys
import logging

logger = logging.getLogger(__name__)

from common import (
    ISOROOT_DIR,
    configure_logger,
    execute,
    is_root_or_die,
    get_xorriso_option,
)


def main():
    if len(sys.argv) != 2:
        sys.exit(1)

    configure_logger()
    is_root_or_die()

    filename = sys.argv[1]
    pack_iso(filename)


def pack_iso(filename):
    dest = os.path.abspath(filename)

    if os.path.exists(dest):
        execute(f"rm -f {dest}")

    oldcwd = os.getcwd()

    logger.info(f"cd {ISOROOT_DIR}")
    os.chdir(ISOROOT_DIR)

    cmd = "rdfind -makehardlinks true " + ISOROOT_DIR
    execute(cmd)

    cmd = "xorriso " + get_xorriso_option() + " -o " + dest + " ."
    execute(cmd)

    os.chdir(oldcwd)


if __name__ == "__main__":
    main()
