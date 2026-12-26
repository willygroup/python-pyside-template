# -*- mode: python ; coding: utf-8 -*-
import os
from PyInstaller.utils.hooks import copy_metadata

a = Analysis(
    ['src/myproject/__main__.py'],
    pathex=['src'],
    binaries=[],
    datas=[('files', 'files')] + copy_metadata('myproject'),
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='my-app',
    icon=os.path.join('files', 'icons', 'icon.ico'),
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

a.binaries = a.binaries - TOC([
    ('tcl85.dll', None, None),
    ('tk85.dll', None, None),
    ('_tkinter', None, None),
])

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='my-app',
)
