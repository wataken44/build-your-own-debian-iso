#!/usr/bin/env python

""" service.py


"""

import logging
import os
import subprocess
import sys
import time
import urllib.request


logger = logging.getLogger(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__)) + "/"

CHECK_URL_LIST = [
    "http://deb.debian.org/",
    "https://www.debian.org/",
    "https://www.yahoo.co.jp/",
    "https://github.com/",
]
CHECK_INTERVAL = 30
CHECK_COUNT = 16


def main():
    configure_logger()
    wait_for_network()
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


def wait_for_network():
    for x in range(CHECK_COUNT):
        for url in CHECK_URL_LIST:
            logger.info("check connectivity to %s (%d/%d)" % (url, x + 1, CHECK_COUNT))
            req = urllib.request.Request(url, method="HEAD")
            req.add_header("User-Agent", "Mozilla/5.0")

            try:
                _ = urllib.request.urlopen(req, timeout=10)
                logger.info("connected to %s" % url)
                return
            except Exception as e:
                logger.info(str(e))

        time.sleep(CHECK_INTERVAL)

    logger.info(
        "no network connectivity. exit. initial-setup service will run in next reboot"
    )
    sys.exit(0)


def check_done():
    fn = BASE_DIR + "done.txt"

    if os.path.exists(fn):
        logger.info(f"{fn} already exists. exit.")
        sys.exit(0)

    execute(f"touch {fn}")


def run_script():
    fn1 = BASE_DIR + "entrypoint.py"
    fn2 = BASE_DIR + "entrypoint.sh"

    ok = False

    if os.path.exists(fn1):
        ok = execute(f"{sys.executable} {fn1}")
    elif os.path.exists(fn2):
        ok = execute(f"/bin/bash {fn2}")
    else:
        logger.error(f"entrypoint not found({fn1} or {fn2})")

    if not ok:
        logger.error("script exited with rc != 0")
        sys.exit(0)


def self_destruct():
    execute("systemctl disable initial-setup.service")

    fn = "/etc/systemd/system/initial-setup.service"
    if os.path.exists(fn):
        execute(f"rm {fn}")


def reboot():
    execute(f"shutdown -r now")


def execute(cmd):
    logger.info(cmd)
    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)

    logger.info(f"rc: {proc.returncode}\nstdout: {proc.stdout}\nstderr: {proc.stderr}")

    return proc.returncode == 0


if __name__ == "__main__":
    main()
