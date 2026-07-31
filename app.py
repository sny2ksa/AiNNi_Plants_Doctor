# app.py
"""
AiNNi Plants Doctor - Main Application Entry
Plant Disease Detection System
"""

import sys
import os
from PyQt5.QtWidgets import QApplication, QSplashScreen
from PyQt5.QtCore import Qt, QLocale, QTimer
from PyQt5.QtGui import QIcon, QFont, QPixmap

# Import the main window
from main_window import MainWindow

def main():
    """Main application entry point"""
    # Enable high DPI scaling
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    app = QApplication(sys.argv)
    app.setApplicationName("AiNNi Plants Doctor")
    app.setOrganizationName("Mecatron Engineering Consultants")
    
    # Set application icon
    # app.setWindowIcon(QIcon("icon.ico"))  # Uncomment if you have an icon
    
    # Set default language
    locale = QLocale(QLocale.English)
    QLocale.setDefault(locale)
    
    # Create main window
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()