#!/usr/bin/env python3
"""Build zte-telemetry-remove Magisk module zip.

Copyright (c) 2026 helloworldpxy
SPDX-License-Identifier: LicenseRef-MITNC-1.1
"""
from __future__ import annotations

import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULE = os.path.join(ROOT, "module")
OUT_DIR = os.path.join(ROOT, "release")
OUT_ZIP = os.path.join(OUT_DIR, "zte-telemetry-remove-v1.0.zip")

SYS_APP = [
    "Analytics_ZTE",
    "SaleInfoCollectSystem",
    "AppFilter",
    "NeoPush_ZTE",
    "Traceur",
    "flagreset",
    "handservice_mfv_mfv6",
    "vendorlogpermission",
    "zteaccount_mfv",
]
SYS_PRIV = [
    "CameraBurn",
    "DeviceStateReporter",
    "HaloBaseApp_Baidu",
    "RCSService",
    "RetrieveClient_mfv",
    "TencentNLP",
    "YuloreFramework",
    "ZBackupPlatService",
    "ZTEAfterSale",
    "ZteCloud",
    "ZteWindowReply_MFV",
    "aliveupdate_mfv",
    "dm_mfv",
    "heartyservice_mfv",
    "nps",
    "quickrt",
    "zdmDaemon_common",
    "zdmDaemon_install",
]
SYSTEM_EXT = [
    "app/SelfRegister",
    "priv-app/OmacpPrebuilt",
    "priv-app/Srmi",
    "priv-app/StrategyProvider_mfv",
    "priv-app/ZteCloudUpdateProvider_mfv",
]
VENDOR = [
    "app/LogManager",
    "app/UASetting",
]

OS_PATHS = (
    [f"/system/app/{n}" for n in SYS_APP]
    + [f"/system/priv-app/{n}" for n in SYS_PRIV]
    + [f"/system_ext/{p}" for p in SYSTEM_EXT]
    + [f"/vendor/{p}" for p in VENDOR]
)

ZIP_PATHS = (
    [f"system/app/{n}" for n in SYS_APP]
    + [f"system/priv-app/{n}" for n in SYS_PRIV]
    + [f"system_ext/{p}" for p in SYSTEM_EXT]
    + [f"system/system_ext/{p}" for p in SYSTEM_EXT]
    + [f"vendor/{p}" for p in VENDOR]
    + [f"system/vendor/{p}" for p in VENDOR]
)


def customize_sh() -> str:
    body = "\n".join(OS_PATHS)
    return (
        "# ZTE MyOS Telemetry Remove\n"
        "# Copyright (c) 2026 helloworldpxy\n"
        "# SPDX-License-Identifier: LicenseRef-MITNC-1.1\n"
        'REPLACE="\n' + body + '\n"\n'
    )


def ensure_module_files() -> None:
    os.makedirs(os.path.join(MODULE, "META-INF", "com", "google", "android"), exist_ok=True)
    with open(os.path.join(MODULE, "customize.sh"), "w", encoding="utf-8", newline="\n") as f:
        f.write(customize_sh())


def build() -> str:
    ensure_module_files()
    os.makedirs(OUT_DIR, exist_ok=True)
    if os.path.exists(OUT_ZIP):
        os.remove(OUT_ZIP)

    static = [
        "module.prop",
        "customize.sh",
        "META-INF/com/google/android/update-binary",
        "META-INF/com/google/android/updater-script",
    ]

    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in static:
            path = os.path.join(MODULE, *rel.split("/"))
            if not os.path.isfile(path):
                raise SystemExit(f"missing {path}")
            z.write(path, rel.replace("\\", "/"))
        for rel in ZIP_PATHS:
            rel = rel.replace("\\", "/")
            z.writestr(rel + "/.replace", "")

    size = os.path.getsize(OUT_ZIP)
    print(f"WROTE {OUT_ZIP} ({size} bytes)")
    with zipfile.ZipFile(OUT_ZIP) as z:
        bad = [n for n in z.namelist() if "\\" in n]
        print(f"entries={len(z.namelist())} backslash_names={bad}")
    return OUT_ZIP


if __name__ == "__main__":
    build()
