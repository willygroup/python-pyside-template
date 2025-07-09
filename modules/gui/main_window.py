from PySide6.QtWidgets import QMainWindow, QLabel, QMenu
from PySide6.QtCore import Qt


from modules import __project_name__


class Window(QMainWindow):
    """Main Window."""

    def __init__(self, parent=None):
        """Initializer."""
        super().__init__(parent)
        self.setWindowTitle(__project_name__)
        self.resize(400, 200)
        self.central_widget = QLabel(_("hello"))
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)
        self.setCentralWidget(self.central_widget)
        self._createMenuBar()

    def _createMenuBar(self):
        menuBar = self.menuBar()
        # Creating menus using a QMenu object
        fileMenu = QMenu("&File", self)
        menuBar.addMenu(fileMenu)
        # Creating menus using a title
        _editMenu = menuBar.addMenu("&Edit")
        _helpMenu = menuBar.addMenu("&Help")
        self.setMenuBar(menuBar)
