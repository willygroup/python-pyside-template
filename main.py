#! /usr/bin/env python
"""
MyProject Description
"""

import gettext
import locale
import logging
import os
import sys
from PySide6.QtWidgets import QApplication, QWidget

from modules.paths import Paths


__project_name__ = "myproject"

current_locale, _ = locale.getlocale()
if current_locale == "Italian_Italy":
    current_locale = "it_IT"
else:
    current_locale = "en_US"
locale_path = Paths.locales
dictionary = gettext.translation("main", locale_path, [current_locale])
dictionary.install()
_ = dictionary.gettext


if __name__ == "__main__":

    FORMAT = "%(asctime)-15s `%(name)s` => '%(message)s'"
    log_file = Paths.file(f"{__project_name__}.log")
    logging.basicConfig(filename=log_file, level=logging.INFO, format=FORMAT)
    logger = logging.getLogger("main")

    logger.info("App Started")

    app = QApplication(sys.argv)

    # Create a Qt widget, which will be our window.
    window = QWidget()
    window.show()  # IMPORTANT!!!!! Windows are hidden by default.

    # Start the event loop.
    app.exec()

    logger.info("App Closed")

    sys.exit(0)
