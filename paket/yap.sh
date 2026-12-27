#!/bin/bash
# tuy-desktop.deb paketini üretir: bash paket/yap.sh
set -euo pipefail
cd "$(dirname "$0")/.."
W=$(mktemp -d)
chmod 755 "$W"
cp -r paket/kok/. "$W/"
mkdir -p "$W/DEBIAN" "$W/usr/share/backgrounds/tuy" "$W/usr/share/pixmaps" dist/gorsel
python3 branding/ciz.py dist/gorsel
cp dist/gorsel/{gece,safak,orman}.png "$W/usr/share/backgrounds/tuy/"
cp dist/gorsel/tuy-logo.png "$W/usr/share/pixmaps/"
cp dist/gorsel/plymouth-logo.png "$W/usr/share/plymouth/themes/tuy/logo.png"
cp dist/gorsel/plymouth-nokta.png "$W/usr/share/plymouth/themes/tuy/nokta.png"
cp paket/control paket/postinst "$W/DEBIAN/"
# GitHub'a web'den yüklenince çalıştırma izni kaybolabilir, burada veriliyor
find "$W" -type d -exec chmod 755 {} +
find "$W" -type f -exec chmod 644 {} +
chmod 755 "$W"/usr/bin/* "$W"/DEBIAN/postinst
dpkg-deb --root-owner-group --build "$W" dist/tuy-desktop.deb
rm -rf "$W"
