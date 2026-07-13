import os
import sys
import configparser
import logging

logger = logging.getLogger(__name__)

ROOT_DIR = os.path.abspath(os.path.dirname(__file__) + "/../../") + "/"
SCRIPTS_DIR = ROOT_DIR + "scripts/"
INJECTS_DIR = ROOT_DIR + "injects/"
WORK_DIR = "/tmp/byodi-work/"
MOUNT_DIR = WORK_DIR + "cdrom/"
ISOROOT_DIR = WORK_DIR + "isoroot/"

DEFAULT_XORRISO_OPTION = "-as mkisofs -r -V 'custom debian' -R -J -joliet-long -b isolinux/isolinux.bin -c isolinux/boot.cat -boot-load-size 4 -boot-info-table -no-emul-boot -eltorito-alt-boot -e boot/grub/efi.img -no-emul-boot"


def is_root():
    return os.getuid() == 0


def is_root_or_die():
    if is_root():
        return

    logger.error("need to be root")
    sys.exit(1)


def configure_logger():
    fmt = "%(asctime)s [%(levelname)s] %(message)s"
    logging.basicConfig(format=fmt, level=logging.INFO)


def execute(cmd):
    logging.info(cmd)
    os.system(cmd)


def get_xorriso_option():
    opt = os.environ.get("XORRISO_OPTION")
    if opt is not None:
        return opt
    else:
        return DEFAULT_XORRISO_OPTION
