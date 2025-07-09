from PySide6.QtWidgets import QMainWindow, QLabel, QMenu, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon
from modules.paths import Paths


from modules import __project_name__, __version__


class Window(QMainWindow):
    """Main Window."""

    def __init__(self, parent=None):
        """Initializer."""
        super().__init__(parent)
        self.setWindowTitle(__project_name__)
        self.resize(400, 200)
        self.central_widget = QLabel(_("hello"))
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )
        self.setCentralWidget(self.central_widget)
        self._createMenuBar()

    def _createMenuBar(self):
        menuBar = self.menuBar()
        # Creating menus using a QMenu object
        fileMenu = QMenu(_("&File"), self)
        exit_action = QAction(QIcon(Paths.icon("door--arrow.png")), _("&Exit"), self)
        exit_action.triggered.connect(self.close)
        fileMenu.addAction(exit_action)
        menuBar.addMenu(fileMenu)
        helpMenu = QMenu(_("&Help"))
        info_action = QAction(
            QIcon(Paths.icon("information-italic.png")), _("&Info"), self
        )
        info_action.triggered.connect(self.show_info_dialog)
        helpMenu.addAction(info_action)
        menuBar.addMenu(helpMenu)

        self.setMenuBar(menuBar)

    def show_info_dialog(self):
        """
        Shows the About dialog
        """

        logo_path = Paths.icon("icon.ico")

        dlg = QMessageBox(self)
        dlg.setWindowTitle(_("About"))
        dlg.setText(
            f'<img src="{logo_path}" width="50" height="50">'
            f'<p style="text-align:center;"><big><b>{__project_name__}</b></big></p>'
            f'<p style="text-align:right;"><i>{_("version")}:</i> {__version__}<br/>'
            f'<i>{_("Author")}:</i> Author name (author@email.com)<br/>'
            f"<br/>"
            f'<i>{_("Icons_by")}:</i>'
            f'<a href="http://p.yusukekamiyamane.com/">Yusuke Kamiyamane.</a><br/>'
        )
        dlg.show()
