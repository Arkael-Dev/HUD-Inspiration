"""Build the GTA VI-Inspired HUD Android OIV package.

Downloads the original Geckomacabre v2.8.2 .oiv files, extracts the
Android-compatible files, combines them with this repo's config files
(mods/scripts/*.ini, mods/update/files/frontend.xml), and builds
GTA-VI-Inspired-HUD-2.8.2-Android.oiv.

Usage (local or CI):
    python tools/build_android_oiv.py [--out DIR]

The .oiv is a zip: assembly.xml + icon.png at the top, files under
content/. The Android OpenIV importer auto-maps x64 paths to android,
so the assembly keeps the original x64 paths.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import uuid
import zipfile
import xml.etree.ElementTree as ET

VERSION = "2.8.2"
LEGACY_OIV_URL = (
    "https://github.com/Geckomacabre/GTA-VI-Inspired-HUD/releases/"
    "download/v2.8.2/GTA-VI-Inspired-HUD-2.8.2-Legacy.oiv"
)
LOADINGSCREENS_OIV_URL = (
    "https://github.com/Geckomacabre/GTA-VI-Inspired-HUD/releases/"
    "download/v2.8.2/GTA-VI-Inspired-HUD-2.8.2-LoadingScreens-Legacy.oiv"
)
OIV_NAME = f"GTA-VI-Inspired-HUD-{VERSION}-Android.oiv"

# 18 files that go into scaleform_frontend.rpf (start screen + loading screens)
SCALEFORM_FILES = [
    "game_stream.gfx",
    "landing_page.gfx",
    "loadingscreen_startup.gfx",
    "loadingscreen_newgame.gfx",
    "gtav_online.gfx",
    "viload_0.ytd",
    "viload_1.ytd",
    "viload_2.ytd",
    "viload_3.ytd",
    "viload_4.ytd",
    "viload_5.ytd",
    "viload_6.ytd",
    "viload_7.ytd",
    "viload_8.ytd",
    "viload_9.ytd",
    "viload_10.ytd",
    "viload_11.ytd",
    "viload_logo.ytd",
]

# Script config files that come from this repo (mods/scripts/)
SCRIPT_CONFIGS = [
    "GTA6Hud.ini",
    "ViCrouch.ini",
    "ViCustoms.ini",
    "ViExtras.ini",
    "ViWasted.ini",
    "MiniMap.settings",
]


def download(url, dest):
    print(f"Downloading {url} ...")
    urllib.request.urlretrieve(url, dest)
    print(f"  -> {dest} ({os.path.getsize(dest)} bytes)")


def extract_oiv(oiv_path, dest):
    with zipfile.ZipFile(oiv_path) as z:
        z.extractall(dest)


def build_assembly(gameconfig_xml, dlclist_xml, sf_files, sc_files):
    sf_adds = "\n".join(
        f'        <add source="startscreen\\{f}">{f}</add>' for f in sf_files
    )
    sc_adds = "\n".join(
        f'    <add source="scripts\\{f}">scripts\\{f}</add>' for f in sc_files
    )
    return f'''<?xml version="1.0" encoding="utf-8"?>
<package version="2.1" id="{{{uuid.uuid4()}}}" target="Five">
  <metadata>
    <name>GTA VI-Inspired HUD {VERSION} (GTA V Android)</name>
    <version><major>2</major><minor>8</minor><tag>ANDROID {VERSION}</tag></version>
    <author><displayName>Arkael-Dev (port Android) / Geckomacabre x FBICat</displayName></author>
    <description><![CDATA[GTA VI-Inspired HUD {VERSION} untuk GTA V Android (OpenIV). Port Android dari Geckomacabre (fork FBICat).
Fan-made, terinspirasi GTA VI. Bukan produk resmi Rockstar Games / Take-Two. Sebagian art HUD berasal dari media resmi GTA VI dan milik Rockstar Games.

Cara pasang: impor file .oiv ini lewat aplikasi OpenIV Android (menu impor mod). Importer otomatis memetakan jalur x64 ke android, mendaftarkan 3 DLC pack, dan menaikkan pool gameconfig.xml.

Yang terpasang:
- 3 DLC pack: vihud, vihudfonts, vihudanims
- Start screen + loading screen GTA VI (18 file di scaleform_frontend.rpf)
- frontend.xml (radar GTA disembunyikan)
- 6 file config scripts (.ini + MiniMap.settings)
- Registrasi DLC di dlclist.xml + pool gameconfig.xml dinaikkan

Catatan: file .asi dan .dll Script Hook V .NET TIDAK disertakan — tidak bisa jalan di Android. Yang jalan: DLC pack, start screen, loading screen, frontend, dan registrasi DLC.
Bahasa game harus English.
https://github.com/Arkael-Dev/HUD-Inspiration
]]></description>
    <licence><![CDATA[Personal use. Fan-made, terinspirasi GTA VI. Art dari media resmi GTA VI milik Rockstar Games.]]></licence>
  </metadata>
  <colors>
    <headerBackground useBlackTextColor="false">$FF2B1B3D</headerBackground>
    <iconBackground>$FFE06AA8</iconBackground>
  </colors>
  <content>
{sc_adds}
    <add source="dlcpacks\\vihud\\dlc.rpf">update\\x64\\dlcpacks\\vihud\\dlc.rpf</add>
    <add source="dlcpacks\\vihudfonts\\dlc.rpf">update\\x64\\dlcpacks\\vihudfonts\\dlc.rpf</add>
    <add source="dlcpacks\\vihudanims\\dlc.rpf">update\\x64\\dlcpacks\\vihudanims\\dlc.rpf</add>
    <archive path="update\\update.rpf" createIfNotExist="True" type="RPF7">
      <archive path="x64\\data\\cdimages\\scaleform_frontend.rpf" createIfNotExist="False" type="RPF7">
{sf_adds}
      </archive>
    </archive>
    <archive path="update\\update.rpf" createIfNotExist="True" type="RPF7">
      <add source="ui\\frontend.xml">common\\data\\ui\\frontend.xml</add>
      {gameconfig_xml}
      {dlclist_xml}
    </archive>
  </content>
</package>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="build", help="output directory")
    args = ap.parse_args()

    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="android-oiv-")

    try:
        # 1. Download original .oiv files
        legacy_oiv = os.path.join(tmp, "legacy.oiv")
        ls_oiv = os.path.join(tmp, "loadingscreens.oiv")
        download(LEGACY_OIV_URL, legacy_oiv)
        download(LOADINGSCREENS_OIV_URL, ls_oiv)

        # 2. Extract them
        legacy_dir = os.path.join(tmp, "legacy")
        ls_dir = os.path.join(tmp, "loadingscreens")
        extract_oiv(legacy_oiv, legacy_dir)
        extract_oiv(ls_oiv, ls_dir)

        # 3. Read the original assembly.xml to reuse gameconfig/dlclist edits
        with zipfile.ZipFile(legacy_oiv) as z:
            assembly = z.read("assembly.xml").decode("utf-8", errors="ignore")
        gc_start = assembly.find('<xml path="common\\data\\gameconfig.xml">')
        gc_end = assembly.find("</xml>", gc_start) + len("</xml>")
        gameconfig_xml = assembly[gc_start:gc_end]
        dl_start = assembly.find('<xml path="common\\data\\dlclist.xml">')
        dl_end = assembly.find("</xml>", dl_start) + len("</xml>")
        dlclist_xml = assembly[dl_start:dl_end]

        # 4. Assemble content/ staging dir
        build = os.path.join(tmp, "oiv")
        content = os.path.join(build, "content")
        for sub in (
            "dlcpacks/vihud",
            "dlcpacks/vihudfonts",
            "dlcpacks/vihudanims",
            "startscreen",
            "ui",
            "scripts",
        ):
            os.makedirs(os.path.join(content, sub), exist_ok=True)

        for pack in ("vihud", "vihudfonts", "vihudanims"):
            shutil.copy(
                os.path.join(legacy_dir, "content", "dlcpacks", pack, "dlc.rpf"),
                os.path.join(content, "dlcpacks", pack, "dlc.rpf"),
            )
        # game_stream.gfx from the Legacy .oiv
        shutil.copy(
            os.path.join(legacy_dir, "content", "startscreen", "game_stream.gfx"),
            os.path.join(content, "startscreen", "game_stream.gfx"),
        )
        # 17 loading-screen files from the LoadingScreens .oiv
        for f in SCALEFORM_FILES:
            if f == "game_stream.gfx":
                continue
            shutil.copy(
                os.path.join(ls_dir, "content", "startscreen", f),
                os.path.join(content, "startscreen", f),
            )
        # frontend.xml + script configs from this repo
        shutil.copy(
            os.path.join(repo_root, "mods", "update", "files", "frontend.xml"),
            os.path.join(content, "ui", "frontend.xml"),
        )
        for f in SCRIPT_CONFIGS:
            shutil.copy(
                os.path.join(repo_root, "mods", "scripts", f),
                os.path.join(content, "scripts", f),
            )

        # 5. Write assembly.xml + icon.png
        assembly_out = build_assembly(
            gameconfig_xml, dlclist_xml, sorted(SCALEFORM_FILES), sorted(SCRIPT_CONFIGS)
        )
        with open(os.path.join(build, "assembly.xml"), "w", encoding="utf-8") as fh:
            fh.write(assembly_out)
        # Validate the XML parses
        ET.fromstring(assembly_out.encode("utf-8"))
        with zipfile.ZipFile(legacy_oiv) as z:
            icon = z.read("icon.png")
        with open(os.path.join(build, "icon.png"), "wb") as fh:
            fh.write(icon)

        # 6. Zip it into the .oiv
        oiv_path = os.path.join(out_dir, OIV_NAME)
        with zipfile.ZipFile(oiv_path, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(build, "assembly.xml"), "assembly.xml")
            z.write(os.path.join(build, "icon.png"), "icon.png")
            for root, _dirs, files in os.walk(content):
                for f in files:
                    full = os.path.join(root, f)
                    z.write(full, os.path.relpath(full, build))

        print(f"Built: {oiv_path} ({os.path.getsize(oiv_path)} bytes)")
        with zipfile.ZipFile(oiv_path) as z:
            print(f"Files in .oiv: {len(z.namelist())}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
