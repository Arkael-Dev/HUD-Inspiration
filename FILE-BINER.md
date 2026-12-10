# File Biner — unduh dari rilis asli

File-file di bawah ini adalah biner (`.rpf`, `.asi`, `.dll`, `.ytd`, `.gfx`) dan TIDAK ada di repo ini. Unduh dari rilis asli v2.8.2 lalu ekstrak dari file `.oiv` (arsip ZIP).

**Catatan:** cara paling mudah adalah impor file `.oiv` langsung lewat aplikasi OpenIV Android — importer otomatis memetakan jalur `x64` ke `android`, mendaftarkan DLC pack, dan menaikkan pool `gameconfig.xml`. Daftar di bawah ini hanya untuk cara manual (lihat `CARA-PASANG.md` Cara 2).

Rilis asli:

```
https://github.com/Geckomacabre/GTA-VI-Inspired-HUD/releases/tag/v2.8.2
```

## Dari GTA-VI-Inspired-HUD-2.8.2-Legacy.oiv (111 MB)

### Ke update.rpf — scaleform_frontend.rpf

Tujuan (manual, di Android): `update.rpf/android/data/cdimages/scaleform_frontend.rpf` (di PC `x64`, di Android `android` — importer .oiv memetakan otomatis).

| File di .oiv | Ukuran |
|---|---|
| `content/startscreen/game_stream.gfx` | 164 KB |

### DLC pack (ke mods/dlcpacks/)

| File di .oiv | Tujuan | Ukuran |
|---|---|---|
| `content/dlcpacks/vihud/dlc.rpf` | `mods/dlcpacks/vihud/dlc.rpf` | 7,1 MB |
| `content/dlcpacks/vihudfonts/dlc.rpf` | `mods/dlcpacks/vihudfonts/dlc.rpf` | 18 MB |
| `content/dlcpacks/vihudanims/dlc.rpf` | `mods/dlcpacks/vihudanims/dlc.rpf` | 23 MB |

### Scripts (ke folder scripts game)

| File di .oiv | Ukuran |
|---|---|
| `content/scripts/GTA6Hud.dll` | 1,1 MB |
| `content/scripts/ViMinimap.dll` | 4,3 MB |
| `content/scripts/ViExtras.dll` | 514 KB |
| `content/scripts/ViWasted.dll` | 18 KB |
| `content/scripts/ViCustoms.dll` | 182 KB |
| `content/scripts/ViCrouch.dll` | 30 KB |
| `content/scripts/ViSwitch.dll` | 70 KB |
| `content/scripts/LemonUI.SHVDN3.dll` | 104 KB |
| `content/scripts/MiniMap.levels` | 31 MB |
| `content/scripts/MiniMap.heights` | 14 KB |
| `content/scripts/MiniMap.water` | 133 KB |
| `content/scripts/Hud/` (folder art + suara) | ~2 MB |

File `.ini` dan `MiniMap.settings` sudah ada di repo ini (`mods/scripts/`).

### File .asi (di samping file game)

| File di .oiv | Ukuran |
|---|---|
| `content/ViMinimap.asi` | 173 KB |
| `content/ViPreload.asi` | 3 KB |

## Dari GTA-VI-Inspired-HUD-2.8.2-LoadingScreens-Legacy.oiv (11,8 MB)

Semua file di bawah ini masuk ke `update.rpf/android/data/cdimages/scaleform_frontend.rpf` (tempat yang sama dengan `game_stream.gfx`; di PC `x64`, di Android `android`).

| File di .oiv | Ukuran |
|---|---|
| `content/startscreen/landing_page.gfx` | 80 KB |
| `content/startscreen/loadingscreen_startup.gfx` | 164 KB |
| `content/startscreen/loadingscreen_newgame.gfx` | 15 KB |
| `content/startscreen/gtav_online.gfx` | 145 KB |
| `content/startscreen/viload_logo.ytd` | 25 KB |
| `content/startscreen/viload_0.ytd` | 852 KB |
| `content/startscreen/viload_1.ytd` | 1016 KB |
| `content/startscreen/viload_2.ytd` | 1,2 MB |
| `content/startscreen/viload_3.ytd` | 1,1 MB |
| `content/startscreen/viload_4.ytd` | 925 KB |
| `content/startscreen/viload_5.ytd` | 1,1 MB |
| `content/startscreen/viload_6.ytd` | 1006 KB |
| `content/startscreen/viload_7.ytd` | 970 KB |
| `content/startscreen/viload_8.ytd` | 1,2 MB |
| `content/startscreen/viload_9.ytd` | 958 KB |
| `content/startscreen/viload_10.ytd` | 945 KB |
| `content/startscreen/viload_11.ytd` | 868 KB |

Total loading screen: sekitar 13 MB.
