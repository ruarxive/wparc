# -*- coding: utf-8 -*-
"""
Package resource management utilities.

Provides functions to locate package data files across different Python
versions: ``importlib.resources.files()``, or the folder of the package on
Python 3.8, which does not have it.
"""
import importlib
import os

try:
    from importlib.resources import files

    _USE_FILES_API = True
except ImportError:  # Python 3.8
    _USE_FILES_API = False


def get_resource_filename(package: str, resource: str) -> str:
    """
    Get the filesystem path to a package resource.

    Args:
        package: Package name (e.g., 'wparc')
        resource: Resource path relative to package
            (e.g., 'data/known_routes.yml')

    Returns:
        Filesystem path to the resource

    Raises:
        ModuleNotFoundError: there is no such package
    """
    if _USE_FILES_API:
        return str(files(package) / resource)
    folder = os.path.dirname(importlib.import_module(package).__file__ or "")
    return os.path.join(folder, *resource.split("/"))
