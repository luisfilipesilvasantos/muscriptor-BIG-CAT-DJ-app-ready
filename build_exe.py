#!/usr/bin/env python
"""
Script para construir o executável usando PyInstaller.
Este script cria um executável standalone da aplicação Muscriptor.
"""
import os
import sys
import subprocess

def main():
    # Verificar se PyInstaller está disponível
    try:
        result = subprocess.run(["pyinstaller", "--version"], capture_output=True, text=True)
        print(f"PyInstaller version: {result.stdout.strip()}")
    except FileNotFoundError:
        print("Erro: PyInstaller não encontrado. Instale com 'pip install pyinstaller'")
        sys.exit(1)

    # Caminho para o script principal (CLI do muscriptor)
    main_script = "muscriptor/cli.py"
    
    if not os.path.exists(main_script):
        print(f"Erro: {main_script} não encontrado")
        sys.exit(1)

    # Criar spec file básico para PyInstaller
    spec_content = f'''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['{main_script}'],
    pathex=[],
    binaries=[],
    datas=[('muscriptor/web_dist', 'muscriptor/web_dist'), ('muscriptor/soundfonts', 'muscriptor/soundfonts')],
    hiddenimports=['fastapi', 'uvicorn', 'typer', 'rich', 'torch', 'transformers', 'safetensors', 'numpy'],
    hookspath=[],
    hooksconfig={{}},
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
'''

    with open("muscriptor.spec", "w") as f:
        f.write(spec_content)

    print("Spec file criado: muscriptor.spec")
    
    # Compilar com PyInstaller
    print("Compilando com PyInstaller...")
    result = subprocess.run(["pyinstaller", "muscriptor.spec"])
    
    if result.returncode == 0:
        print("\nExecutável criado com sucesso em 'dist/muscriptor/'")
    else:
        print(f"Erro na compilação. Código de saída: {result.returncode}")

if __name__ == "__main__":
    main()
