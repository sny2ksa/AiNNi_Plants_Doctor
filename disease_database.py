# disease_database.py
"""
Disease database with detailed information and remedies - Clean names
"""

import json
import os

class DiseaseDatabase:
    """Database of plant diseases with details and remedies"""
    
    def __init__(self):
        self.diseases = self.load_disease_data()
        self.clean_name_cache = {}
    
    def clean_class_name(self, name):
        """Clean class name by removing underscores and formatting properly"""
        if not name:
            return name
        
        # Check cache
        if name in self.clean_name_cache:
            return self.clean_name_cache[name]
        
        # Replace underscores with spaces
        clean = name.replace('_', ' ')
        clean = ' '.join(clean.split())
        
        # Capitalize each word
        words = clean.split()
        clean = ' '.join(word.capitalize() for word in words)
        
        # Fix specific cases
        replacements = {
            'Black Rot': 'Black Rot',
            'Apple Scab': 'Apple Scab',
            'Cedar Apple Rust': 'Cedar Apple Rust',
            'Powdery Mildew': 'Powdery Mildew',
            'Downy Mildew': 'Downy Mildew',
            'Early Blight': 'Early Blight',
            'Late Blight': 'Late Blight',
            'Leaf Mold': 'Leaf Mold',
            'Bacterial Spot': 'Bacterial Spot',
            'Septoria Leaf Spot': 'Septoria Leaf Spot',
            'Gray Leaf Spot': 'Gray Leaf Spot',
            'Northern Leaf Blight': 'Northern Leaf Blight',
            'Common Rust': 'Common Rust',
            'Shot Hole': 'Shot Hole',
            'Leaf Scorch': 'Leaf Scorch',
            'Tomato Healthy': 'Tomato Healthy',
            'Apple Healthy': 'Apple Healthy',
            'Grape Healthy': 'Grape Healthy',
            'Corn Healthy': 'Corn Healthy',
            'Peach Healthy': 'Peach Healthy',
            'Potato Healthy': 'Potato Healthy',
            'Strawberry Healthy': 'Strawberry Healthy',
            'Blueberry Healthy': 'Blueberry Healthy',
            'Cherry Healthy': 'Cherry Healthy',
            'Raspberry Healthy': 'Raspberry Healthy',
            'Soybean Healthy': 'Soybean Healthy',
            'Squash Healthy': 'Squash Healthy',
            'Pepper Bell Healthy': 'Pepper Bell Healthy',
        }
        
        for old, new in replacements.items():
            if old in clean:
                clean = clean.replace(old, new)
        
        self.clean_name_cache[name] = clean
        return clean
    
    def load_disease_data(self):
        """Load disease data from JSON file or use default"""
        # Try to load from file
        db_path = "disease_database.json"
        if os.path.exists(db_path):
            try:
                with open(db_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        
        # Return default database with clean names
        return self.get_default_database()
    
    def get_default_database(self):
        """Return default disease database with clean names"""
        return {
            "Apple Black Rot": {
                "description": "Apple black rot is a fungal disease caused by Botryosphaeria obtusa. It affects apples, pears, and other fruits.",
                "symptoms": "Dark brown to black lesions on leaves and fruit. Fruit develops dark, sunken spots that may ooze. Leaves show purple spots.",
                "remedies": "Apply fungicides containing captan or myclobutanil. Remove infected fruit and branches. Improve air circulation.",
                "prevention": "Plant resistant varieties. Apply preventative fungicides in spring. Remove infected plant material."
            },
            "Apple Scab": {
                "description": "Apple scab is a fungal disease caused by Venturia inaequalis. It is one of the most serious diseases of apples worldwide.",
                "symptoms": "Olive-green to black spots on leaves and fruit. Leaves become distorted and drop prematurely. Fruit develops dark, corky lesions.",
                "remedies": "Apply fungicides containing captan, myclobutanil, or sulfur. Remove and destroy fallen leaves. Prune to improve air circulation.",
                "prevention": "Plant resistant varieties. Apply preventative fungicides in spring. Remove leaf litter in fall."
            },
            "Apple Cedar Rust": {
                "description": "Cedar apple rust is caused by Gymnosporangium juniperi-virginianae. It requires both apple and cedar trees to complete its life cycle.",
                "symptoms": "Bright orange-yellow spots on leaves and fruit. Spots may have black dots in the center. Infected fruit may become deformed.",
                "remedies": "Apply fungicides containing myclobutanil or mancozeb. Remove infected plant parts. Break the disease cycle by removing cedar hosts.",
                "prevention": "Plant resistant varieties. Apply preventative fungicides. Remove cedars within 2 miles if possible."
            },
            "Apple Healthy": {
                "description": "The apple plant is healthy with no signs of disease. Normal growth and development observed.",
                "symptoms": "No visible symptoms. Healthy green leaves, normal growth, and proper fruit development.",
                "remedies": "Continue regular care and maintenance. No treatment needed.",
                "prevention": "Maintain proper watering, fertilization, and pest control practices."
            },
            "Tomato Early Blight": {
                "description": "Early blight is a fungal disease caused by Alternaria solani that affects tomatoes and other Solanaceous crops.",
                "symptoms": "Dark concentric rings on lower leaves that form a target pattern. Lesions may coalesce causing leaf yellowing and death.",
                "remedies": "Apply fungicides containing chlorothalonil or mancozeb. Remove infected leaves. Improve air circulation.",
                "prevention": "Use resistant varieties. Practice crop rotation. Mulch to prevent soil splashing."
            },
            "Tomato Late Blight": {
                "description": "Late blight is a devastating disease caused by Phytophthora infestans that affects tomatoes and potatoes.",
                "symptoms": "Water-soaked lesions on leaves that turn dark brown. White fungal growth on leaf undersides. Fruit develops firm brown spots.",
                "remedies": "Apply fungicides containing copper or mancozeb. Remove infected plants immediately. Avoid overhead watering.",
                "prevention": "Use resistant varieties. Monitor weather conditions. Apply preventative fungicides during favorable conditions."
            },
            "Tomato Leaf Mold": {
                "description": "Leaf mold is caused by the fungus Passalora fulva and is common in greenhouse tomatoes.",
                "symptoms": "Yellow spots on upper leaf surfaces with gray to olive-green mold on lower surfaces. Severe infection causes leaf death.",
                "remedies": "Improve air circulation. Reduce humidity. Apply fungicides containing chlorothalonil or mancozeb.",
                "prevention": "Maintain proper greenhouse ventilation. Reduce humidity. Use resistant varieties."
            },
            "Tomato Healthy": {
                "description": "The tomato plant is healthy with no signs of disease. Proper growth and development observed.",
                "symptoms": "No visible symptoms. Healthy green leaves, proper growth, and good fruit development.",
                "remedies": "Continue regular care and maintenance. No treatment needed.",
                "prevention": "Maintain proper watering, fertilization, and pest control practices."
            },
            "Grape Black Rot": {
                "description": "Black rot is a fungal disease caused by Guignardia bidwellii that affects grapes and other Vitis species.",
                "symptoms": "Circular brown spots on leaves with black borders. Infected fruit becomes dark, shriveled, and mummified.",
                "remedies": "Apply fungicides containing myclobutanil or mancozeb. Remove infected fruit. Improve air circulation.",
                "prevention": "Use resistant varieties. Maintain proper vine spacing. Remove infected plant material."
            },
            "Grape Powdery Mildew": {
                "description": "Powdery mildew is a fungal disease caused by Erysiphe necator that affects grapes worldwide.",
                "symptoms": "White powdery growth on leaves, shoots, and fruit. Leaves may become distorted. Infected fruit may split.",
                "remedies": "Apply sulfur or fungicides containing myclobutanil. Improve air circulation. Remove infected plant parts.",
                "prevention": "Use resistant varieties. Apply preventative sprays. Maintain proper vine spacing and pruning."
            },
            "Corn Gray Leaf Spot": {
                "description": "Gray leaf spot is caused by the fungus Cercospora zeae-maydis and is a serious disease of corn.",
                "symptoms": "Rectangular gray lesions on leaves that are limited by veins. Lesions may coalesce causing significant leaf damage.",
                "remedies": "Apply fungicides containing strobilurin or triazole. Use resistant hybrids. Practice crop rotation.",
                "prevention": "Plant resistant varieties. Reduce tillage to minimize residue. Apply preventative fungicides."
            }
        }
    
    def get_disease_info(self, disease_name):
        """Get disease information by name (with clean name matching)"""
        if not disease_name:
            return None
        
        # Clean the input name
        clean_name = self.clean_class_name(disease_name)
        
        # Try exact match with clean name
        if clean_name in self.diseases:
            return self.diseases[clean_name]
        
        # Try case-insensitive match
        for key, value in self.diseases.items():
            if key.lower() == clean_name.lower():
                return value
        
        # Try partial match
        for key, value in self.diseases.items():
            if key.lower() in clean_name.lower() or clean_name.lower() in key.lower():
                return value
        
        return None
    
    def get_all_diseases(self):
        """Get all disease names"""
        return list(self.diseases.keys())
    
    def add_disease(self, name, info):
        """Add or update disease information"""
        clean_name = self.clean_class_name(name)
        self.diseases[clean_name] = info
        try:
            with open("disease_database.json", 'w', encoding='utf-8') as f:
                json.dump(self.diseases, f, indent=2, ensure_ascii=False)
        except:
            pass
    
    def save_database(self):
        """Save database to file"""
        try:
            with open("disease_database.json", 'w', encoding='utf-8') as f:
                json.dump(self.diseases, f, indent=2, ensure_ascii=False)
        except:
            pass