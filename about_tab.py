# about_tab.py
"""
About tab with application information, author details, plant quote, and author picture
"""

import os
import random
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTextEdit,
                             QPushButton, QHBoxLayout, QFrame, QTabWidget,
                             QScrollArea, QGroupBox, QGridLayout, QApplication)
from PyQt5.QtCore import Qt, QUrl, QTimer
from PyQt5.QtGui import QFont, QPixmap, QIcon, QPainter, QColor, QBrush, QPen, QDesktopServices, QBitmap

class AboutTab(QWidget):
    """About tab showing application information"""
    
    def __init__(self):
        super().__init__()
        self.quotes = []
        self.current_quote_index = 0
        self.init_ui()
        self.load_quotes()
        self.start_quote_timer()
    
    def load_quotes(self):
        """Load quotes from quotes directory or use defaults"""
        quotes_dir = "quotes"
        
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
        
        if os.path.exists(quotes_dir):
            try:
                for filename in os.listdir(quotes_dir):
                    if filename.endswith('.txt'):
                        filepath = os.path.join(quotes_dir, filename)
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
        
        if not self.quotes:
            self.quotes = default_quotes
        
        random.shuffle(self.quotes)
        self.current_quote_index = 0
    
    def start_quote_timer(self):
        """Start timer for rotating quotes"""
        self.quote_timer = QTimer()
        self.quote_timer.timeout.connect(self.update_quote)
        self.quote_timer.start(8000)
        self.update_quote()
    
    def update_quote(self):
        """Update quote with next in rotation"""
        if not self.quotes:
            return
        quote, author = self.quotes[self.current_quote_index]
        self.current_quote_index = (self.current_quote_index + 1) % len(self.quotes)
        
        if author:
            full_quote = f"{quote}  {author}"
        else:
            full_quote = quote
        
        self.quote_display.setText(full_quote)
    
    def load_author_picture(self):
        """Load author's picture from various locations"""
        image_paths = [
            "author.jpg",
            "author.png",
            "author.jpeg",
            "authors/author.jpg",
            "images/author.jpg",
            "profile.jpg",
            "profile.png",
            "author/author.jpg",
            "author/author.png",
        ]
        
        for path in image_paths:
            if os.path.exists(path):
                try:
                    pixmap = QPixmap(path)
                    if not pixmap.isNull():
                        scaled_pixmap = pixmap.scaled(
                            110, 110, 
                            Qt.KeepAspectRatio, 
                            Qt.SmoothTransformation
                        )
                        
                        mask = QBitmap(110, 110)
                        mask.fill(Qt.white)
                        painter = QPainter(mask)
                        painter.setBrush(Qt.black)
                        painter.drawEllipse(0, 0, 110, 110)
                        painter.end()
                        
                        circle_pixmap = QPixmap(110, 110)
                        circle_pixmap.fill(Qt.transparent)
                        painter = QPainter(circle_pixmap)
                        painter.drawPixmap(0, 0, scaled_pixmap)
                        painter.setCompositionMode(QPainter.CompositionMode_DestinationIn)
                        painter.drawPixmap(0, 0, mask)
                        painter.end()
                        
                        self.author_picture.setPixmap(circle_pixmap)
                        return True
                except Exception as e:
                    print(f"Could not load image from {path}: {e}")
        
        return False
    
    def init_ui(self):
        """Initialize the about UI"""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("""
            QScrollArea { 
                background: #E8F5E9; 
                border: none;
            }
            QScrollBar:vertical {
                background: #E8F5E9;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background: #4CAF50;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #2E7D32;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        main_widget = QWidget()
        main_widget.setStyleSheet("background: #E8F5E9;")
        layout = QVBoxLayout(main_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(30, 20, 30, 20)
        
        # App Title
        title = QLabel("🌸🌿🌺 AiNNi Plants Doctor 🌺🌿🌸")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 34px; 
            font-weight: bold; 
            padding: 20px; 
            color: #2E7D32;
            font-family: 'Segoe UI';
        """)
        layout.addWidget(title)
        
        version = QLabel("Version 2.0.0")
        version.setAlignment(Qt.AlignCenter)
        version.setStyleSheet("""
            font-size: 16px; 
            color: #666; 
            font-family: 'Segoe UI';
            padding-bottom: 10px;
        """)
        layout.addWidget(version)
        
        # Decorative separator
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 transparent, stop:0.3 #4CAF50, stop:0.7 #4CAF50, stop:1 transparent);
            height: 3px;
        """)
        layout.addWidget(line)
        
        # Quote Display
        quote_frame = QFrame()
        quote_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #E8F5E9, stop:1 #C8E6C9);
                border: 2px solid #4CAF50;
                border-radius: 15px;
                padding: 15px;
            }
        """)
        quote_layout = QVBoxLayout(quote_frame)
        
        self.quote_display = QLabel("🌱 Loading quote...")
        self.quote_display.setAlignment(Qt.AlignCenter)
        self.quote_display.setWordWrap(True)
        self.quote_display.setStyleSheet("""
            font-size: 18px; 
            font-style: italic; 
            color: #1B5E20;
            font-family: 'Georgia';
            padding: 10px;
        """)
        quote_layout.addWidget(self.quote_display)
        
        nav_layout = QHBoxLayout()
        nav_layout.setSpacing(5)
        
        prev_btn = QPushButton("◀")
        prev_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                color: #2E7D32;
                font-size: 18px;
                border: none;
                padding: 5px 15px;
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
                padding: 5px 15px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background: #A5D6A7;
            }
        """)
        next_btn.clicked.connect(self.next_quote)
        nav_layout.addWidget(next_btn)
        
        nav_layout.addStretch()
        quote_layout.addLayout(nav_layout)
        
        layout.addWidget(quote_frame)
        
        # Author Information
        author_group = QGroupBox("👨‍💻 Author Information")
        author_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold; 
                font-size: 16px; 
                color: #1B5E20;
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
            }
        """)
        author_layout = QHBoxLayout(author_group)
        author_layout.setSpacing(20)
        author_layout.setContentsMargins(15, 10, 15, 10)
        
        # Author Picture
        self.author_picture = QLabel()
        self.author_picture.setAlignment(Qt.AlignCenter)
        self.author_picture.setMinimumSize(120, 120)
        self.author_picture.setMaximumSize(120, 120)
        self.author_picture.setStyleSheet("""
            border: 3px solid #4CAF50;
            border-radius: 60px;
            background: #E8F5E9;
            padding: 5px;
        """)
        
        if not self.load_author_picture():
            self.author_picture.setText("👤")
            self.author_picture.setStyleSheet("""
                border: 3px solid #4CAF50;
                border-radius: 60px;
                background: #E8F5E9;
                font-size: 60px;
                padding: 10px;
            """)
        
        author_layout.addWidget(self.author_picture)
        
        # Author Details
        details_widget = QWidget()
        details_layout = QGridLayout(details_widget)
        details_layout.setVerticalSpacing(8)
        details_layout.setHorizontalSpacing(15)
        details_layout.setContentsMargins(10, 5, 10, 5)
        
        author_info = [
            ("👤 Name:", "Mohammed Shahid Naseem"),
            ("🏢 Company:", "Mecatron Engineering Consultants"),
            ("📍 Location:", "New City Phase 2, Block B, Wah, Islamabad"),
            ("📧 Email:", "sny2ksa@gmail.com"),
            ("📱 Phone:", "+92 335 0888864"),
        ]
        
        for row, (label, value) in enumerate(author_info):
            label_widget = QLabel(label)
            label_widget.setStyleSheet("""
                font-weight: bold; 
                color: #2E7D32; 
                font-family: 'Segoe UI';
                font-size: 13px;
            """)
            value_widget = QLabel(value)
            value_widget.setStyleSheet("""
                color: #333; 
                font-family: 'Segoe UI';
                font-size: 13px;
            """)
            value_widget.setTextInteractionFlags(Qt.TextSelectableByMouse)
            details_layout.addWidget(label_widget, row, 0)
            details_layout.addWidget(value_widget, row, 1)
        
        # Contact Buttons
        contact_layout = QHBoxLayout()
        contact_layout.setSpacing(10)
        contact_layout.setContentsMargins(0, 8, 0, 5)
        
        email_btn = QPushButton("📧 Email")
        email_btn.setStyleSheet("""
            QPushButton {
                background: #2E7D32;
                color: white;
                padding: 8px 25px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
            }
            QPushButton:hover { background: #388E3C; }
        """)
        email_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("mailto:sny2ksa@gmail.com")))
        contact_layout.addWidget(email_btn)
        
        phone_btn = QPushButton("📞 Call")
        phone_btn.setStyleSheet("""
            QPushButton {
                background: #4CAF50;
                color: white;
                padding: 8px 25px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
            }
            QPushButton:hover { background: #66BB6A; }
        """)
        phone_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("tel:+923350888864")))
        contact_layout.addWidget(phone_btn)
        
        website_btn = QPushButton("🌐 LinkedIn")
        website_btn.setStyleSheet("""
            QPushButton {
                background: #1B5E20;
                color: white;
                padding: 8px 25px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
            }
            QPushButton:hover { background: #2E7D32; }
        """)
        website_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://www.linkedin.com/in/shahid-naseem")))
        contact_layout.addWidget(website_btn)
        
        contact_layout.addStretch()
        details_layout.addLayout(contact_layout, len(author_info), 0, 1, 2)
        
        author_layout.addWidget(details_widget)
        author_layout.addStretch()
        
        layout.addWidget(author_group)
        
        # Features Section
        features_group = QGroupBox("🌿 Key Features")
        features_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold; 
                font-size: 16px; 
                color: #1B5E20;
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
            }
        """)
        features_layout = QVBoxLayout(features_group)
        
        features_text = QTextEdit()
        features_text.setReadOnly(True)
        features_text.setStyleSheet("""
            background: #f5f5f5; 
            border: none; 
            font-size: 13px;
            font-family: 'Segoe UI';
            padding: 10px;
            border-radius: 5px;
        """)
        features_text.setHtml("""
        <ul style="margin: 5px; padding-left: 20px; line-height: 2.0;">
            <li><b>🧠 AI-Powered Detection</b> - Uses EfficientNet model with 90 plant disease classes</li>
            <li><b>🌍 Multi-Language Support</b> - English, Urdu, and Arabic</li>
            <li><b>🎙️ Voice Guidance</b> - Real-time voice feedback for results</li>
            <li><b>🎨 Beautiful Theme</b> - Olive Green + Parrot Green design</li>
            <li><b>📷 Multiple Input Methods</b> - Image upload and camera capture</li>
            <li><b>📊 Detailed Results</b> - Disease identification with confidence scores</li>
            <li><b>💊 Disease Database</b> - Symptoms, remedies, and prevention tips</li>
            <li><b>🔧 Model Management</b> - Load and switch between different models</li>
            <li><b>🖥️ Full Screen Mode</b> - Immersive experience with full screen support</li>
        </ul>
        """)
        features_text.setMaximumHeight(200)
        features_layout.addWidget(features_text)
        layout.addWidget(features_group)
        
        # Technical Details
        tech_group = QGroupBox("⚙️ Technical Details")
        tech_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold; 
                font-size: 16px; 
                color: #1B5E20;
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
            }
        """)
        tech_layout = QVBoxLayout(tech_group)
        
        tech_text = QTextEdit()
        tech_text.setReadOnly(True)
        tech_text.setStyleSheet("""
            background: #f5f5f5; 
            border: none; 
            font-size: 13px;
            font-family: 'Segoe UI';
            padding: 10px;
            border-radius: 5px;
        """)
        tech_text.setHtml("""
        <ul style="margin: 5px; padding-left: 20px; line-height: 2.0;">
            <li><b>Framework:</b> PyQt5 + PyTorch</li>
            <li><b>Model:</b> EfficientNet-B0 (97.2% accuracy)</li>
            <li><b>Training Data:</b> 140,140 images, 90 classes</li>
            <li><b>Languages:</b> English, Urdu, Arabic</li>
            <li><b>Voice Engine:</b> pyttsx3</li>
            <li><b>Database:</b> 90+ diseases with detailed information</li>
        </ul>
        """)
        tech_text.setMaximumHeight(150)
        tech_layout.addWidget(tech_text)
        layout.addWidget(tech_group)
        
        # Footer
        footer = QLabel("🌸🌿🌺 © 2026 Mecatron Engineering Consultants - All Rights Reserved 🌺🌿🌸")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("""
            font-size: 14px; 
            color: #1B5E20; 
            padding: 20px;
            font-family: 'Segoe UI';
            font-weight: bold;
        """)
        layout.addWidget(footer)
        
        layout.addStretch()
        scroll.setWidget(main_widget)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
    
    def next_quote(self):
        """Force next quote"""
        self.quote_timer.stop()
        self.update_quote()
        self.quote_timer.start(8000)
    
    def prev_quote(self):
        """Force previous quote"""
        self.quote_timer.stop()
        if self.current_quote_index >= 2:
            self.current_quote_index -= 2
        else:
            self.current_quote_index = len(self.quotes) - (2 - self.current_quote_index)
        self.update_quote()
        self.quote_timer.start(8000)