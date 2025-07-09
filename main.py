#! /usr/bin/env python
'''
MyProject Description
'''

import gettext
import locale
import logging
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
from modules.paths import Paths
from modules import __project_name__


CURRENT_LOCALE, _ = locale.getlocale()
if CURRENT_LOCALE == "Italian_Italy":
    CURRENT_LOCALE = "it_IT"
else:
    CURRENT_LOCALE = "en_US"

locale_path = Paths.locales
dictionary = gettext.translation("main", locale_path, [CURRENT_LOCALE])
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
    window = QMainWindow()
    label = QLabel(_("hello"))
    window.setCentralWidget(label)
    window.show()  # IMPORTANT!!!!! Windows are hidden by default.

    # Start the event loop.
    app.exec()

    logger.info("App Closed")

    sys.exit(0)
