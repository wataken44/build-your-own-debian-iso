#!/usr/bin/env python

""" inject_files.py


"""

import os
import sys
import shutil
import logging

logger = logging.getLogger(__name__)

from common import (
    ISOROOT_DIR,
    INJECTS_DIR,
    configure_logger,
    is_root_or_die,
)


def main():
    configure_logger()
    is_root_or_die()

    inject_files()


def inject_files():
    logger.info(f"inject files from {INJECTS_DIR} to {ISOROOT_DIR}")

    shutil.copytree(INJECTS_DIR, ISOROOT_DIR, dirs_exist_ok=True)


if __name__ == "__main__":
    main()
