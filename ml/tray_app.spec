# tray_app.spec
# PyInstaller spec for full tray app exe

# -*- mode: python ; coding: utf-8 -*-

import sys
import os

block_cipher = None

# Include all folders
project_root = os.path.abspath(".")

a = Analysis(
    ['ui/tray_app.py'],
    pathex=[project_root],
    binaries=[],
    datas=[
        ('data', 'data'),          # include the data folder
        ('icon.ico', '.'),         # include tray icon
    ],
    hiddenimports=[
        'pynput', 'pandas', 'sklearn', 'pystray', 'PIL', 'tkinter'
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='BehaviorAuth',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,              # Hide console window
    icon='icon.ico'             # Use your icon
)
