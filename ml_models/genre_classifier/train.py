"""
Training script for genre classification model.

This script trains a machine learning model to classify
podcast audio into different genres based on audio features.
"""

import librosa
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os
from pathlib import Path
from typing import List, Tuple, Dict
import argparse


class GenreClassifier:
    """Genre classification model for podcast audio."""
    
    def __init__(self):
        """Initialize the classifier."""
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = []
        self.genres = ['true_crime', 'comedy', 'business', 'general']
    
    def extract_features(self, audio_path: str) -> np.ndarray:
        """
        Extract audio features for classification.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Feature vector
        """
        try:
            # Load audio
            y, sr = librosa.load(audio_path, sr=22050)
            
            # Extract features
            features = []
            
            # Spectral features
            spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)
            features.extend(np.mean(spectral_centroids, axis=1))
            features.extend(np.std(spectral_centroids, axis=1))
            
            spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
            features.extend(np.mean(spectral_rolloff, axis=1))
            features.extend(np.std(spectral_rolloff, axis=1))
            
            # Zero crossing rate
            zcr = librosa.feature.zero_crossing_rate(y)
            features.extend(np.mean(zcr, axis=1))
            features.extend(np.std(zcr, axis=1))
            
            # MFCC features
            mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
            features.extend(np.mean(mfccs, axis=1))
            features.extend(np.std(mfccs, axis=1))
            
            # Chroma features
            chroma = librosa.feature.chroma_stft(y=y, sr=sr)
            features.extend(np.mean(chroma, axis=1))
            features.extend(np.std(chroma, axis=1))
            
            # Rhythm features
            tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
            features.append(tempo)
            
            # Energy features
            rms = librosa.feature.rms(y=y)
            features.extend(np.mean(rms, axis=1))
            features.extend(np.std(rms, axis=1))
            
            return np.array(features)
            
        except Exception as e:
            print(f"Error extracting features from {audio_path}: {e}")
            return np.zeros(100)  # Return zero vector if extraction fails
    
    def prepare_dataset(self, data_dir: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Prepare dataset for training.
        
        Args:
            data_dir: Directory containing genre-labeled audio files
            
        Returns:
            Tuple of (features, labels)
        """
        features = []
        labels = []
        
        for genre in self.genres:
            genre_dir = Path(data_dir) / genre
            if not genre_dir.exists():
                print(f"Warning: {genre_dir} does not exist")
                continue
            
            # Process audio files in genre directory
            for audio_file in genre_dir.glob("*.wav"):
                print(f"Processing {audio_file}")
                feature_vector = self.extract_features(str(audio_file))
                features.append(feature_vector)
                labels.append(genre)
        
        return np.array(features), np.array(labels)
    
    def train(self, X: np.ndarray, y: np.ndarray) -> Dict:
        """
        Train the genre classification model.
        
        Args:
            X: Feature matrix
            y: Label vector
            
        Returns:
            Training results
        """
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        
        results = {
            'accuracy': accuracy,
            'classification_report': classification_report(y_test, y_pred),
            'feature_importance': dict(zip(
                range(len(self.model.feature_importances_)),
                self.model.feature_importances_
            ))
        }
        
        return results
    
    def predict(self, audio_path: str) -> Dict:
        """
        Predict genre for an audio file.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Prediction results
        """
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        # Extract features
        features = self.extract_features(audio_path)
        features_scaled = self.scaler.transform([features])
        
        # Make prediction
        prediction = self.model.predict(features_scaled)[0]
        probabilities = self.model.predict_proba(features_scaled)[0]
        
        return {
            'predicted_genre': prediction,
            'probabilities': dict(zip(self.genres, probabilities)),
            'confidence': float(np.max(probabilities))
        }
    
    def save_model(self, model_path: str):
        """
        Save trained model to disk.
        
        Args:
            model_path: Path to save model
        """
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'genres': self.genres
        }
        joblib.dump(model_data, model_path)
        print(f"Model saved to {model_path}")
    
    def load_model(self, model_path: str):
        """
        Load trained model from disk.
        
        Args:
            model_path: Path to saved model
        """
        model_data = joblib.load(model_path)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.genres = model_data['genres']
        print(f"Model loaded from {model_path}")


def main():
    """Main training function."""
    parser = argparse.ArgumentParser(description='Train genre classification model')
    parser.add_argument('--data_dir', type=str, required=True,
                       help='Directory containing genre-labeled audio files')
    parser.add_argument('--model_path', type=str, default='model.pkl',
                       help='Path to save trained model')
    parser.add_argument('--test_audio', type=str, default=None,
                       help='Path to test audio file for prediction')
    
    args = parser.parse_args()
    
    # Initialize classifier
    classifier = GenreClassifier()
    
    # Prepare dataset
    print("Preparing dataset...")
    X, y = classifier.prepare_dataset(args.data_dir)
    print(f"Dataset shape: {X.shape}")
    print(f"Labels: {np.unique(y, return_counts=True)}")
    
    # Train model
    print("Training model...")
    results = classifier.train(X, y)
    print(f"Accuracy: {results['accuracy']:.3f}")
    print("\nClassification Report:")
    print(results['classification_report'])
    
    # Save model
    classifier.save_model(args.model_path)
    
    # Test prediction if audio file provided
    if args.test_audio and os.path.exists(args.test_audio):
        print(f"\nTesting prediction on {args.test_audio}")
        prediction = classifier.predict(args.test_audio)
        print(f"Predicted genre: {prediction['predicted_genre']}")
        print(f"Confidence: {prediction['confidence']:.3f}")
        print("Probabilities:")
        for genre, prob in prediction['probabilities'].items():
            print(f"  {genre}: {prob:.3f}")


if __name__ == "__main__":
    main()



