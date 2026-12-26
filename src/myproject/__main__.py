#! /usr/bin/env python
"""
MyProject Description
"""

import logging
import sys

from PySide6.QtWidgets import QApplication

from myproject import _, __package_name__
from myproject.gui.main_window import Window
from myproject.paths import Paths

if __name__ == "__main__":
    FORMAT = "%(asctime)-15s `%(name)s` => '%(message)s'"
    log_file = Paths.file(f"{__package_name__}.log")
    logging.basicConfig(filename=log_file, level=logging.INFO, format=FORMAT)
    logger = logging.getLogger("main")

    logger.info(_("App Started"))

    app = QApplication(sys.argv)

    # Create a Qt widget, which will be our window.
    window = Window()

    window.show()  # IMPORTANT!!!!! Windows are hidden by default.

    # Start the event loop.
    app.exec()

    logger.info(_("App Closed"))

    sys.exit(0)
