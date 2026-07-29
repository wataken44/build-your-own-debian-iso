#!/bin/bash

# sample script to setup linux desktop
# you can write your own scripts

# another sample are available at
# https://github.com/wataken44/debian-desktop
# (owners environment)

# update and upgrade 
apt update
apt dist-upgrade -y


# desktop environment
# you can install packages from debian repository
# this sample uses xfce4

## install packages
apt install -y lightdm lightdm-gtk-greeter xfce4 xfce4-goodies
## enable lightdm
systemctl enable lightdm


# browser
# you can also add repository from other source
# this sample uses firefox

## we need wget
apt install -y wget

## install firefox
## https://support.mozilla.org/en-US/kb/install-firefox-linux
install -d -m 0755 /etc/apt/keyrings

wget -q https://packages.mozilla.org/apt/repo-signing-key.gpg -O- | tee /etc/apt/keyrings/packages.mozilla.org.asc > /dev/null

tee /etc/apt/sources.list.d/mozilla.sources > /dev/null << EOF
Types: deb
URIs: https://packages.mozilla.org/apt
Suites: mozilla
Components: main
Signed-By: /etc/apt/keyrings/packages.mozilla.org.asc
EOF

tee /etc/apt/preferences.d/mozilla > /dev/null << EOF
Package: *
Pin: origin packages.mozilla.org
Pin-Priority: 1000
EOF

apt update
apt install -y firefox


# editor
# you can install into users app
# this sample uses Zed editor

## get zed install script
mkdir -p /tmp/zed-install
wget https://zed.dev/install.sh -O /tmp/zed-install/install.sh
chmod 755 /tmp/zed-install/install.sh

## get username
LOGIN_USERNAME=$(ls --color=never -1 /home/ | head -n 1)

## run script as LOGIN_USERNAME
sudo -u $LOGIN_USERNAME sh /tmp/zed-install/install.sh

## cleanup
rm -rf /tmp/zed-install


# japanese environment sample
if [ "$LANG" = "ja_JP.UTF-8" ]; then
    apt install -y fcitx5 fcitx5-configtool fcitx5-mozc fcitx5-frontend-all fonts-noto-cjk fonts-noto-color-emoji
fi

# other config sample
LANG=C.UTF-8 sudo -i -u $LOGIN_USERNAME xdg-user-dirs-update --force


# reboot
shutdown -r now
