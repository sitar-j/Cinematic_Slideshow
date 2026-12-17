# -*- mode: python ; coding: utf-8 -*-
# Repository build spec: builds main.py directly.
# (The old local spec built a copied "Cinematic Slideshow.py"; that copy
# step is gone, so what is in the repository is what gets built.)
#
# onedir, windowed, no UPX: UPX saves some size but is a common trigger
# for antivirus false positives and occasional broken Qt DLLs, and the
# distribution is a folder either way.

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    # resource_path() reads locales.json from sys._MEIPASS when frozen,
    # which is the _internal folder in a PyInstaller 6 onedir build.
    # icon.ico is NOT bundled here: frozen code looks for it next to the
    # exe, so the workflow copies it into the package folder instead.
    datas=[('locales.json', '.')],
    hiddenimports=['win32com.client'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Cinematic Slideshow',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='Cinematic Slideshow',
)
