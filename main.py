# Standard library imports
import sys, os, requests

# Third-party imports
from PyQt6.QtWidgets import QApplication

# Local library imports
from ui.windows.main_window import MainWindow

def main():
    """Starting function for every program."""
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    print(f"Running {__name__}\n")
    main()
    print("Closing program...")