# Cara Pasang — GTA VI-Inspired HUD di GTA V Android

Alat yang dibutuhkan:
- Aplikasi **OpenIV GTA V Mods** (Mod & DLC Loader, pakai Shizuku)
- File `.oiv` Legacy v2.8.2 dan LoadingScreens v2.8.2 dari rilis asli

## Cara 1 — Impor .oiv langsung (paling mudah, terverifikasi)

Ini cara yang sudah terbukti berhasil di Android (POCO X6 5G, Android 17, 10 Desember 2026). Importer OpenIV Android otomatis memetakan jalur `x64` ke `android`, mendaftarkan DLC pack, dan menaikkan pool `gameconfig.xml`.

### 1. Unduh 2 file .oiv

Dari rilis asli:

```
https://github.com/Geckomacabre/GTA-VI-Inspired-HUD/releases/tag/v2.8.2
```

- `GTA-VI-Inspired-HUD-2.8.2-Legacy.oiv` (111 MB) — HUD utama
- `GTA-VI-Inspired-HUD-2.8.2-LoadingScreens-Legacy.oiv` (11,8 MB) — loading screen gaya GTA VI

### 2. Impor lewat OpenIV Android

- Impor file `.oiv` Legacy dulu lewat menu impor mod di aplikasi OpenIV.
- Impor file `.oiv` LoadingScreens dengan cara yang sama.
- Tunggu sampai selesai. Log impor yang berhasil antara lain:
  - `Patched RPF x64/64 -> android: dlc.rpf`
  - `Updated RPF: update.rpf`
  - `Already in dlclist.xml: dlcpacks:/vihud/` (dan vihudfonts, vihudanims)
  - `Tuned gameconfig.xml`
  - `Saved update.rpf`

### 3. Main

Di aplikasi OpenIV GTA V Mods, tekan **Enable Mods & Launch Game**.

---

## Cara 2 — Manual (kalau impor .oiv tidak bisa)

Kalau aplikasi OpenIV tidak bisa impor `.oiv`, pasang manual dengan cara di bawah. File `.oiv` itu arsip ZIP — ekstrak isinya. Daftar file biner dan tujuannya ada di `FILE-BINER.md`.

Alat tambahan: aplikasi **OpenIV RPF Editor** (untuk edit `update.rpf`).

### 1. Edit update.rpf (pakai OpenIV RPF Editor)

Buka file ini di RPF Editor:

```
.../files/game/mods/update/update.rpf
```

Jangan sentuh `update2.rpf`.

#### a. Start screen + loading screen GTA VI

Masukkan file-file ini ke dalam `update.rpf`, tepatnya ke `android/data/cdimages/scaleform_frontend.rpf` (di Android jalurnya `android`, bukan `x64`):

Dari `.oiv` utama (`content/startscreen/`):
```
game_stream.gfx
```

Dari `.oiv` LoadingScreens (`content/startscreen/`) — ini yang bikin loading screen jadi gaya GTA VI:
```
landing_page.gfx
loadingscreen_startup.gfx
loadingscreen_newgame.gfx
gtav_online.gfx
viload_0.ytd
viload_1.ytd
viload_2.ytd
viload_3.ytd
viload_4.ytd
viload_5.ytd
viload_6.ytd
viload_7.ytd
viload_8.ytd
viload_9.ytd
viload_10.ytd
viload_11.ytd
viload_logo.ytd
```

Total 17 file loading screen (sekitar 13 MB). Semuanya masuk ke `scaleform_frontend.rpf` yang sama.

#### b. Frontend (radar GTA disembunyikan, HUD yang gambar minimap)

Ganti file ini di `update.rpf` dengan file dari repo ini:

```
common/data/ui/frontend.xml  <-  mods/update/files/frontend.xml
```

#### c. Gameconfig (naikkan pool)

Edit `common/data/gameconfig.xml` di dalam `update.rpf`. Ubah nilai pool ini:

```
MetaDataStore   -> 4000
ExprDictStore   -> 400
TxdStore        -> 150000
DwdStore        -> 30000
MaxExtraPedModelInfos -> 600
```

#### d. Daftarkan 3 DLC pack

Edit `common/data/dlclist.xml` di dalam `update.rpf`. Tambahkan baris ini:

```xml
<Item>dlcpacks:/vihud/</Item>
<Item>dlcpacks:/vihudfonts/</Item>
<Item>dlcpacks:/vihudanims/</Item>
```

### 2. Taruh DLC pack

Salin 3 folder ini dari `.oiv` (`content/dlcpacks/`) ke folder mods:

```
mods/dlcpacks/vihud/
mods/dlcpacks/vihudfonts/
mods/dlcpacks/vihudanims/
```

### 3. Taruh scripts

Salin isi `content/scripts/` dari `.oiv` ke folder scripts game:

```
scripts/GTA6Hud.dll
scripts/GTA6Hud.ini
scripts/ViMinimap.dll
scripts/ViExtras.dll
scripts/ViExtras.ini
scripts/ViWasted.dll
scripts/ViWasted.ini
scripts/ViCustoms.dll
scripts/ViCustoms.ini
scripts/ViCrouch.dll
scripts/ViCrouch.ini
scripts/ViSwitch.dll
scripts/MiniMap.levels
scripts/MiniMap.heights
scripts/MiniMap.water
scripts/MiniMap.settings
scripts/Hud/            (folder art, suara, data)
scripts/LemonUI.SHVDN3.dll
```

File `.ini` dan `MiniMap.settings` sudah ada di repo ini (`mods/scripts/`), jadi bisa langsung dipakai.

### 4. Taruh file .asi

Salin dari `.oiv` (`content/`):

```
ViMinimap.asi
ViPreload.asi
```

Taruh di samping file game (sesuai lokasi yang dipakai aplikasi mod loader kamu).

### 5. Jalankan game

Di aplikasi OpenIV GTA V Mods:
- Pastikan **OpenIV Support (mods/ folder)** tercentang.
- Tekan **Enable Mods & Launch Game**.

---

## Kalau game crash / HUD tidak muncul

- Pastikan bahasa game **English**.
- Pastikan 3 DLC pack terdaftar di `dlclist.xml` dan foldernya ada di `mods/dlcpacks/`.
- Pastikan pool di `gameconfig.xml` sudah dinaikkan.
- Coba matikan mod lain dulu (tekan **Disable Mods** untuk clean launch, lalu aktifkan lagi).
- Kalau crash beberapa detik setelah loading atau saat lagu pertama jalan, pastikan `ViPreload.asi` ada di tempatnya.

## Catatan

- File `.asi` dan `.dll` Script Hook V .NET ikut terimpor bersama `.oiv`, tapi tidak akan jalan di Android (Script Hook V tidak ada di Android). Yang jalan: DLC pack, start screen, loading screen GTA VI, frontend, dan registrasi DLC.
- Save game tidak disentuh mod ini.
- Jangan sentuh `update2.rpf`.
