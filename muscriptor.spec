# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['muscriptor/__main__.py'],
    pathex=[],
    binaries=[],
    datas=[('muscriptor/web_dist', 'muscriptor/web_dist')],
    hiddenimports=['fastapi', 'uvicorn', 'typer', 'rich', 'torch', 'transformers', 'safetensors', 'numpy'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='muscriptor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Sem janela de consola para a versão GUI
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
