# HUD Inspiration — GTA VI-Inspired HUD untuk GTA V Android

HUD ala GTA VI untuk GTA V Android (OpenIV). Diadaptasi dari **GTA VI-Inspired HUD v2.8.2** karya Geckomacabre (fork dari FBICat).

- Repo asli: https://github.com/Geckomacabre/GTA-VI-Inspired-HUD
- Rilis yang dipakai: v2.8.2 (Legacy)
- Kredit: Geckomacabre x FBICat. Fan-made, terinspirasi GTA VI. Bukan produk resmi Rockstar Games / Take-Two. Sebagian art HUD berasal dari media resmi GTA VI dan milik Rockstar Games.

## Yang ada di repo ini

Paket ringan untuk Android (OpenIV). File teks dan konfigurasi sudah disertakan. File biner (`.rpf`, `.asi`, `.dll`) TIDAK ada di repo ini — unduh dari rilis asli (lihat `FILE-BINER.md`).

```
mods/
  update/files/
    frontend.xml        -> ganti di update.rpf/common/data/ui/frontend.xml
  scripts/
    GTA6Hud.ini         -> folder scripts/
    ViCrouch.ini        -> folder scripts/
    ViCustoms.ini       -> folder scripts/
    ViExtras.ini        -> folder scripts/
    ViWasted.ini        -> folder scripts/
    MiniMap.settings    -> folder scripts/
```

## Cara pasang (ringkas)

Panduan lengkap ada di `CARA-PASANG.md`.

1. Unduh file biner dari rilis asli v2.8.2 (Legacy `.oiv`, 111 MB + LoadingScreens `.oiv`, 11,8 MB) — daftar file ada di `FILE-BINER.md`.
2. Buka `update.rpf` di OpenIV RPF Editor (Android).
   - Masukkan `game_stream.gfx` ke `x64/data/cdimages/scaleform_frontend.rpf`.
   - **Loading screen GTA VI:** masukkan juga 17 file loading screen (`landing_page.gfx`, `loadingscreen_startup.gfx`, `loadingscreen_newgame.gfx`, `gtav_online.gfx`, `viload_0.ytd` s.d. `viload_11.ytd`, `viload_logo.ytd`) ke `scaleform_frontend.rpf` yang sama.
   - Ganti `common/data/ui/frontend.xml` dengan file di repo ini.
   - Edit `common/data/gameconfig.xml` (naikkan pool, lihat `CARA-PASANG.md`).
   - Daftarkan 3 DLC pack di `common/data/dlclist.xml` (lihat `CARA-PASANG.md`).
   - **Jangan sentuh `update2.rpf`.**
3. Taruh 3 folder DLC pack (`vihud`, `vihudfonts`, `vihudanims`) ke `mods/dlcpacks/`.
4. Taruh isi folder `scripts/` (DLL, `.ini`, folder `Hud/`) ke folder scripts game.
5. Taruh `ViMinimap.asi` dan `ViPreload.asi` di samping file game (sesuai aplikasi mod loader).
6. Di aplikasi OpenIV GTA V Mods, tekan **Enable Mods & Launch Game**.

## Catatan

- Script `.dll` (GTA6Hud.dll, ViMinimap.dll, dll) butuh Script Hook V .NET. Apakah script ini jalan di port Android kamu tergantung mod loader yang dipakai — trainer overlay di aplikasi OpenIV GTA V Mods adalah pertanda positif, tapi belum terverifikasi untuk script HUD ini.
- Yang pasti jalan: DLC pack dan perubahan file `update.rpf` (tampilan start screen, frontend, dan registrasi DLC).
- Bahasa game harus **English**. Di bahasa lain sebagian teks bisa kosong dan ganti karakter bisa crash.
- Save game tidak disentuh mod ini.

## Lisensi

Ikuti lisensi repo asli (lihat repo Geckomacabre/GTA-VI-Inspired-HUD). Repo ini hanya adaptasi/paket untuk Android.
