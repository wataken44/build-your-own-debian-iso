Build your own Debian iso
=============================

## 概要

Debianの公式isoをカスタマイズして、OSインストールとインストール後の設定を自動化します。
Linuxデスクトップを試行する際の「OSインストールを開始してから環境構築を終えるまで」の時間を短縮します。

## 背景

Linuxデスクトップの環境構築は時間がかかります。
- interactiveなOSインストール
    - キーボードや言語の選択
    - パーティション作成
    - ユーザー作成
- インストール後の環境構築
    - ソフトウェアのインストール
        - 特にOSのリポジトリに無いもの
    - 設定変更やdotfileの配置

加えて上のような作業は
- 好みの環境を作るために複数回発生する
- 環境構築が終わっていないLinuxデスクトップ上で行う必要がある

こういったpain pointを解消することを目的としています。

## 方式

Debianの公式isoに以下を埋め込む
- preseed.cfg: Debian Installerの応答ファイル
- 






## Links

- [Debian -- Debian-Installer](https://www.debian.org/devel/debian-installer/index.en.html) Debian 公式isoのダウンロード先。
    - [Index of /cdimage/daily-builds/daily/arch-latest/amd64/iso-cd](https://cdimage.debian.org/cdimage/daily-builds/daily/arch-latest/amd64/iso-cd/)
        - debian-testing-amd64-netinst.iso このプロジェクトで利用するiso
- [Appendix B. Automating the installation using preseeding](https://www.debian.org/releases/testing/amd64/apb.en.html) preseed.cfgのドキュメント([日本語版](https://www.debian.org/releases/testing/amd64/apb.ja.html))
- [wataken44/debian-desktop](https://github.com/wataken44/debian-desktop) wataken44が利用しているセットアップ用スクリプト

