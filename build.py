#! /usr/bin/env python3
import os
import subprocess
import sys
import platform

def build():
    print("Building Recetario executable...")

    # Determine the separator based on the OS
    sep = ';' if platform.system() == 'Windows' else ':'

    # Basic pyinstaller command
    cmd = [
        "pyinstaller",
        "--name=Recetario",
        "--windowed",
        "--noconfirm",
        "--clean",
        "--add-data=app" + sep + "app",
        "main.py"
    ]

    print(f"Running command: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)
    print("Build completed successfully!")

if __name__ == "__main__":
    build()
