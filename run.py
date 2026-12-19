# -*- coding: utf-8 -*-
"""Launcher for app.py that ensures asyncio is available before execution."""
import asyncio
import builtins
import os
import runpy
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Pre-bind asyncio in builtins because obfuscated app.py references it
# before importing it into module globals.
builtins.asyncio = asyncio

if __name__ == "__main__":
    runpy.run_path(os.path.join(BASE_DIR, "app.py"), run_name="__main__")
