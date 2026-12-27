# Tüy Linux 0.6

Türkçe, hafif, Debian tabanlı masaüstü. Kurulum ISO'su GitHub Actions ile derlenir.

## Derleme
GitHub'da **Actions → Tüy Linux ISO → Run workflow**. Bitince sayfanın altındaki
**Artifacts** bölümünden `tuy-linux-iso` indirilir.

## Kurulum
- Kurulum sırasında **internet gerekir**.
- Disk bölümleme sorulur; gerçek bilgisayarda diski silmeden önce yedek al.

## Klasörler
- `paket/kok/` masaüstü ve uygulamalar (tuy-desktop paketi)
- `iso/` açılış menüsü, kurulum ayarları, ISO dönüştürme
- `test/` uygulama açılış testi
