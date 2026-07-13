#!/usr/bin/env python

""" service.py


"""

import sys
import os
import logging

logger = logging.getLogger(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__)) + "/"


def main():
    configure_logger()
    check_done()

    run_script()

    self_destruct()
    reboot()


def configure_logger():
    logging.basicConfig(
        filename=BASE_DIR + "service.log",
        format="%(asctime)s [%(levelname)s] %(message)s",
        level=logging.INFO,
    )


def check_done():
    fn = BASE_DIR + "done.txt"

    if os.path.exists(fn):
        logger.info(f"{fn} already exists. exit.")
        sys.exit(0)

    execute(f"touch {fn}")


def run_script():
    fn1 = BASE_DIR + "entrypoint.py"
    fn2 = BASE_DIR + "entrypoint.sh"

    if os.path.exists(fn1):
        execute(f"{sys.executable} {fn1}")
    elif os.path.exists(fn2):
        execute(f"/bin/bash {fn2}")
    else:
        logger.error(f"entrypoint not found({fn1} or {fn2})")


def self_destruct():
    execute("systemctl disable initial-setup.service")

    fn = "/etc/systemd/system/initial-setup.service"
    if os.path.exists(fn):
        execute(f"rm {fn}")


def reboot():
    execute(f"shutdown -r now")


def execute(cmd):
    logger.info(cmd)
    os.system(cmd)


if __name__ == "__main__":
    main()
