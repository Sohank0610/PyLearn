"""Helper: import a library if installed, otherwise print a SKIP message."""
import importlib


def try_import(name, pip_name=None):
    try:
        return importlib.import_module(name)
    except ImportError:
        print(f"SKIP: '{name}' not installed - install with: pip install {pip_name or name}")
        return None
