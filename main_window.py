# main_window.py
"""
AiNNi Plants Doctor - Main Window
Plant Disease Detection System with Beautiful UI
"""

import os
import json
import sys
import random
from PyQt5.QtWidgets import (QMainWindow, QTabWidget, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QFileDialog,
                             QMessageBox, QProgressBar, QFrame, QTextEdit,
                             QScrollArea, QGridLayout, QApplication, QSplitter,
                             QToolBar, QAction, QMenu, QSizePolicy, QDialog)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer, QSize, QRect, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QPixmap, QImage, QIcon, QFont, QColor, QPalette, QPainter, QBrush, QPen, QLinearGradient
import cv2
import numpy as np
from PIL import Image

# Import our modules
from settings_tab import SettingsTab
from about_tab import AboutTab
from model_manager import ModelManager
from voice_guide import VoiceGuide
from disease_database import DiseaseDatabase

# ============================================================================
# CAMERA DIALOG
# ============================================================================

class CameraDialog(QDialog):
    """Live camera preview dialog with capture button"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.cap = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.captured_image = None
        self.init_ui()
        self.start_camera()
    
    def init_ui(self):
        """Initialize the camera dialog UI"""
        self.setWindowTitle("📷 Live Camera - AiNNi Plants Doctor")
        self.setGeometry(100, 100, 800, 650)
        self.setStyleSheet("""
            QDialog {
                background: #1B5E20;
            }
            QLabel {
                background: black;
                border: 2px solid #4CAF50;
                border-radius: 10px;
            }
            QPushButton {
                background: #2E7D32;
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 10px;
                font-weight: bold;
                font-size: 14px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QPushButton:hover {
                background: #388E3C;
            }
            QPushButton#capture_btn {
                background: #4CAF50;
            }
            QPushButton#capture_btn:hover {
                background: #66BB6A;
            }
            QPushButton#close_btn {
                background: #C62828;
            }
            QPushButton#close_btn:hover {
                background: #D32F2F;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        
        # Title
        title = QLabel("📸 Live Camera Preview")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
            font-family: 'Segoe UI';
            padding: 10px;
            background: transparent;
            border: none;
        """)
        layout.addWidget(title)
        
        # Video display
        self.video_label = QLabel()
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setMinimumSize(640, 480)
        self.video_label.setStyleSheet("background: black; border: 2px solid #4CAF50; border-radius: 10px;")
        layout.addWidget(self.video_label)
        
        # Controls
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(15)
        
        self.status_label = QLabel("📷 Camera ready - Press 'Capture' to take photo")
        self.status_label.setStyleSheet("""
            color: #A5D6A7;
            font-size: 13px;
            font-family: 'Segoe UI';
            background: transparent;
            border: none;
        """)
        controls_layout.addWidget(self.status_label, 1)
        
        self.capture_btn = QPushButton("📸 Capture Photo")
        self.capture_btn.setObjectName("capture_btn")
        self.capture_btn.clicked.connect(self.capture_photo)
        controls_layout.addWidget(self.capture_btn)
        
        self.close_btn = QPushButton("✕ Close")
        self.close_btn.setObjectName("close_btn")
        self.close_btn.clicked.connect(self.close_camera)
        controls_layout.addWidget(self.close_btn)
        
        layout.addLayout(controls_layout)
        
        instructions = QLabel("💡 Position the plant in the center and click 'Capture Photo'")
        instructions.setAlignment(Qt.AlignCenter)
        instructions.setStyleSheet("""
            color: #A5D6A7;
            font-size: 12px;
            font-family: 'Segoe UI';
            background: transparent;
            border: none;
            padding: 5px;
        """)
        layout.addWidget(instructions)
    
    def start_camera(self):
        """Start the camera"""
        try:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                self.status_label.setText("❌ Could not open camera. Please check your camera connection.")
                QMessageBox.warning(self, "Camera Error", 
                    "Could not access camera.\n\nPlease check:\n"
                    "1. Camera is connected\n"
                    "2. Camera drivers are installed\n"
                    "3. Camera is not being used by another application")
                return
            
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            
            self.timer.start(30)
            self.status_label.setText("📷 Camera is ready - Click 'Capture Photo'")
            
        except Exception as e:
            self.status_label.setText(f"❌ Camera error: {str(e)}")
            QMessageBox.critical(self, "Camera Error", f"Error starting camera: {str(e)}")
    
    def update_frame(self):
        """Update the live video frame"""
        if self.cap is None or not self.cap.isOpened():
            return
        
        ret, frame = self.cap.read()
        if ret:
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, ch = frame_rgb.shape
            bytes_per_line = ch * w
            qt_image = QImage(frame_rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
            
            pixmap = QPixmap.fromImage(qt_image)
            scaled_pixmap = pixmap.scaled(
                self.video_label.width(), self.video_label.height(),
                Qt.KeepAspectRatio, Qt.SmoothTransformation
            )
            self.video_label.setPixmap(scaled_pixmap)
    
    def capture_photo(self):
        """Capture the current frame"""
        if self.cap is None or not self.cap.isOpened():
            self.status_label.setText("❌ Camera is not available")
            return
        
        ret, frame = self.cap.read()
        if ret:
            temp_path = "captured_image.jpg"
            cv2.imwrite(temp_path, frame)
            self.captured_image = temp_path
            
            self.status_label.setText("✅ Photo captured successfully!")
            self.capture_btn.setEnabled(False)
            
            # Flash effect
            self.video_label.setStyleSheet("background: #4CAF50; border: 3px solid #FFD700; border-radius: 10px;")
            QTimer.singleShot(300, lambda: self.video_label.setStyleSheet("background: black; border: 2px solid #4CAF50; border-radius: 10px;"))
            
            # Load the captured image in parent window
            if self.parent:
                self.parent.load_image(temp_path)
                self.parent.status_label.setText("📸 Image captured from camera")
        else:
            self.status_label.setText("❌ Failed to capture image. Try again.")
    
    def close_camera(self):
        """Close the camera and dialog"""
        self.timer.stop()
        if self.cap:
            self.cap.release()
        self.accept()
    
    def closeEvent(self, event):
        """Handle close event"""
        self.close_camera()
        event.accept()

# ============================================================================
# DETECTION THREAD
# ============================================================================

class DetectionThread(QThread):
    """Thread for running detection without freezing UI"""
    finished = pyqtSignal(dict)
    progress = pyqtSignal(int)
    error = pyqtSignal(str)
    
    def __init__(self, model_manager, image_path):
        super().__init__()
        self.model_manager = model_manager
        self.image_path = image_path
    
    def run(self):
        try:
            self.progress.emit(50)
            result = self.model_manager.predict(self.image_path)
            self.progress.emit(100)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))

# ============================================================================
# QUOTE MANAGER
# ============================================================================

class QuoteManager:
    """Manage quotes from quotes directory"""
    
    def __init__(self, quotes_dir="quotes"):
        self.quotes_dir = quotes_dir
        self.quotes = []
        self.current_index = 0
        self.load_quotes()
    
    def load_quotes(self):
        """Load quotes from all files in quotes directory"""
        self.quotes = []
        
        # Default quotes if directory doesn't exist
        default_quotes = [
            ("🌱 \"The greatest fine art of the future will be the making of a beautiful living landscape.\"", "— Frederick Law Olmsted"),
            ("🌸 \"To plant a garden is to believe in tomorrow.\"", "— Audrey Hepburn"),
            ("🌿 \"The love of gardening is a seed once sown that never dies.\"", "— Gertrude Jekyll"),
            ("🌺 \"Gardening is the art of growing, not just plants, but also patience and peace.\"", "— Unknown"),
            ("🌻 \"In every gardener there is a child who believes in the seed.\"", "— Unknown"),
            ("🍃 \"The garden is a mirror of the heart.\"", "— Unknown"),
            ("🌳 \"A garden is a grand teacher. It teaches patience and careful watchfulness.\"", "— Gertrude Jekyll"),
            ("🌷 \"To see a world in a grain of sand and heaven in a wild flower.\"", "— William Blake"),
            ("🌹 \"The flower that blooms in adversity is the most rare and beautiful of all.\"", "— Mulan"),
            ("🌾 \"The earth laughs in flowers.\"", "— Ralph Waldo Emerson"),
        ]
        
        # Try to load from quotes directory
        if os.path.exists(self.quotes_dir):
            try:
                for filename in os.listdir(self.quotes_dir):
                    if filename.endswith('.txt'):
                        filepath = os.path.join(self.quotes_dir, filename)
                        with open(filepath, 'r', encoding='utf-8') as f:
                            lines = f.readlines()
                            for line in lines:
                                line = line.strip()
                                if line and not line.startswith('#'):
                                    if '—' in line:
                                        parts = line.split('—')
                                        quote = parts[0].strip()
                                        author = '—' + parts[1].strip() if len(parts) > 1 else ''
                                        self.quotes.append((quote, author))
                                    else:
                                        self.quotes.append((line, ''))
            except Exception as e:
                print(f"Error loading quotes: {e}")
        
        # If no quotes loaded, use defaults
        if not self.quotes:
            self.quotes = default_quotes
        
        random.shuffle(self.quotes)
    
    def get_next_quote(self):
        """Get the next quote in rotation"""
        if not self.quotes:
            return "🌱 \"The garden is a mirror of the heart.\"", "— Unknown"
        
        quote, author = self.quotes[self.current_index]
        self.current_index = (self.current_index + 1) % len(self.quotes)
        return quote, author
    
    def get_random_quote(self):
        """Get a random quote"""
        if not self.quotes:
            return "🌱 \"The garden is a mirror of the heart.\"", "— Unknown"
        return random.choice(self.quotes)

# ============================================================================
# NEWS TICKER
# ============================================================================

class NewsTicker(QWidget):
    """News ticker bar at the bottom"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.news_items = []
        self.current_index = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_ticker)
        self.timer.start(3000)
        self.init_ui()
        self.load_news()
    
    def init_ui(self):
        """Initialize the ticker UI"""
        self.setFixedHeight(35)
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1B5E20, stop:1 #2E7D32);
                border-top: 2px solid #4CAF50;
            }
            QLabel {
                color: white;
                font-size: 13px;
                font-family: 'Segoe UI';
                padding: 5px 15px;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)
        
        icon_label = QLabel("📰")
        icon_label.setStyleSheet("font-size: 18px; padding: 0;")
        layout.addWidget(icon_label)
        
        self.news_label = QLabel("Loading news...")
        self.news_label.setWordWrap(True)
        layout.addWidget(self.news_label, 1)
        
        rotate_btn = QPushButton("🔄")
        rotate_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: white;
                font-size: 16px;
                border: none;
                padding: 5px;
            }
            QPushButton:hover {
                background: #388E3C;
                border-radius: 5px;
            }
        """)
        rotate_btn.clicked.connect(self.next_news)
        layout.addWidget(rotate_btn)
    
    def load_news(self):
        """Load news from news directory"""
        news_dir = "news"
        
        default_news = [
            "🌱 AiNNi Plants Doctor now supports 90 plant disease classes!",
            "🌸 New update: Voice guidance feature added!",
            "🌿 Detection accuracy improved to 97.2%!",
            "🌺 Support for Urdu and Arabic languages added!",
            "🌻 Plant disease database updated with 90+ diseases!",
            "🍃 Full screen mode available for immersive experience!",
            "🌳 New: Camera capture feature for real-time detection!",
            "🌷 AiNNi Plants Doctor is now available for Windows!",
            "🌹 Learn about plant diseases with detailed information!",
            "🌾 Integrated plant disease remedies and prevention tips!"
        ]
        
        if os.path.exists(news_dir):
            try:
                for filename in os.listdir(news_dir):
                    if filename.endswith('.txt'):
                        filepath = os.path.join(news_dir, filename)
                        with open(filepath, 'r', encoding='utf-8') as f:
                            lines = f.readlines()
                            for line in lines:
                                line = line.strip()
                                if line and not line.startswith('#'):
                                    self.news_items.append(line)
            except Exception as e:
                print(f"Error loading news: {e}")
        
        if not self.news_items:
            self.news_items = default_news
        
        random.shuffle(self.news_items)
        self.update_ticker()
    
    def update_ticker(self):
        """Update the ticker with next news item"""
        if not self.news_items:
            return
        news = self.news_items[self.current_index % len(self.news_items)]
        self.current_index += 1
        self.news_label.setText(news)
    
    def next_news(self):
        """Force next news item"""
        if not self.news_items:
            return
        self.current_index += 1
        self.update_ticker()

# ============================================================================
# MAIN WINDOW
# ============================================================================

class MainWindow(QMainWindow):
    """Main application window with tabs"""
    
    def __init__(self):
        super().__init__()
        self.model_manager = ModelManager()
        self.voice_guide = VoiceGuide()
        self.disease_db = DiseaseDatabase()
        self.quote_manager = QuoteManager()
        self.current_image_path = None
        self.current_language = "en"
        self.current_theme = "green"
        self.is_full_screen = False
        
        self.init_ui()
        self.load_settings()
        self.apply_theme()
        self.start_quote_timer()
        
        # Start in full screen
        self.toggle_full_screen()
    
    def init_ui(self):
        """Initialize the UI"""
        self.setWindowTitle("🌸 AiNNi Plants Doctor")
        self.setGeometry(100, 100, 1400, 800)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Header
        self.create_header(main_layout)
        
        # Quote bar
        self.create_quote_bar(main_layout)
        
        # Tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #A5D6A7;
                background: #E8F5E9;
            }
            QTabBar::tab {
                background: #C8E6C9;
                color: #1B5E20;
                padding: 12px 30px;
                font-weight: bold;
                font-size: 14px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background: #2E7D32;
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background: #A5D6A7;
            }
        """)
        main_layout.addWidget(self.tab_widget)
        
        # Create tabs
        self.main_tab = self.create_main_tab()
        self.settings_tab = SettingsTab(self)
        self.about_tab = AboutTab()
        
        self.tab_widget.addTab(self.main_tab, "🌱 Detection")
        self.tab_widget.addTab(self.settings_tab, "⚙️ Settings")
        self.tab_widget.addTab(self.about_tab, "ℹ️ About")
        
        # Status bar
        self.status_bar = self.statusBar()
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background: #2E7D32;
                color: white;
                padding: 5px;
                font-family: 'Segoe UI';
                font-size: 13px;
            }
        """)
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumWidth(200)
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #A5D6A7;
                border-radius: 3px;
                background: #E8F5E9;
            }
            QProgressBar::chunk {
                background: #4CAF50;
                border-radius: 3px;
            }
        """)
        self.status_bar.addPermanentWidget(self.progress_bar)
        self.status_label = QLabel("🌿 Ready")
        self.status_label.setStyleSheet("color: white; font-weight: bold;")
        self.status_bar.addWidget(self.status_label)
        
        # News ticker
        self.news_ticker = NewsTicker(self)
        main_layout.addWidget(self.news_ticker)
    
    def create_header(self, parent_layout):
        """Create the header with gradient and buttons"""
        header_widget = QWidget()
        header_widget.setFixedHeight(70)
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1B5E20, stop:0.5 #2E7D32, stop:1 #1B5E20);
                border-bottom: 3px solid #4CAF50;
            }
            QPushButton {
                background: rgba(255,255,255,0.15);
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 8px 18px;
                border: 2px solid rgba(255,255,255,0.3);
                border-radius: 8px;
                min-width: 100px;
                font-family: 'Segoe UI';
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.3);
                border-color: #4CAF50;
            }
            QLabel {
                color: white;
                font-family: 'Segoe UI';
            }
        """)
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(15, 0, 15, 0)
        
        # App icon and title
        icon_label = QLabel("🌸")
        icon_label.setStyleSheet("font-size: 32px;")
        header_layout.addWidget(icon_label)
        
        title_label = QLabel("AiNNi Plants Doctor")
        title_label.setStyleSheet("font-size: 26px; font-weight: bold;")
        header_layout.addWidget(title_label)
        
        subtitle = QLabel("AI-Powered Plant Disease Detection")
        subtitle.setStyleSheet("font-size: 13px; color: #A5D6A7; font-style: italic; padding-left: 10px;")
        header_layout.addWidget(subtitle)
        
        header_layout.addStretch()
        
        # Buttons
        btn_style = """
            QPushButton {
                background: rgba(255,255,255,0.15);
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 8px 20px;
                border: 2px solid rgba(255,255,255,0.3);
                border-radius: 8px;
                min-width: 100px;
                font-family: 'Segoe UI';
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.3);
                border-color: #4CAF50;
            }
        """
        
        fs_btn = QPushButton("⛶ Full Screen")
        fs_btn.setStyleSheet(btn_style)
        fs_btn.clicked.connect(self.toggle_full_screen)
        header_layout.addWidget(fs_btn)
        
        exit_btn = QPushButton("✕ Exit")
        exit_btn.setStyleSheet(btn_style + "QPushButton:hover { background: #C62828; border-color: #EF5350; }")
        exit_btn.clicked.connect(self.safe_exit)
        header_layout.addWidget(exit_btn)
        
        parent_layout.addWidget(header_widget)
    
    def create_quote_bar(self, parent_layout):
        """Create the rotating quote bar"""
        quote_widget = QWidget()
        quote_widget.setFixedHeight(40)
        quote_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #E8F5E9, stop:1 #C8E6C9);
                border-bottom: 1px solid #A5D6A7;
            }
            QLabel {
                color: #1B5E20;
                font-size: 14px;
                font-style: italic;
                font-family: 'Georgia';
                padding: 5px 15px;
            }
        """)
        quote_layout = QHBoxLayout(quote_widget)
        quote_layout.setContentsMargins(20, 0, 20, 0)
        
        self.quote_label = QLabel("")
        self.quote_label.setWordWrap(True)
        quote_layout.addWidget(self.quote_label, 1)
        
        # Quote navigation buttons
        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(5)
        
        prev_btn = QPushButton("◀")
        prev_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #2E7D32;
                font-size: 18px;
                border: none;
                padding: 5px 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background: #A5D6A7;
            }
        """)
        prev_btn.clicked.connect(self.prev_quote)
        nav_layout.addWidget(prev_btn)
        
        next_btn = QPushButton("▶")
        next_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #2E7D32;
                font-size: 18px;
                border: none;
                padding: 5px 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background: #A5D6A7;
            }
        """)
        next_btn.clicked.connect(self.next_quote)
        nav_layout.addWidget(next_btn)
        
        quote_layout.addLayout(nav_layout)
        
        parent_layout.addWidget(quote_widget)
    
    def start_quote_timer(self):
        """Start timer for rotating quotes"""
        self.quote_timer = QTimer()
        self.quote_timer.timeout.connect(self.update_quote)
        self.quote_timer.start(8000)
        self.update_quote()
    
    def update_quote(self):
        """Update quote with next in rotation"""
        quote, author = self.quote_manager.get_next_quote()
        if author:
            self.quote_label.setText(f"{quote}  {author}")
        else:
            self.quote_label.setText(quote)
    
    def next_quote(self):
        """Force next quote"""
        self.quote_timer.stop()
        self.update_quote()
        self.quote_timer.start(8000)
    
    def prev_quote(self):
        """Force previous quote"""
        self.quote_timer.stop()
        for _ in range(2):
            self.quote_manager.get_next_quote()
        self.update_quote()
        self.quote_timer.start(8000)
    
    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = self.menuBar()
        menubar.setStyleSheet("""
            QMenuBar {
                background: #1B5E20;
                color: white;
                font-weight: bold;
                font-family: 'Segoe UI';
                font-size: 13px;
            }
            QMenuBar::item {
                background: transparent;
                padding: 5px 15px;
            }
            QMenuBar::item:selected {
                background: #2E7D32;
            }
            QMenu {
                background: #E8F5E9;
                color: #1B5E20;
                border: 1px solid #A5D6A7;
                font-family: 'Segoe UI';
            }
            QMenu::item:selected {
                background: #A5D6A7;
            }
        """)
        
        # File menu
        file_menu = menubar.addMenu("📁 File")
        load_action = QAction("📷 Open Image", self)
        load_action.triggered.connect(self.select_image)
        file_menu.addAction(load_action)
        capture_action = QAction("📸 Capture from Camera", self)
        capture_action.triggered.connect(self.capture_image)
        file_menu.addAction(capture_action)
        file_menu.addSeparator()
        exit_action = QAction("🚪 Exit", self)
        exit_action.triggered.connect(self.safe_exit)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("👁️ View")
        fullscreen_action = QAction("⛶ Full Screen", self)
        fullscreen_action.triggered.connect(self.toggle_full_screen)
        view_menu.addAction(fullscreen_action)
        
        # Help menu
        help_menu = menubar.addMenu("❓ Help")
        about_action = QAction("ℹ️ About", self)
        about_action.triggered.connect(lambda: self.tab_widget.setCurrentIndex(2))
        help_menu.addAction(about_action)
    
    def create_main_tab(self):
        """Create the main detection tab"""
        tab = QWidget()
        tab.setStyleSheet("""
            QWidget { background: #E8F5E9; }
            QPushButton {
                background: #2E7D32;
                color: white;
                padding: 10px 25px;
                border: none;
                border-radius: 10px;
                font-weight: bold;
                font-size: 14px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QPushButton:hover { background: #388E3C; }
            QPushButton:disabled { background: #A5D6A7; color: #666; }
            QFrame {
                background: white;
                border: 2px solid #4CAF50;
                border-radius: 12px;
            }
            QLabel {
                color: #1B5E20;
                font-family: 'Segoe UI';
            }
            QTextEdit {
                background: white;
                border: 1px solid #A5D6A7;
                border-radius: 8px;
                padding: 8px;
                font-family: 'Segoe UI';
                font-size: 13px;
            }
            QProgressBar {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                background: white;
                height: 20px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4CAF50, stop:1 #66BB6A);
                border-radius: 5px;
            }
        """)
        
        layout = QVBoxLayout(tab)
        layout.setSpacing(15)
        
        # Top controls
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        
        self.select_btn = QPushButton("📁 Select Image")
        self.select_btn.clicked.connect(self.select_image)
        controls_layout.addWidget(self.select_btn)
        
        self.capture_btn = QPushButton("📷 Capture")
        self.capture_btn.clicked.connect(self.capture_image)
        controls_layout.addWidget(self.capture_btn)
        
        # Camera test button
        camera_test_btn = QPushButton("🔍 Test Camera")
        camera_test_btn.setStyleSheet("""
            QPushButton {
                background: #1565C0;
                color: white;
                padding: 8px 15px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 12px;
                font-family: 'Segoe UI';
                min-width: 80px;
            }
            QPushButton:hover { background: #1976D2; }
        """)
        camera_test_btn.clicked.connect(self.test_camera)
        controls_layout.addWidget(camera_test_btn)
        
        self.detect_btn = QPushButton("🔬 Detect")
        self.detect_btn.clicked.connect(self.detect_disease)
        self.detect_btn.setEnabled(False)
        controls_layout.addWidget(self.detect_btn)
        
        self.clear_btn = QPushButton("🗑️ Clear")
        self.clear_btn.clicked.connect(self.clear_image)
        controls_layout.addWidget(self.clear_btn)
        
        self.voice_btn = QPushButton("🔊 Voice ON")
        self.voice_btn.setCheckable(True)
        self.voice_btn.setChecked(True)
        self.voice_btn.clicked.connect(self.toggle_voice)
        controls_layout.addWidget(self.voice_btn)
        
        controls_layout.addStretch()
        layout.addLayout(controls_layout)
        
        # Main content
        splitter = QSplitter(Qt.Horizontal)
        splitter.setStyleSheet("QSplitter::handle { background: #A5D6A7; width: 3px; }")
        
        # Left panel
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(15)
        
        # Image frame
        image_frame = QFrame()
        image_layout = QVBoxLayout(image_frame)
        self.image_label = QLabel("🌸 No image selected")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumSize(450, 400)
        self.image_label.setStyleSheet("border: none; background: #f5f5f5; font-size: 18px; color: #666;")
        image_layout.addWidget(self.image_label)
        left_layout.addWidget(image_frame)
        
        # Results
        results_frame = QFrame()
        results_layout = QVBoxLayout(results_frame)
        
        results_title = QLabel("📊 Detection Results")
        results_title.setStyleSheet("font-weight: bold; font-size: 16px; color: #1B5E20;")
        results_layout.addWidget(results_title)
        
        self.result_summary = QLabel("🌱 No detection performed")
        self.result_summary.setAlignment(Qt.AlignCenter)
        self.result_summary.setStyleSheet("font-size: 20px; font-weight: bold; padding: 10px;")
        results_layout.addWidget(self.result_summary)
        
        confidence_layout = QHBoxLayout()
        confidence_layout.addWidget(QLabel("Confidence:"))
        self.confidence_bar = QProgressBar()
        self.confidence_bar.setRange(0, 100)
        self.confidence_bar.setValue(0)
        self.confidence_bar.setMaximumWidth(300)
        confidence_layout.addWidget(self.confidence_bar)
        self.confidence_label = QLabel("0%")
        confidence_layout.addWidget(self.confidence_label)
        confidence_layout.addStretch()
        results_layout.addLayout(confidence_layout)
        
        left_layout.addWidget(results_frame)
        
        # Right panel
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(15)
        
        details_frame = QFrame()
        details_layout = QVBoxLayout(details_frame)
        
        details_title = QLabel("📋 Disease Details & Remedies")
        details_title.setStyleSheet("font-weight: bold; font-size: 16px; color: #1B5E20;")
        details_layout.addWidget(details_title)
        
        self.disease_name_label = QLabel("🌿 No disease detected")
        self.disease_name_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2E7D32; padding: 5px;")
        details_layout.addWidget(self.disease_name_label)
        
        # Description
        desc_label = QLabel("📝 Description:")
        desc_label.setStyleSheet("font-weight: bold; color: #1B5E20;")
        details_layout.addWidget(desc_label)
        self.description_text = QTextEdit()
        self.description_text.setReadOnly(True)
        self.description_text.setMaximumHeight(70)
        details_layout.addWidget(self.description_text)
        
        # Symptoms
        symptoms_label = QLabel("⚠️ Symptoms:")
        symptoms_label.setStyleSheet("font-weight: bold; color: #1B5E20;")
        details_layout.addWidget(symptoms_label)
        self.symptoms_text = QTextEdit()
        self.symptoms_text.setReadOnly(True)
        self.symptoms_text.setMaximumHeight(70)
        details_layout.addWidget(self.symptoms_text)
        
        # Remedies
        remedies_label = QLabel("💊 Remedies & Treatment:")
        remedies_label.setStyleSheet("font-weight: bold; color: #2E7D32;")
        details_layout.addWidget(remedies_label)
        self.remedies_text = QTextEdit()
        self.remedies_text.setReadOnly(True)
        self.remedies_text.setMaximumHeight(70)
        details_layout.addWidget(self.remedies_text)
        
        # Prevention
        prevention_label = QLabel("🛡️ Prevention:")
        prevention_label.setStyleSheet("font-weight: bold; color: #388E3C;")
        details_layout.addWidget(prevention_label)
        self.prevention_text = QTextEdit()
        self.prevention_text.setReadOnly(True)
        self.prevention_text.setMaximumHeight(70)
        details_layout.addWidget(self.prevention_text)
        
        right_layout.addWidget(details_frame)
        
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([550, 650])
        layout.addWidget(splitter)
        
        return tab
    
    def toggle_full_screen(self):
        """Toggle full screen mode"""
        self.is_full_screen = not self.is_full_screen
        if self.is_full_screen:
            self.showFullScreen()
        else:
            self.showNormal()
    
    def safe_exit(self):
        """Safe exit with confirmation"""
        reply = QMessageBox.question(
            self, "Confirm Exit",
            "🌿 Are you sure you want to exit AiNNi Plants Doctor?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            if hasattr(self, 'settings_tab'):
                self.settings_tab.save_settings()
            QApplication.quit()
    
    def select_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Image", "",
            "Image Files (*.jpg *.jpeg *.png *.bmp *.tiff)"
        )
        if file_path:
            self.load_image(file_path)
    
    def test_camera(self):
        """Test if camera is working"""
        try:
            cap = cv2.VideoCapture(0)
            if cap.isOpened():
                ret, frame = cap.read()
                cap.release()
                if ret:
                    self.show_message("Camera Test", "✅ Camera is working properly!", "info")
                    return True
                else:
                    self.show_message("Camera Test", "❌ Camera opened but failed to capture frame", "error")
                    return False
            else:
                self.show_message("Camera Test", "❌ Could not open camera", "error")
                return False
        except Exception as e:
            self.show_message("Camera Test", f"❌ Camera error: {str(e)}", "error")
            return False
    
    def capture_image(self):
        """Open camera dialog with live preview"""
        try:
            cap_test = cv2.VideoCapture(0)
            if not cap_test.isOpened():
                self.show_message("Camera Error", 
                    "Could not access camera. Please check:\n"
                    "1. Camera is connected\n"
                    "2. Camera drivers are installed\n"
                    "3. Camera is not being used by another application",
                    "error")
                return
            cap_test.release()
            
            dialog = CameraDialog(self)
            dialog.exec_()
            
        except Exception as e:
            self.show_message("Camera Error", f"Could not open camera: {str(e)}", "error")
    
    def load_image(self, file_path):
        try:
            pixmap = QPixmap(file_path)
            if pixmap.isNull():
                raise ValueError("Could not load image")
            scaled_pixmap = pixmap.scaled(450, 400, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(scaled_pixmap)
            self.current_image_path = file_path
            self.detect_btn.setEnabled(True)
            self.clear_results()
            self.status_label.setText(f"🌿 Loaded: {os.path.basename(file_path)}")
            if self.voice_btn.isChecked():
                self.voice_guide.speak("Image loaded successfully")
        except Exception as e:
            self.show_message("Error", f"Failed to load image: {str(e)}", "error")
    
    def detect_disease(self):
        if not self.current_image_path:
            self.show_message("Error", "Please select an image first", "warning")
            return
        if not self.model_manager.is_loaded():
            self.show_message("Error", "No model loaded. Select a model in Settings.", "error")
            return
        self.detect_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("🔬 Analyzing...")
        self.detection_thread = DetectionThread(self.model_manager, self.current_image_path)
        self.detection_thread.progress.connect(self.update_progress)
        self.detection_thread.finished.connect(self.on_detection_complete)
        self.detection_thread.error.connect(self.on_detection_error)
        self.detection_thread.start()
    
    def update_progress(self, value):
        self.progress_bar.setValue(value)
    
    def on_detection_complete(self, result):
        self.detect_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("✅ Detection complete")
        self.display_results(result)
        if self.voice_btn.isChecked():
            disease = result.get('disease', '')
            if disease and not result.get('is_healthy', False):
                self.voice_guide.speak(f"Detected {disease}")
            else:
                self.voice_guide.speak("Plant appears healthy")
    
    def on_detection_error(self, error_msg):
        self.detect_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("❌ Error")
        self.show_message("Detection Error", error_msg, "error")
    
    def clear_results(self):
        self.result_summary.setText("🌱 No detection performed")
        self.result_summary.setStyleSheet("font-size: 20px; font-weight: bold; padding: 10px; color: #666;")
        self.confidence_bar.setValue(0)
        self.confidence_label.setText("0%")
        self.disease_name_label.setText("🌿 No disease detected")
        self.description_text.clear()
        self.symptoms_text.clear()
        self.remedies_text.clear()
        self.prevention_text.clear()
    
    def clean_disease_name(self, disease):
        """Clean disease name by removing underscores and formatting properly"""
        if not disease:
            return disease
        
        if '_' in disease:
            disease = disease.replace('_', ' ')
            disease = ' '.join(disease.split())
            
            plant_names = ['apple', 'tomato', 'grape', 'corn', 'peach', 'potato', 
                          'strawberry', 'blueberry', 'cherry', 'raspberry', 'soybean',
                          'squash', 'orange', 'apricot', 'walnut', 'pear', 'fig']
            disease_words = []
            for word in disease.split():
                if word.lower() in plant_names:
                    disease_words.append(word.capitalize())
                else:
                    disease_words.append(word.capitalize())
            disease = ' '.join(disease_words)
        
        return disease
    
    def display_results(self, result):
        """Display detection results with clean disease names"""
        disease = result.get('disease', 'Unknown')
        confidence = result.get('confidence', 0)
        is_healthy = result.get('is_healthy', False)
        
        # Clean the disease name
        disease = self.clean_disease_name(disease)
        
        self.confidence_bar.setValue(int(confidence * 100))
        self.confidence_label.setText(f"{confidence*100:.1f}%")
        
        if is_healthy:
            self.result_summary.setText("✅ PLANT IS HEALTHY")
            self.result_summary.setStyleSheet("font-size: 20px; font-weight: bold; color: #2E7D32; padding: 10px;")
            self.disease_name_label.setText("🌿 Healthy Plant - No Disease Detected")
            self.description_text.setText("The plant appears healthy with no visible signs of disease. Keep up the good care!")
            self.symptoms_text.setText("No symptoms detected.")
            self.remedies_text.setText("Continue regular care and monitoring. Your plant is doing well! 🌱")
            self.prevention_text.setText("Maintain proper watering, fertilization, and pest control practices.")
        else:
            self.result_summary.setText("⚠️ DISEASE DETECTED")
            self.result_summary.setStyleSheet("font-size: 20px; font-weight: bold; color: #C62828; padding: 10px;")
            self.disease_name_label.setText(f"🦠 {disease}")
            
            details = self.disease_db.get_disease_info(disease)
            
            if details:
                self.description_text.setText(details.get('description', 'No description available.'))
                self.symptoms_text.setText(details.get('symptoms', 'No symptoms information available.'))
                self.remedies_text.setText(details.get('remedies', 'No remedy information available.'))
                self.prevention_text.setText(details.get('prevention', 'No prevention information available.'))
            else:
                self.description_text.setText(f"{disease} detected. Consult a plant expert for specific advice.")
                self.symptoms_text.setText("Symptoms may include leaf spots, discoloration, wilting, or stunted growth.")
                self.remedies_text.setText("Treatment options may include fungicides, bactericides, or cultural practices.")
                self.prevention_text.setText("Prevention: crop rotation, proper sanitation, resistant varieties, and integrated pest management.")
    
    def clear_image(self):
        self.image_label.setText("🌸 No image selected")
        self.image_label.setPixmap(QPixmap())
        self.current_image_path = None
        self.detect_btn.setEnabled(False)
        self.clear_results()
        self.status_label.setText("🌿 Ready")
    
    def toggle_voice(self):
        if self.voice_btn.isChecked():
            self.voice_btn.setText("🔊 Voice ON")
            self.voice_guide.enable()
        else:
            self.voice_btn.setText("🔇 Voice OFF")
            self.voice_guide.disable()
    
    def load_settings(self):
        settings_file = "settings.json"
        if os.path.exists(settings_file):
            try:
                with open(settings_file, 'r') as f:
                    settings = json.load(f)
                    self.current_language = settings.get('language', 'en')
                    self.current_theme = settings.get('theme', 'green')
                    model_path = settings.get('model_path', '')
                    if model_path and os.path.exists(model_path):
                        self.model_manager.load_model(model_path)
            except:
                pass
    
    def apply_theme(self):
        self.setStyleSheet("""
            QMainWindow { background: #E8F5E9; }
            QWidget { background: #E8F5E9; }
            QPushButton {
                background: #2E7D32;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 25px;
                font-weight: bold;
                font-family: 'Segoe UI';
                font-size: 14px;
                min-width: 120px;
            }
            QPushButton:hover { background: #388E3C; }
            QPushButton:disabled { background: #A5D6A7; color: #666; }
            QFrame {
                background: white;
                border: 2px solid #4CAF50;
                border-radius: 12px;
            }
            QLabel { color: #1B5E20; font-family: 'Segoe UI'; }
            QTextEdit {
                background: white;
                border: 1px solid #A5D6A7;
                border-radius: 8px;
                padding: 8px;
                font-family: 'Segoe UI';
            }
            QProgressBar {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                background: white;
                height: 20px;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4CAF50, stop:1 #66BB6A);
                border-radius: 5px;
            }
            QTabWidget::pane {
                border: 1px solid #A5D6A7;
                background: #E8F5E9;
            }
            QTabBar::tab {
                background: #C8E6C9;
                color: #1B5E20;
                padding: 12px 30px;
                font-weight: bold;
                font-size: 14px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background: #2E7D32;
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background: #A5D6A7;
            }
            QStatusBar {
                background: #2E7D32;
                color: white;
                padding: 5px;
                font-family: 'Segoe UI';
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #4CAF50;
                border-radius: 10px;
                margin-top: 10px;
                padding-top: 10px;
                font-family: 'Segoe UI';
                background: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 10px 0 10px;
                color: #1B5E20;
            }
            QLineEdit, QComboBox {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                padding: 5px;
                background: white;
                font-family: 'Segoe UI';
            }
            QCheckBox {
                color: #1B5E20;
                font-family: 'Segoe UI';
            }
            QSlider::groove:horizontal {
                border: 1px solid #A5D6A7;
                height: 6px;
                background: #E8F5E9;
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: #2E7D32;
                border: none;
                width: 16px;
                height: 16px;
                margin: -5px 0;
                border-radius: 8px;
            }
            QSlider::handle:horizontal:hover {
                background: #388E3C;
            }
        """)
    
    def show_message(self, title, message, msg_type="info"):
        if msg_type == "error":
            QMessageBox.critical(self, title, message)
        elif msg_type == "warning":
            QMessageBox.warning(self, title, message)
        else:
            QMessageBox.information(self, title, message)