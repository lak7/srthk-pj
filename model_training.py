"""
Human Eye Disease Prediction System
ML Model Training Script
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import pickle 
import cv2
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# Configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 20
LEARNING_RATE = 0.001

# Disease classes
DISEASE_CLASSES = {
    0: 'Normal',
    1: 'Diabetic Retinopathy',
    2: 'Cataracts',
    3: 'Glaucoma',
    4: 'Age-related Macular Degeneration'
}

class EyeDiseasePredictor:
    """Class to handle model training and prediction"""
    
    def __init__(self, model_path='models/eye_disease_model.h5'):
        self.model_path = model_path
        self.model = None
        self.label_encoder = LabelEncoder()
        os.makedirs('models', exist_ok=True)
        
    def build_model(self):
        """
        Build CNN model for eye disease detection
        Using Transfer Learning with MobileNetV2
        """
        print("Building CNN Model with MobileNetV2...")
        
        try:
            base_model = keras.applications.MobileNetV2(
                input_shape=(IMG_SIZE, IMG_SIZE, 3),
                include_top=False,
                weights='imagenet'
            )
        except Exception as e:
            print(
                f"Warning: could not load ImageNet weights ({e}). "
                "Training MobileNet from scratch (run Install Certificates.command on macOS Python.org builds to fix SSL)."
            )
            base_model = keras.applications.MobileNetV2(
                input_shape=(IMG_SIZE, IMG_SIZE, 3),
                include_top=False,
                weights=None
            )
        
        # Freeze base model layers
        base_model.trainable = False
        
        # Create model
        model = keras.Sequential([
            keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),
            
            # Data augmentation
            layers.RandomFlip("horizontal"),
            layers.RandomRotation(0.1),
            layers.RandomZoom(0.1),
            
            # Normalization
            layers.Rescaling(1./127.5, offset=-1),
            
            # Base model
            base_model,
            
            # Global average pooling
            layers.GlobalAveragePooling2D(),
            
            # Dense layers
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(5, activation='softmax')  # 5 disease classes
        ])
        
        # Compile model
        optimizer = keras.optimizers.Adam(learning_rate=LEARNING_RATE)
        model.compile(
            optimizer=optimizer,
            loss='categorical_crossentropy',
            metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
        )
        
        print(model.summary())
        self.model = model
        return model
    
    def create_synthetic_data(self, num_samples=500):
        """
        Create synthetic eye fundus images for demonstration
        In production, use real medical datasets like:
        - Diabetic Retinopathy Detection (Kaggle)
        - EyePACS dataset
        - MESSIDOR dataset
        """
        print(f"Creating synthetic training data ({num_samples} samples)...")
        
        X = []
        y = []
        
        for disease_idx in range(5):
            for _ in range(num_samples // 5):
                # Create synthetic fundus-like image
                img = np.ones((IMG_SIZE, IMG_SIZE, 3), dtype=np.uint8) * 30  # Dark background
                
                # Add vessel-like patterns
                for i in range(50):
                    x1 = np.random.randint(0, IMG_SIZE)
                    y1 = np.random.randint(0, IMG_SIZE)
                    x2 = np.random.randint(0, IMG_SIZE)
                    y2 = np.random.randint(0, IMG_SIZE)
                    cv2.line(img, (x1, y1), (x2, y2), (100, 150, 100), 1)
                
                # Add optic disk
                cv2.circle(img, (IMG_SIZE//3, IMG_SIZE//3), 30, (200, 150, 100), -1)
                
                # Add disease-specific features
                if disease_idx == 1:  # Diabetic Retinopathy
                    cv2.circle(img, (IMG_SIZE//2, IMG_SIZE//2), 15, (150, 50, 50), -1)
                elif disease_idx == 2:  # Cataracts
                    cv2.circle(img, (IMG_SIZE//2, IMG_SIZE//2), 40, (180, 180, 180), -1)
                elif disease_idx == 3:  # Glaucoma
                    cv2.circle(img, (IMG_SIZE//3, IMG_SIZE//3), 35, (80, 80, 80), -1)
                elif disease_idx == 4:  # Age-related Macular Degeneration
                    cv2.circle(img, (IMG_SIZE//2, IMG_SIZE//2), 20, (100, 50, 50), -1)
                
                # Add noise
                noise = np.random.normal(0, 10, img.shape).astype(np.uint8)
                img = cv2.add(img, noise)
                
                X.append(img)
                y.append(disease_idx)
        
        X = np.array(X, dtype=np.float32)
        y = np.array(y)
        
        print(f"Created data shape: {X.shape}")
        return X, y
    
    def train(self, X=None, y=None, epochs=EPOCHS):
        """Train the model"""
        
        if X is None or y is None:
            print("Creating synthetic data for training...")
            X, y = self.create_synthetic_data()
        
        # Encode labels
        y_encoded = keras.utils.to_categorical(y, 5)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42
        )
        
        print(f"Training set shape: {X_train.shape}")
        print(f"Test set shape: {X_test.shape}")
        
        # Callbacks
        callbacks = [
            keras.callbacks.EarlyStopping(
                monitor='val_loss',
                patience=3,
                restore_best_weights=True
            ),
            keras.callbacks.ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=2,
                min_lr=0.00001
            )
        ]
        
        # Train model
        history = self.model.fit(
            X_train, y_train,
            batch_size=BATCH_SIZE,
            epochs=epochs,
            validation_data=(X_test, y_test),
            callbacks=callbacks,
            verbose=1
        )
        
        # Evaluate
        test_loss, test_accuracy, test_precision, test_recall = self.model.evaluate(X_test, y_test)
        print(f"\nTest Accuracy: {test_accuracy:.4f}")
        print(f"Test Precision: {test_precision:.4f}")
        print(f"Test Recall: {test_recall:.4f}")
        
        # Save model
        self.save_model()
        
        return history
    
    def save_model(self):
        """Save trained model"""
        self.model.save(self.model_path)
        print(f"Model saved to {self.model_path}")
    
    def load_model(self):
        """Load pre-trained model"""
        if os.path.exists(self.model_path):
            self.model = keras.models.load_model(self.model_path)
            print(f"Model loaded from {self.model_path}")
            return True
        return False
    
    def preprocess_image(self, image_path):
        """Preprocess image for prediction"""
        try:
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError("Could not read image")
            
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            img = img / 255.0
            return np.expand_dims(img, axis=0)
        except Exception as e:
            print(f"Error preprocessing image: {e}")
            return None
    
    def predict(self, image_path):
        """Predict disease from image"""
        if self.model is None:
            self.load_model()
        
        img = self.preprocess_image(image_path)
        if img is None:
            return None
        
        predictions = self.model.predict(img, verbose=0)
        disease_idx = np.argmax(predictions[0])
        confidence = predictions[0][disease_idx]
        
        return {
            'disease': DISEASE_CLASSES[disease_idx],
            'disease_code': disease_idx,
            'confidence': float(confidence),
            'all_predictions': {
                DISEASE_CLASSES[i]: float(predictions[0][i]) 
                for i in range(5)
            }
        }


if __name__ == "__main__":
    # Initialize predictor
    predictor = EyeDiseasePredictor()
    
    # Build model
    predictor.build_model()
    
    # Train model
    predictor.train(epochs=EPOCHS)
    
    print("\n✅ Model training completed and saved!")
