#!/usr/bin/env python

""" copy_from_base_iso.py


"""

import os
import sys

from common import (
    ISOROOT_DIR,
    MOUNT_DIR,
    WORK_DIR,
    configure_logger,
    execute,
    is_root_or_die,
)


def main():
    if len(sys.argv) != 2:
        sys.exit(1)

    configure_logger()
    is_root_or_die()

    setup_work_dir()

    filename = sys.argv[1]

    mount_iso(filename)
    copy_files()
    unmount_iso()


def setup_work_dir():
    if os.path.exists(WORK_DIR):
        execute(f"rm -rf {WORK_DIR}")

    execute(f"mkdir -p {WORK_DIR} {MOUNT_DIR}")


def mount_iso(filename):
    execute(f"mount {filename} {MOUNT_DIR}")


def copy_files():
    execute(f"cp -a -r {MOUNT_DIR} {ISOROOT_DIR}")


def unmount_iso():
    execute(f"umount {MOUNT_DIR}")


if __name__ == "__main__":
    main()
