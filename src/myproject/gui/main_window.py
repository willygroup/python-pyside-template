from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QLabel, QMainWindow, QMenu, QMessageBox

from myproject import (
    _,
    __githash__,
    __package_name__,
    __version__,
)
from myproject.paths import Paths


class Window(QMainWindow):
    """Main Window."""

    def __init__(self) -> None:
        """Initializer."""
        super().__init__()
        self.setWindowIcon(QIcon(Paths.icon("icon.ico")))

        self.setWindowTitle(__package_name__)

        self.resize(400, 200)

        self.central_widget = QLabel(_("hello"))

        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )

        self.setCentralWidget(self.central_widget)
        self.createMenuBar()

    def createMenuBar(self) -> None:

        menu_bar = self.menuBar()

        # Creating menus using a QMenu object
        file_menu = QMenu(_("&File"), self)

        exit_action = QAction(QIcon(Paths.icon("door--arrow.png")), _("&Exit"), self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(exit_action)
        menu_bar.addMenu(file_menu)

        help_menu = QMenu(_("&Help"))
        info_action = QAction(
            QIcon(Paths.icon("information-italic.png")), _("&Info"), self
        )

        info_action.triggered.connect(self.show_info_dialog)
        help_menu.addAction(info_action)
        menu_bar.addMenu(help_menu)

        self.setMenuBar(menu_bar)

    def show_info_dialog(self) -> None:
        """
        Shows the About dialog
        """

        logo_path = Paths.icon("icon.ico")

        dlg = QMessageBox(self)

        dlg.setWindowTitle(_("About"))

        dlg.setText(
            f'<img src="{logo_path}" width="50" height="50">'
            f'<p style="text-align:center;"><big><b>{__package_name__}</b></big></p>'
            f'<p style="text-align:right;"><i>{_("version")}:</i> {__version__}<br/>'
            f"<i>{_('Author')}:</i> Author name (author@email.com)<br/>"
            f"<br/>"
            f"<i>githash: {__githash__}<br/>"
            f"<br/>"
            f"<i>{_('Icons_by')}:</i>"
            f'<a href="http://p.yusukekamiyamane.com/">Yusuke Kamiyamane.</a><br/>'
        )

        dlg.show()
