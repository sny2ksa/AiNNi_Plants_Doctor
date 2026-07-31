# model_manager.py
"""
Model management and inference - With clean disease names
"""

import os
import torch
import torch.nn as nn
from torchvision import models, transforms
import json
import numpy as np
from PIL import Image
import cv2
import warnings
warnings.filterwarnings('ignore')

class ModelManager:
    """Load and run PyTorch models from checkpoints"""
    
    def __init__(self):
        self.model = None
        self.model_path = None
        self.class_mapping = None
        self.num_classes = 0
        self.class_names = {}
        self.is_loaded_flag = False
        self.confidence_threshold = 0.5
    
    def clean_class_name(self, name):
        """Clean class name by removing underscores and formatting properly"""
        if not name:
            return name
        
        # Replace underscores with spaces
        name = name.replace('_', ' ')
        
        # Remove extra spaces
        name = ' '.join(name.split())
        
        # Handle special cases
        replacements = {
            ' Apple ': ' Apple ',
            ' Black ': ' Black ',
            ' Rot ': ' Rot ',
            ' Scab ': ' Scab ',
            ' Rust ': ' Rust ',
            ' Blight ': ' Blight ',
            ' Spot ': ' Spot ',
            ' Leaf ': ' Leaf ',
            ' Mold ': ' Mold ',
            ' Mildew ': ' Mildew ',
            ' Mosaic ': ' Mosaic ',
            ' Virus ': ' Virus ',
            ' Bacterial ': ' Bacterial ',
            ' Fungal ': ' Fungal ',
            ' Healthy ': ' Healthy ',
            ' Normal ': ' Normal ',
            ' Powdery ': ' Powdery ',
            ' Downy ': ' Downy ',
            ' Early ': ' Early ',
            ' Late ': ' Late ',
            ' Septoria ': ' Septoria ',
            ' Cercospora ': ' Cercospora ',
            ' Anthracnose ': ' Anthracnose ',
            ' Esca ': ' Esca ',
            ' Huanglongbing ': ' Huanglongbing ',
            ' Greening ': ' Greening ',
            ' Scorch ': ' Scorch ',
            ' Shot ': ' Shot ',
            ' Hole ': ' Hole ',
            ' Purple ': ' Purple ',
            ' Brown ': ' Brown ',
            ' Gray ': ' Gray ',
            ' Northern ': ' Northern ',
            ' Common ': ' Common ',
            ' Cedar ': ' Cedar ',
            ' Apple ': 'Apple ',
            ' Grape ': 'Grape ',
            ' Tomato ': 'Tomato ',
            ' Corn ': 'Corn ',
            ' Peach ': 'Peach ',
            ' Pepper ': 'Pepper ',
            ' Potato ': 'Potato ',
            ' Strawberry ': 'Strawberry ',
            ' Blueberry ': 'Blueberry ',
            ' Cherry ': 'Cherry ',
            ' Raspberry ': 'Raspberry ',
            ' Soybean ': 'Soybean ',
            ' Squash ': 'Squash ',
            ' Orange ': 'Orange ',
            ' Apricot ': 'Apricot ',
            ' Walnut ': 'Walnut ',
            ' Pear ': 'Pear ',
            ' Fig ': 'Fig ',
            ' Persimmon ': 'Persimmon ',
            ' Lokat ': 'Lokat ',
        }
        
        for old, new in replacements.items():
            name = name.replace(old, new)
        
        # Capitalize each word
        words = name.split()
        name = ' '.join(word.capitalize() for word in words)
        
        # Fix specific cases
        name = name.replace('Black Rot', 'Black Rot')
        name = name.replace('Apple Scab', 'Apple Scab')
        name = name.replace('Cedar Apple Rust', 'Cedar Apple Rust')
        name = name.replace('Powdery Mildew', 'Powdery Mildew')
        name = name.replace('Downy Mildew', 'Downy Mildew')
        name = name.replace('Early Blight', 'Early Blight')
        name = name.replace('Late Blight', 'Late Blight')
        name = name.replace('Leaf Mold', 'Leaf Mold')
        name = name.replace('Bacterial Spot', 'Bacterial Spot')
        name = name.replace('Septoria Leaf Spot', 'Septoria Leaf Spot')
        name = name.replace('Gray Leaf Spot', 'Gray Leaf Spot')
        name = name.replace('Northern Leaf Blight', 'Northern Leaf Blight')
        name = name.replace('Common Rust', 'Common Rust')
        name = name.replace('Shot Hole', 'Shot Hole')
        name = name.replace('Leaf Scorch', 'Leaf Scorch')
        
        return name
    
    def load_model(self, model_path):
        """Load a PyTorch model from checkpoint"""
        try:
            if not os.path.exists(model_path):
                print(f"❌ File not found: {model_path}")
                return False
            
            print(f"Loading model from: {model_path}")
            
            # Load checkpoint
            checkpoint = torch.load(model_path, map_location='cpu')
            print(f"✅ Loaded checkpoint with keys: {list(checkpoint.keys())}")
            
            # Get class mapping
            self.class_mapping = checkpoint.get('class_mapping')
            if self.class_mapping:
                self.num_classes = self.class_mapping.get('num_classes', 90)
                idx_to_class = self.class_mapping.get('idx_to_class', {})
                # Clean the class names
                self.class_names = {}
                for k, v in idx_to_class.items():
                    clean_name = self.clean_class_name(v)
                    self.class_names[int(k)] = clean_name
                print(f"✅ Found {self.num_classes} classes with clean names")
                
                # Print sample classes
                print("\n📋 Sample classes:")
                for i in range(min(10, self.num_classes)):
                    print(f"  {i}: {self.class_names.get(i, 'Unknown')}")
            else:
                print("⚠️ No class mapping found, using defaults")
                self.num_classes = 38
                self.class_names = self.get_default_classes()
            
            # Get model state dict
            state_dict = checkpoint.get('model_state_dict')
            if not state_dict:
                if 'model_state_dict' in checkpoint:
                    state_dict = checkpoint['model_state_dict']
                else:
                    print("❌ No model_state_dict found")
                    return False
            
            # Create model architecture
            print("\n🔧 Creating model architecture...")
            model = self.create_model(self.num_classes)
            
            # Load weights with compatibility fixes
            try:
                # Remove 'module.' prefix if present
                cleaned_state = {}
                for k, v in state_dict.items():
                    if k.startswith('module.'):
                        cleaned_state[k[7:]] = v
                    else:
                        cleaned_state[k] = v
                
                # Filter mismatched keys
                model_state = model.state_dict()
                filtered_state = {}
                skipped_keys = []
                for k, v in cleaned_state.items():
                    if k in model_state:
                        if model_state[k].shape == v.shape:
                            filtered_state[k] = v
                        else:
                            skipped_keys.append(f"{k} (shape mismatch)")
                    else:
                        skipped_keys.append(f"{k} (not found)")
                
                if skipped_keys:
                    print(f"⚠️ Skipped {len(skipped_keys)} keys")
                    for key in skipped_keys[:3]:
                        print(f"  - {key}")
                    if len(skipped_keys) > 3:
                        print(f"  ... and {len(skipped_keys)-3} more")
                
                model.load_state_dict(filtered_state, strict=False)
                print("✅ Model weights loaded successfully")
                
            except Exception as e:
                print(f"⚠️ Warning loading weights: {e}")
                model.load_state_dict(state_dict, strict=False)
                print("✅ Model loaded with strict=False")
            
            self.model = model
            self.model.eval()
            self.model_path = model_path
            self.is_loaded_flag = True
            
            print(f"\n✅ Model ready for inference")
            print(f"   Classes: {self.num_classes}")
            print(f"   Device: {'CUDA' if torch.cuda.is_available() else 'CPU'}")
            return True
            
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            import traceback
            traceback.print_exc()
            self.is_loaded_flag = False
            return False
    
    def create_model(self, num_classes):
        """Create the model architecture"""
        model = models.efficientnet_b0(weights=None)
        num_features = model.classifier[1].in_features
        model.classifier = nn.Sequential(
            nn.Dropout(0.3),
            nn.Linear(num_features, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, num_classes)
        )
        return model
    
    def get_default_classes(self):
        """Return default class names with clean formatting"""
        return {
            0: "Apple Scab",
            1: "Apple Black Rot",
            2: "Apple Cedar Rust",
            3: "Apple Healthy",
            4: "Blueberry Healthy",
            5: "Cherry Healthy",
            6: "Cherry Powdery Mildew",
            7: "Corn Cercospora Leaf Spot",
            8: "Corn Common Rust",
            9: "Corn Healthy",
            10: "Corn Northern Leaf Blight",
            11: "Grape Black Rot",
            12: "Grape Esca",
            13: "Grape Leaf Blight",
            14: "Grape Healthy",
            15: "Orange Huanglongbing",
            16: "Peach Bacterial Spot",
            17: "Peach Healthy",
            18: "Pepper Bell Bacterial Spot",
            19: "Pepper Bell Healthy",
            20: "Potato Early Blight",
            21: "Potato Late Blight",
            22: "Potato Healthy",
            23: "Raspberry Healthy",
            24: "Soybean Healthy",
            25: "Squash Powdery Mildew",
            26: "Strawberry Healthy",
            27: "Strawberry Leaf Scorch",
            28: "Tomato Bacterial Spot",
            29: "Tomato Early Blight",
            30: "Tomato Late Blight",
            31: "Tomato Leaf Mold",
            32: "Tomato Septoria Leaf Spot",
            33: "Tomato Spider Mites",
            34: "Tomato Target Spot",
            35: "Tomato Mosaic Virus",
            36: "Tomato Yellow Leaf Curl Virus",
            37: "Tomato Healthy"
        }
    
    def is_loaded(self):
        """Check if model is loaded"""
        return self.is_loaded_flag and self.model is not None
    
    def set_confidence(self, threshold):
        """Set confidence threshold"""
        self.confidence_threshold = max(0.0, min(1.0, threshold))
    
    def predict(self, image_path):
        """Run inference on an image"""
        if not self.is_loaded():
            raise RuntimeError("No model loaded")
        
        try:
            # Load and preprocess image
            transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                                   std=[0.229, 0.224, 0.225])
            ])
            
            image = Image.open(image_path).convert('RGB')
            input_tensor = transform(image).unsqueeze(0)
            
            # Move to device if available
            device = next(self.model.parameters()).device
            input_tensor = input_tensor.to(device)
            
            # Run inference
            with torch.no_grad():
                outputs = self.model(input_tensor)
                probabilities = torch.softmax(outputs, dim=1)
                confidence, class_id = torch.max(probabilities, 1)
            
            confidence = confidence.item()
            class_id = class_id.item()
            
            # Get clean class name
            class_name = self.class_names.get(class_id, f"Class {class_id}")
            
            # Determine if healthy
            is_healthy = 'healthy' in class_name.lower() or 'normal' in class_name.lower()
            
            return {
                'disease': class_name,
                'confidence': float(confidence),
                'class_name': class_name,
                'is_healthy': is_healthy,
                'class_id': class_id,
                'boxes': [],
                'raw_results': None
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            import traceback
            traceback.print_exc()
            return {
                'disease': 'Error',
                'confidence': 0.0,
                'class_name': f'Error: {str(e)}',
                'is_healthy': False,
                'boxes': [],
                'raw_results': None,
                'error': str(e)
            }
    
    def predict_batch(self, image_paths):
        """Run inference on multiple images"""
        results = []
        for path in image_paths:
            try:
                result = self.predict(path)
                results.append(result)
            except Exception as e:
                results.append({
                    'disease': 'Error',
                    'confidence': 0.0,
                    'class_name': f'Error: {str(e)}',
                    'is_healthy': False,
                    'boxes': [],
                    'raw_results': None,
                    'error': str(e)
                })
        return results
    
    def get_model_info(self):
        """Get information about the loaded model"""
        if not self.is_loaded():
            return "No model loaded"
        
        class_list = list(self.class_names.values())[:10] if self.class_names else []
        return {
            'type': 'PyTorch (EfficientNet)',
            'path': self.model_path,
            'classes': self.num_classes,
            'class_names': class_list + (['...'] if len(class_list) > 10 else [])
        }