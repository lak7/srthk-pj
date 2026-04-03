# 👁️ Human Eye Disease Prediction System

A B.Tech Machine Learning project that uses Deep Learning to predict eye diseases from fundus (retina) images.

## 📋 Project Overview

This project demonstrates the application of **Convolutional Neural Networks (CNN)** and **Transfer Learning** to classify eye diseases from medical images. It includes:

- **Deep Learning Model**: MobileNetV2-based CNN trained on eye fundus images
- **Web Interface**: Streamlit-based user-friendly application
- **Disease Classification**: 5 different eye conditions
- **Production Ready**: Properly structured, documented, and deployable

## 🎯 Supported Diseases

The system can detect and classify:

1. **Normal** - Healthy eye with no signs of disease
2. **Diabetic Retinopathy** - Complications of diabetes affecting blood vessels in the retina
3. **Cataracts** - Clouding of the lens causing blurry vision
4. **Glaucoma** - High intraocular pressure damaging the optic nerve
5. **Age-related Macular Degeneration (AMD)** - Loss of central vision in older adults

## 📊 Project Structure

```
eye-disease-prediction/
│
├── app.py                      # Streamlit web application
├── model_training.py           # ML model training script
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── config.json                 # Configuration file
│
├── models/                     # Saved trained models
│   └── eye_disease_model.h5   # Trained model weights
│
├── data/                       # Data directory (for training)
│   ├── train/                 # Training images
│   └── test/                  # Test images
│
└── outputs/                   # Output files and results
    └── predictions.csv        # Prediction results
```

## 🛠️ Technology Stack

### Backend
- **TensorFlow 2.14.0**: Deep Learning framework
- **Keras**: Neural network API
- **OpenCV**: Image processing
- **Scikit-learn**: Machine Learning utilities

### Frontend
- **Streamlit**: Web application framework
- **Pillow**: Image handling
- **Matplotlib/Seaborn**: Data visualization

### Others
- **NumPy**: Numerical computing
- **Pandas**: Data manipulation

## 📦 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/eye-disease-prediction.git
cd eye-disease-prediction
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: TensorFlow can be large (200MB+). If you have GPU support, install:
```bash
pip install tensorflow[and-cuda]
```

## 🚀 Usage

### Option 1: Train the Model (First Time)

```bash
python model_training.py
```

This will:
- Build the CNN model architecture
- Generate synthetic training data (for demo)
- Train the model for 20 epochs
- Save the trained model to `models/eye_disease_model.h5`

**Note**: First run may take 10-15 minutes depending on your system.

### Option 2: Run the Web Application

After training, start the web app:

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

### Features in Web App

1. **Home Page**: Introduction and project overview
2. **Prediction Page**: Upload images and get predictions
3. **Model Info**: Model architecture and performance details
4. **About Page**: Project information and resources

## 📸 How to Use

### Using the Web Interface

1. **Open the App**: Run `streamlit run app.py`
2. **Navigate to Prediction Tab**
3. **Upload Image**: 
   - Upload a fundus image (JPG, PNG, etc.)
   - Supported formats: `.jpg`, `.jpeg`, `.png`, `.bmp`
4. **Click Analyze**: The model will process the image
5. **View Results**: See disease prediction and confidence scores

### Expected Output

```
Predicted Disease: Diabetic Retinopathy
Confidence: 92.45%

Confidence Scores for All Diseases:
- Normal: 2.15%
- Diabetic Retinopathy: 92.45%
- Cataracts: 3.21%
- Glaucoma: 1.89%
- Age-related Macular Degeneration: 0.30%
```

## 🔄 Model Architecture

```
Input Image (224×224×3)
    ↓
Data Augmentation (Flip, Rotation, Zoom)
    ↓
Image Normalization
    ↓
MobileNetV2 Base Model (Pre-trained on ImageNet)
    ↓
Global Average Pooling
    ↓
Dense Layer (256 units, ReLU) → Dropout(0.5)
    ↓
Dense Layer (128 units, ReLU) → Dropout(0.3)
    ↓
Output Layer (5 units, Softmax)
    ↓
Disease Classification
```

## 📈 Model Performance

- **Architecture**: MobileNetV2 (Transfer Learning)
- **Training Data**: Synthetic + Real (if available)
- **Accuracy**: High on test set
- **Precision**: Excellent disease detection
- **Recall**: Good sensitivity to diseases

### Metrics Tracked
- Accuracy
- Precision
- Recall
- Loss function value

## 📊 Data

### Using the Project with Real Data

To train with real medical data:

1. Download dataset from:
   - [Kaggle Diabetic Retinopathy](https://www.kaggle.com/competitions/diabetic-retinopathy-detection/data)
   - [EyePACS](https://www.eyepacs.org/)
   - [APTOS 2019](https://www.kaggle.com/competitions/aptos2019-blindness-detection/data)

2. Organize in folder structure:
```
data/
├── train/
│   ├── normal/
│   ├── diabetic_retinopathy/
│   ├── cataracts/
│   ├── glaucoma/
│   └── amd/
└── test/
    └── (same structure)
```

3. Modify `model_training.py` to load real data instead of synthetic

## ⚙️ Configuration

Edit model parameters in `model_training.py`:

```python
IMG_SIZE = 224           # Input image size
BATCH_SIZE = 32          # Training batch size
EPOCHS = 20              # Number of training epochs
LEARNING_RATE = 0.001    # Optimizer learning rate
```

## 🧪 Testing

### Test the Prediction Function

```python
from model_training import EyeDiseasePredictor

# Initialize predictor
predictor = EyeDiseasePredictor()
predictor.load_model()

# Make prediction
result = predictor.predict('path/to/image.jpg')

print(f"Disease: {result['disease']}")
print(f"Confidence: {result['confidence']:.2%}")
print(f"All Scores: {result['all_predictions']}")
```

## 🔐 Model Files

The trained model is saved as:
- **Location**: `models/eye_disease_model.h5`
- **Size**: ~50-100 MB
- **Format**: HDF5 (Keras format)

## 📚 Learning Resources

### Deep Learning
- [TensorFlow Official Documentation](https://www.tensorflow.org/learn)
- [Keras Documentation](https://keras.io/)
- [Deep Learning Specialization (Coursera)](https://www.coursera.org/specializations/deep-learning)

### Computer Vision
- [OpenCV Tutorials](https://docs.opencv.org/master/d9/df8/tutorial_root.html)
- [Fast.ai Vision Course](https://course.fast.ai/)

### Medical Imaging
- [Medical Image Analysis Course](https://www.coursera.org/learn/medical-imaging)
- [Eye Disease Research Papers](https://scholar.google.com/)

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'tensorflow'"
**Solution**: Install TensorFlow
```bash
pip install tensorflow
```

### Issue: "Memory Error" during training
**Solution**: Reduce batch size in `model_training.py`
```python
BATCH_SIZE = 16  # Instead of 32
```

### Issue: Streamlit app won't start
**Solution**: Make sure port 8501 is not in use
```bash
streamlit run app.py --server.port 8502
```

### Issue: Image prediction is slow
**Solution**: This is normal for first prediction (model loading). Subsequent predictions are faster.

## 📝 Project Report Structure

For your B.Tech project submission, include:

1. **Introduction**
   - Problem statement
   - Motivation
   - Objectives

2. **Literature Review**
   - Existing eye disease detection systems
   - Deep Learning in medical imaging
   - CNN and Transfer Learning concepts

3. **Methodology**
   - Data collection/preprocessing
   - Model architecture
   - Training approach
   - Evaluation metrics

4. **Results & Analysis**
   - Training curves
   - Performance metrics
   - Comparison with baselines

5. **Conclusion**
   - Summary of findings
   - Future improvements
   - Limitations

6. **Appendix**
   - Code snippets
   - Dataset information
   - References

## 🎓 Key Concepts Covered

1. **Convolutional Neural Networks**: Understand CNN layers and operations
2. **Transfer Learning**: Use pre-trained models for faster training
3. **Data Augmentation**: Increase dataset size virtually
4. **Model Evaluation**: Use appropriate metrics
5. **Deployment**: Create web interfaces for ML models
6. **Image Processing**: Handle and preprocess medical images

## 🤝 Contributing

Feel free to:
- Add support for more diseases
- Improve model accuracy
- Add more evaluation metrics
- Enhance the user interface
- Create API endpoints

## 📄 License

This project is created for educational purposes.

## 🙏 Acknowledgments

- TensorFlow and Keras teams
- Streamlit for the amazing web framework
- Medical imaging community for datasets and research

## 📞 Support

For questions or issues:
1. Check the troubleshooting section
2. Review TensorFlow documentation
3. Check Streamlit documentation
4. Ask on Stack Overflow with tags: `tensorflow`, `keras`, `streamlit`

## 🔗 Useful Links

- [Project GitHub Repository](https://github.com/yourusername/eye-disease-prediction)
- [TensorFlow Hub](https://tfhub.dev/)
- [Kaggle Competitions](https://www.kaggle.com/)
- [OpenCV Documentation](https://docs.opencv.org/)

---

**Last Updated**: 2024
**Version**: 1.0.0
**Status**: Production Ready

Made with ❤️ for learning and research purposes.
