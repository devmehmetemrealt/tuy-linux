#!/bin/bash
# Temiz Debian 13 kabında: paket kuruluyor mu, uygulamalar açılıyor mu?
set -euo pipefail
apt-get update
apt-get install -y --no-install-recommends ./dist/tuy-desktop.deb xvfb xauth
export HOME=$(mktemp -d)
cat > /tmp/ac.sh <<'EOT'
fail=0
for app in ag ayarlar duvarkagidi heybe hosgeldin kiler marti masaustu not panel sistem terminal; do
  timeout 8 "tuy-$app" >/tmp/$app.log 2>&1
  code=$?
  if [ "$code" != 124 ] || grep -qE "Traceback|TypeError|Error:" /tmp/$app.log; then
    echo "HATA: tuy-$app (çıkış $code)"; cat /tmp/$app.log; fail=1
  else
    echo "Açıldı: tuy-$app"
  fi
done
exit $fail
EOT
xvfb-run -a dbus-run-session -- bash /tmp/ac.sh
