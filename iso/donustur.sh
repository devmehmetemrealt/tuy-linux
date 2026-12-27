#!/bin/bash
# Debian netinst ISO'sunu Tüy kurulum ISO'suna çevirir.
# Kullanım: bash iso/donustur.sh netinst.iso tuy.iso   (önce paket/yap.sh)
set -euo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
IN=$(realpath "$1")
OUT=$(realpath -m "$2")
W=$(mktemp -d)
cd "$W"

get() { xorriso -osirrox on -indev "$IN" -extract "$1" "$2" 2>/dev/null; chmod u+w "$2"; }
get /install.amd/gtk/initrd.gz gtk.gz
get /md5sum.txt md5sum.txt

# 1) Grafik kurulumun logosu: initrd'nin sonuna kendi dosyalarımızı ekle
gunzip -c gtk.gz > gtk.cpio
mkdir ekle
(cd ekle && cpio -idm --quiet --no-absolute-filenames '*usr/share/graphics/*logo*.png' < ../gtk.cpio)
if [ -n "$(find ekle -name '*.png' -type f)" ]; then
  python3 "$REPO/iso/initrd-logo.py" ekle "$REPO/dist/gorsel/tuy-logo.png"
  (cd ekle && find . -name '*.png' -type f | cpio -o -H newc -A -F ../gtk.cpio --owner=0:0 --quiet)
else
  echo "::warning::Kurulum logosu bulunamadı, grafik kurulumda eski logo kalacak"
fi
gzip -9 -c gtk.cpio > gtk.gz

# 2) Kendi açılış menümüz (BIOS: isolinux, UEFI: grub)
ARGS="vga=788 preseed/file=/cdrom/preseed.cfg locale=tr_TR.UTF-8 keymap=tr"
cat > isolinux.cfg <<EOT
path
default vesamenu.c32
prompt 0
timeout 0
menu background tuy.png
menu title Tuy Linux 0.6
menu vshift 12
menu color title 1;37;40 #ffffffff #00000000 none
menu color sel 7;37;40 #ffffffff #ff33405a none
menu color unsel 37;40 #ffcfd7e3 #00000000 none
menu color border 30;40 #00000000 #00000000 none
label grafik
  menu label Tuy Linux Kur (grafik)
  menu default
  kernel /install.amd/vmlinuz
  append $ARGS initrd=/install.amd/gtk/initrd.gz --- quiet splash
label metin
  menu label Tuy Linux Kur (metin)
  kernel /install.amd/vmlinuz
  append $ARGS initrd=/install.amd/initrd.gz --- quiet splash
EOT
cat > grub.cfg <<EOT
if loadfont \$prefix/font.pf2; then
  set gfxmode=auto
  insmod all_video
  insmod gfxterm
  insmod png
  terminal_output gfxterm
  background_image /boot/grub/tuy.png
fi
set color_normal=white/black
set color_highlight=black/light-cyan
menuentry 'Tüy Linux Kur (grafik)' {
  linux /install.amd/vmlinuz $ARGS --- quiet splash
  initrd /install.amd/gtk/initrd.gz
}
menuentry 'Tüy Linux Kur (metin)' {
  linux /install.amd/vmlinuz $ARGS --- quiet splash
  initrd /install.amd/initrd.gz
}
EOT

# 3) Sağlama listesini güncelle
sum() { sed -i "\\|  ./$2\$|d" md5sum.txt; echo "$(md5sum "$1" | cut -d' ' -f1)  ./$2" >> md5sum.txt; }
sum gtk.gz install.amd/gtk/initrd.gz
sum isolinux.cfg isolinux/isolinux.cfg
sum grub.cfg boot/grub/grub.cfg

# 4) ISO'yu açılış kayıtlarını koruyarak yeniden yaz
rm -f "$OUT"
xorriso -indev "$IN" -outdev "$OUT" -volid TUY_LINUX -boot_image any replay \
  -map gtk.gz /install.amd/gtk/initrd.gz \
  -map isolinux.cfg /isolinux/isolinux.cfg \
  -map "$REPO/dist/gorsel/acilis.png" /isolinux/tuy.png \
  -map grub.cfg /boot/grub/grub.cfg \
  -map "$REPO/dist/gorsel/acilis.png" /boot/grub/tuy.png \
  -map "$REPO/iso/preseed.cfg" /preseed.cfg \
  -map "$REPO/dist/tuy-desktop.deb" /tuy/tuy-desktop.deb \
  -map md5sum.txt /md5sum.txt
rm -rf "$W"
