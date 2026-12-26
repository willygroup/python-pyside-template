"""Generic info for the project"""

import gettext
import locale
import os
import sys
from importlib.metadata import PackageNotFoundError, metadata

if sys.version_info >= (3, 11):
    import tomllib as tomli
else:
    import tomli

from myproject.paths import Paths

try:
    from myproject._build_info import GITHASH as __githash__  # type: ignore[import-not-found]
except ImportError:
    __githash__ = "LOCAL"

_PYPROJECT_PATH = os.path.join(Paths.base, "pyproject.toml")

if os.path.exists(_PYPROJECT_PATH):
    with open(_PYPROJECT_PATH, "rb") as proj_file:
        _METADATA = tomli.load(proj_file)
        __package_name__ = _METADATA["project"]["name"]
        __version__ = _METADATA["project"]["version"]
        __author_name__ = _METADATA["project"]["authors"][0]["name"]
        __author_email__ = _METADATA["project"]["authors"][0]["email"]
else:
    try:
        _PKG_META = metadata("myproject")
        __package_name__ = _PKG_META["Name"]
        __version__ = _PKG_META["Version"]
        __author_name__ = _PKG_META.get("Author", "")
        __author_email__ = _PKG_META.get("Author-email", "")
    except PackageNotFoundError:
        __package_name__ = "myproject"
        __version__ = "0.0.0"
        __author_name__ = ""
        __author_email__ = ""

CURRENT_LOCALE, _ = locale.getlocale()
if CURRENT_LOCALE in ("Italian_Italy", "it_IT"):
    CURRENT_LOCALE = "it_IT"
else:
    CURRENT_LOCALE = "en_US"

dictionary = gettext.translation(
    "messages", Paths.locales, [CURRENT_LOCALE], fallback=True
)
dictionary.install()
_ = dictionary.gettext
