# HUD Inspiration — GTA VI-Inspired HUD untuk GTA V Android

HUD ala GTA VI untuk GTA V Android (OpenIV). Diadaptasi dari **GTA VI-Inspired HUD v2.8.2** karya Geckomacabre (fork dari FBICat).

- Repo asli: https://github.com/Geckomacabre/GTA-VI-Inspired-HUD
- Rilis yang dipakai: v2.8.2 (Legacy)
- Kredit: Geckomacabre x FBICat. Fan-made, terinspirasi GTA VI. Bukan produk resmi Rockstar Games / Take-Two. Sebagian art HUD berasal dari media resmi GTA VI dan milik Rockstar Games.

## Terverifikasi: .oiv langsung diimpor di OpenIV Android

File `.oiv` dari rilis asli **bisa langsung diimpor lewat aplikasi OpenIV Android** — tidak perlu ekstrak manual atau edit RPF satu-satu. Importer Android otomatis memetakan jalur `x64` ke `android`.

Bukti impor (10 Desember 2026, POCO X6 5G, Android 17):

```
[OK] Patched RPF x64/64 -> android: dlc.rpf (x3)
[OIV] Updated RPF: update.rpf (x2)
[OK] OIV summary: ops=1483 archives=3 xmlPatches=2
[OK] Extracted files: 2961
[OK] Already in dlclist.xml: dlcpacks:/vihud/
[OK] Already in dlclist.xml: dlcpacks:/vihudfonts/
[OK] Already in dlclist.xml: dlcpacks:/vihudanims/
[OK] Tuned gameconfig.xml (41 DLCs)
[OK] Saved update.rpf
[OK] Registered vehicles (2 new): [w__ex__poobag, w__me__slimjim]
```

## Cara pasang (paling mudah)

1. Unduh 2 file `.oiv` dari rilis asli v2.8.2:
   - `GTA-VI-Inspired-HUD-2.8.2-Legacy.oiv` (111 MB) — HUD utama
   - `GTA-VI-Inspired-HUD-2.8.2-LoadingScreens-Legacy.oiv` (11,8 MB) — loading screen gaya GTA VI
2. Impor file `.oiv` Legacy dulu lewat aplikasi OpenIV Android (menu impor mod).
3. Impor file `.oiv` LoadingScreens dengan cara yang sama.
4. Di aplikasi OpenIV GTA V Mods, tekan **Enable Mods & Launch Game**.

Panduan lengkap (termasuk cara manual) ada di `CARA-PASANG.md`.

## Yang ada di repo ini

Paket ringan untuk Android (OpenIV). File teks dan konfigurasi sudah disertakan. File biner (`.rpf`, `.asi`, `.dll`) TIDAK ada di repo ini — unduh dari rilis asli (lihat `FILE-BINER.md`).

```
mods/
  update/files/
    frontend.xml        -> ganti di update.rpf/common/data/ui/frontend.xml
  scripts/
    GTA6Hud.ini         -> folder scripts/
    ViCrouch.ini        -> folder scripts/
    ViExtras.ini        -> folder scripts/
    ViWasted.ini        -> folder scripts/
    ViCustoms.ini       -> folder scripts/
    MiniMap.settings    -> folder scripts/
```

## Catatan

- File `.asi` dan `.dll` Script Hook V .NET ikut terimpor bersama `.oiv`, tapi tidak akan jalan di Android (Script Hook V tidak ada di Android). Yang jalan: DLC pack, start screen, loading screen GTA VI, frontend, dan registrasi DLC.
- Bahasa game harus **English**. Di bahasa lain sebagian teks bisa kosong dan ganti karakter bisa crash.
- Save game tidak disentuh mod ini.
- Jangan sentuh `update2.rpf`.

## Lisensi

Ikuti lisensi repo asli (lihat repo Geckomacabre/GTA-VI-Inspired-HUD). Repo ini hanya adaptasi/paket untuk Android.
