# -*- coding: utf-8 -*-
"""
Tests for :mod:`wparc.wpapi.resources`.

Covers both ways to find a file of the package: the ``files()`` API of
Python 3.9+ and the folder of the package on Python 3.8.
"""
import os
from unittest.mock import patch

import pytest

from wparc.wpapi import resources as wparc_resources

KNOWN_ROUTES = os.path.join("wparc", "data", "known_routes.yml")


class TestGetResourceFilename:
    def test_finds_the_known_routes(self):
        path = wparc_resources.get_resource_filename("wparc", "data/known_routes.yml")
        assert path.endswith(KNOWN_ROUTES)
        assert os.path.exists(path)

    def test_finds_them_without_the_files_api(self):
        with patch.object(wparc_resources, "_USE_FILES_API", False):
            path = wparc_resources.get_resource_filename("wparc", "data/known_routes.yml")
        assert path.endswith(KNOWN_ROUTES)
        assert os.path.exists(path)

    @pytest.mark.parametrize("use_files_api", [wparc_resources._USE_FILES_API, False])
    def test_unknown_package_is_an_error(self, use_files_api):
        with patch.object(wparc_resources, "_USE_FILES_API", use_files_api):
            with pytest.raises(ModuleNotFoundError):
                wparc_resources.get_resource_filename("wparc_no_such_package", "data/x.yml")
