# settings_tab.py
"""
Settings tab with all configuration options
"""

import os
import json
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QComboBox, QPushButton, QFileDialog, QGroupBox,
                             QCheckBox, QSpinBox, QSlider, QLineEdit,
                             QFormLayout, QTabWidget, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal

class SettingsTab(QWidget):
    """Settings tab for application configuration"""
    
    settings_changed = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        self.init_ui()
        self.load_settings()
    
    def init_ui(self):
        """Initialize the settings UI"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Model settings group
        model_group = QGroupBox("🧠 Model Settings")
        model_group.setStyleSheet("""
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
        """)
        model_layout = QFormLayout(model_group)
        model_layout.setSpacing(10)
        
        self.model_path_edit = QLineEdit()
        self.model_path_edit.setPlaceholderText("Select model file (.pth)")
        self.model_path_edit.setStyleSheet("""
            QLineEdit {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                padding: 8px;
                font-family: 'Segoe UI';
            }
        """)
        model_layout.addRow("Model Path:", self.model_path_edit)
        
        model_buttons = QHBoxLayout()
        self.select_model_btn = QPushButton("📁 Browse")
        self.select_model_btn.setStyleSheet("""
            QPushButton {
                background: #2E7D32;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 12px;
                font-family: 'Segoe UI';
                min-width: 80px;
            }
            QPushButton:hover { background: #388E3C; }
        """)
        self.select_model_btn.clicked.connect(self.select_model)
        model_buttons.addWidget(self.select_model_btn)
        
        self.load_model_btn = QPushButton("🔬 Load Model")
        self.load_model_btn.setStyleSheet("""
            QPushButton {
                background: #4CAF50;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 12px;
                font-family: 'Segoe UI';
                min-width: 80px;
            }
            QPushButton:hover { background: #66BB6A; }
        """)
        self.load_model_btn.clicked.connect(self.load_model)
        model_buttons.addWidget(self.load_model_btn)
        model_layout.addRow("", model_buttons)
        
        self.model_status = QLabel("No model loaded")
        self.model_status.setStyleSheet("color: orange; font-weight: bold; font-family: 'Segoe UI';")
        model_layout.addRow("Status:", self.model_status)
        
        layout.addWidget(model_group)
        
        # General settings group
        general_group = QGroupBox("⚙️ General Settings")
        general_group.setStyleSheet("""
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
        """)
        general_layout = QFormLayout(general_group)
        general_layout.setSpacing(10)
        
        self.language_combo = QComboBox()
        self.language_combo.addItem("English", "en")
        self.language_combo.addItem("اردو (Urdu)", "ur")
        self.language_combo.addItem("العربية (Arabic)", "ar")
        self.language_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                padding: 5px;
                background: white;
                font-family: 'Segoe UI';
            }
        """)
        self.language_combo.currentIndexChanged.connect(self.on_language_change)
        general_layout.addRow("Language:", self.language_combo)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItem("Green", "green")
        self.theme_combo.addItem("Dark", "dark")
        self.theme_combo.addItem("Light", "light")
        self.theme_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #A5D6A7;
                border-radius: 5px;
                padding: 5px;
                background: white;
                font-family: 'Segoe UI';
            }
        """)
        self.theme_combo.currentIndexChanged.connect(self.on_theme_change)
        general_layout.addRow("Theme:", self.theme_combo)
        
        layout.addWidget(general_group)
        
        # Detection settings group
        detection_group = QGroupBox("🔬 Detection Settings")
        detection_group.setStyleSheet("""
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
        """)
        detection_layout = QFormLayout(detection_group)
        detection_layout.setSpacing(10)
        
        self.confidence_slider = QSlider(Qt.Horizontal)
        self.confidence_slider.setRange(0, 100)
        self.confidence_slider.setValue(50)
        self.confidence_slider.setStyleSheet("""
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
        self.confidence_slider.valueChanged.connect(self.on_confidence_change)
        detection_layout.addRow("Confidence Threshold:", self.confidence_slider)
        
        self.confidence_label = QLabel("50%")
        self.confidence_label.setStyleSheet("color: #1B5E20; font-weight: bold; font-family: 'Segoe UI';")
        detection_layout.addRow("", self.confidence_label)
        
        self.voice_check = QCheckBox()
        self.voice_check.setChecked(True)
        self.voice_check.setStyleSheet("QCheckBox { color: #1B5E20; font-family: 'Segoe UI'; }")
        self.voice_check.toggled.connect(self.on_voice_toggle)
        detection_layout.addRow("Voice Guidance:", self.voice_check)
        
        layout.addWidget(detection_group)
        
        # Save/Reset buttons
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton("💾 Save Settings")
        self.save_btn.setStyleSheet("""
            QPushButton {
                background: #2E7D32;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QPushButton:hover { background: #388E3C; }
        """)
        self.save_btn.clicked.connect(self.save_settings)
        button_layout.addWidget(self.save_btn)
        
        self.reset_btn = QPushButton("🔄 Reset Defaults")
        self.reset_btn.setStyleSheet("""
            QPushButton {
                background: #C62828;
                color: white;
                padding: 10px 30px;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                font-family: 'Segoe UI';
                min-width: 120px;
            }
            QPushButton:hover { background: #D32F2F; }
        """)
        self.reset_btn.clicked.connect(self.reset_settings)
        button_layout.addWidget(self.reset_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        layout.addStretch()
    
    def select_model(self):
        """Select model file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Model File", "models",
            "Model Files (*.pth *.pt);;All Files (*)"
        )
        
        if file_path:
            self.model_path_edit.setText(file_path)
    
    def load_model(self):
        """Load the selected model"""
        model_path = self.model_path_edit.text()
        if not model_path:
            QMessageBox.warning(self, "Warning", "Please select a model file first.")
            return
        
        if not os.path.exists(model_path):
            QMessageBox.warning(self, "Warning", "Model file does not exist.")
            return
        
        try:
            if self.parent_window:
                success = self.parent_window.model_manager.load_model(model_path)
                if success:
                    self.model_status.setText(f"✅ Model loaded: {os.path.basename(model_path)}")
                    self.model_status.setStyleSheet("color: green; font-weight: bold; font-family: 'Segoe UI';")
                    QMessageBox.information(self, "Success", "Model loaded successfully!")
                else:
                    self.model_status.setText("❌ Failed to load model")
                    self.model_status.setStyleSheet("color: red; font-weight: bold; font-family: 'Segoe UI';")
                    QMessageBox.warning(self, "Error", "Failed to load model.")
        except Exception as e:
            self.model_status.setText(f"❌ Error: {str(e)}")
            self.model_status.setStyleSheet("color: red; font-weight: bold; font-family: 'Segoe UI';")
            QMessageBox.critical(self, "Error", f"Error loading model: {str(e)}")
    
    def on_language_change(self, index):
        """Handle language change"""
        language_code = self.language_combo.currentData()
        if self.parent_window:
            self.parent_window.current_language = language_code
        self.settings_changed.emit()
    
    def on_theme_change(self, index):
        """Handle theme change"""
        theme = self.theme_combo.currentData()
        if self.parent_window:
            self.parent_window.current_theme = theme
            self.parent_window.apply_theme()
        self.settings_changed.emit()
    
    def on_confidence_change(self, value):
        """Handle confidence threshold change"""
        self.confidence_label.setText(f"{value}%")
        if self.parent_window:
            self.parent_window.model_manager.set_confidence(value / 100.0)
    
    def on_voice_toggle(self, checked):
        """Handle voice guidance toggle"""
        if self.parent_window and hasattr(self.parent_window, 'voice_btn'):
            self.parent_window.voice_btn.setChecked(checked)
            if checked:
                self.parent_window.voice_guide.enable()
            else:
                self.parent_window.voice_guide.disable()
    
    def load_settings(self):
        """Load settings from file"""
        settings_file = "settings.json"
        if os.path.exists(settings_file):
            try:
                with open(settings_file, 'r') as f:
                    settings = json.load(f)
                    
                    lang = settings.get('language', 'en')
                    index = self.language_combo.findData(lang)
                    if index >= 0:
                        self.language_combo.setCurrentIndex(index)
                    
                    theme = settings.get('theme', 'green')
                    index = self.theme_combo.findData(theme)
                    if index >= 0:
                        self.theme_combo.setCurrentIndex(index)
                    
                    model_path = settings.get('model_path', '')
                    if model_path:
                        self.model_path_edit.setText(model_path)
                        if os.path.exists(model_path):
                            self.model_status.setText(f"✅ Model: {os.path.basename(model_path)}")
                            self.model_status.setStyleSheet("color: green; font-weight: bold; font-family: 'Segoe UI';")
                    
                    confidence = settings.get('confidence', 0.5)
                    self.confidence_slider.setValue(int(confidence * 100))
                    
                    voice_enabled = settings.get('voice_guidance', True)
                    self.voice_check.setChecked(voice_enabled)
            except:
                pass
    
    def save_settings(self):
        """Save settings to file"""
        settings = {
            'language': self.language_combo.currentData(),
            'theme': self.theme_combo.currentData(),
            'model_path': self.model_path_edit.text(),
            'confidence': self.confidence_slider.value() / 100.0,
            'voice_guidance': self.voice_check.isChecked()
        }
        
        try:
            with open('settings.json', 'w') as f:
                json.dump(settings, f, indent=2)
            QMessageBox.information(self, "Success", "Settings saved successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save settings: {str(e)}")
    
    def reset_settings(self):
        """Reset settings to defaults"""
        reply = QMessageBox.question(
            self, "Confirm Reset",
            "Are you sure you want to reset all settings to defaults?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.language_combo.setCurrentIndex(0)
            self.theme_combo.setCurrentIndex(0)
            self.model_path_edit.clear()
            self.model_status.setText("No model loaded")
            self.model_status.setStyleSheet("color: orange; font-weight: bold; font-family: 'Segoe UI';")
            self.confidence_slider.setValue(50)
            self.voice_check.setChecked(True)
            self.save_settings()
            QMessageBox.information(self, "Success", "Settings reset to defaults!")