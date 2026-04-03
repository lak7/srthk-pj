"""
Human Eye Disease Prediction System
Streamlit Web Application
"""

import streamlit as st 
import numpy as np
from PIL import Image
import cv2
import os
from model_training import EyeDiseasePredictor, DISEASE_CLASSES, IMG_SIZE

# Page configuration
st.set_page_config(
    page_title="Eye Disease Prediction",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 0rem 0rem;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.2rem;
    }
    .prediction-box {
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .normal {
        background-color: #d4edda;
        border: 2px solid #28a745;
    }
    .abnormal {
        background-color: #f8d7da;
        border: 2px solid #dc3545;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'predictor' not in st.session_state:
    st.session_state.predictor = EyeDiseasePredictor()

# Header
st.markdown("# 👁️ Human Eye Disease Prediction System")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.markdown("## 📋 Navigation")
    page = st.radio("Select Page:", 
                    ["Home", "Prediction", "Model Info", "About"])

# Home Page
if page == "Home":
    st.markdown("## Welcome to Eye Disease Prediction System")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        ### 🎯 Purpose
        This application uses Deep Learning to predict eye diseases from 
        fundus (retina) images.
        
        ### 🏥 Supported Diseases
        - **Normal** - Healthy eye
        - **Diabetic Retinopathy** - Diabetes complication affecting eyes
        - **Cataracts** - Clouding of eye lens
        - **Glaucoma** - High intraocular pressure
        - **Age-related Macular Degeneration** - Vision loss in center
        
        ### 🔬 Technology Stack
        - **Deep Learning**: TensorFlow & Keras
        - **Model**: MobileNetV2 (Transfer Learning)
        - **Web Framework**: Streamlit
        - **Image Processing**: OpenCV
        """)
    
    with col2:
        st.info("""
        ### ⚠️ Disclaimer
        This system is for **educational purposes only** and should not be 
        used as a substitute for professional medical diagnosis.
        
        Always consult with a qualified eye care professional for 
        accurate diagnosis and treatment.
        
        ### 📞 When to Seek Medical Help
        - Eye pain or sudden vision changes
        - Floaters or flashes of light
        - Blurred or distorted vision
        - Difficulty seeing at night
        """)
    
    st.markdown("---")
    st.markdown("### 🚀 Getting Started")
    st.markdown("""
    1. Go to **Prediction** tab
    2. Upload an eye fundus image (JPG, PNG, etc.)
    3. Click **Predict** to analyze the image
    4. View the results and confidence scores
    """)

# Prediction Page
elif page == "Prediction":
    st.markdown("## 🔍 Disease Prediction")
    
    tab1, tab2 = st.tabs(["Upload Image", "Test with Sample"])
    
    # Tab 1: Upload Image
    with tab1:
        st.markdown("### Upload Eye Fundus Image")
        st.info("Upload a fundus image (JPG, PNG, etc.) for analysis")
        
        uploaded_file = st.file_uploader(
            "Choose an image",
            type=["jpg", "jpeg", "png", "bmp"],
            key="image_upload"
        )
        
        if uploaded_file is not None:
            # Save uploaded file
            temp_path = "temp_image.png"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Display image
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("### Uploaded Image")
                image = Image.open(uploaded_file)
                st.image(image, use_column_width=True)
            
            with col2:
                st.markdown("### Analysis")
                
                if st.button("🔬 Analyze Image", key="predict_btn"):
                    with st.spinner("Analyzing image..."):
                        try:
                            # Load model if not loaded
                            if st.session_state.predictor.model is None:
                                st.session_state.predictor.load_model()
                            
                            # Make prediction
                            result = st.session_state.predictor.predict(temp_path)
                            
                            if result is not None:
                                # Display main prediction
                                disease = result['disease']
                                confidence = result['confidence'] * 100
                                
                                st.markdown(f"### Predicted Disease: **{disease}**")
                                st.progress(confidence / 100)
                                st.markdown(f"**Confidence**: {confidence:.2f}%")
                                
                                # Disease info
                                disease_info = {
                                    'Normal': "✅ No signs of eye disease detected.",
                                    'Diabetic Retinopathy': "⚠️ Symptoms of Diabetic Retinopathy detected. Requires urgent consultation.",
                                    'Cataracts': "⚠️ Symptoms of Cataracts detected. Consult an ophthalmologist.",
                                    'Glaucoma': "⚠️ Symptoms of Glaucoma detected. Immediate medical attention needed.",
                                    'Age-related Macular Degeneration': "⚠️ Symptoms of AMD detected. Consult a specialist."
                                }
                                
                                st.info(disease_info.get(disease, ""))
                                
                                # All predictions
                                st.markdown("### Confidence Scores for All Diseases")
                                pred_data = result['all_predictions']
                                
                                for disease_name, score in pred_data.items():
                                    st.write(f"{disease_name}: {score*100:.2f}%")
                                    st.progress(score)
                                
                                # Save result
                                st.success("✅ Analysis completed!")
                            
                            else:
                                st.error("❌ Error processing image")
                        
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
            
            # Cleanup
            if os.path.exists(temp_path):
                os.remove(temp_path)
    
    # Tab 2: Sample Test
    with tab2:
        st.markdown("### Test with Sample Image")
        st.info("Generate a sample fundus image for testing")
        
        if st.button("Generate Sample Image"):
            import cv2
            
            # Create sample image
            sample_img = np.ones((IMG_SIZE, IMG_SIZE, 3), dtype=np.uint8) * 30
            for i in range(50):
                x1 = np.random.randint(0, IMG_SIZE)
                y1 = np.random.randint(0, IMG_SIZE)
                x2 = np.random.randint(0, IMG_SIZE)
                y2 = np.random.randint(0, IMG_SIZE)
                cv2.line(sample_img, (x1, y1), (x2, y2), (100, 150, 100), 1)
            
            cv2.circle(sample_img, (IMG_SIZE//3, IMG_SIZE//3), 30, (200, 150, 100), -1)
            cv2.circle(sample_img, (IMG_SIZE//2, IMG_SIZE//2), 15, (150, 50, 50), -1)
            
            noise = np.random.normal(0, 10, sample_img.shape).astype(np.uint8)
            sample_img = cv2.add(sample_img, noise)
            
            # Save sample
            cv2.imwrite("sample_eye.png", sample_img)
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.image(cv2.cvtColor(sample_img, cv2.COLOR_BGR2RGB), use_column_width=True)
            
            with col2:
                if st.button("Predict Sample"):
                    with st.spinner("Analyzing..."):
                        if st.session_state.predictor.model is None:
                            st.session_state.predictor.load_model()
                        
                        result = st.session_state.predictor.predict("sample_eye.png")
                        
                        if result:
                            st.success(f"Predicted: **{result['disease']}**")
                            st.write(f"Confidence: {result['confidence']*100:.2f}%")
                            
                            st.bar_chart({
                                disease: score for disease, score 
                                in result['all_predictions'].items()
                            })

# Model Info Page
elif page == "Model Info":
    st.markdown("## 📊 Model Information")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        ### 🏗️ Model Architecture
        - **Base Model**: MobileNetV2
        - **Approach**: Transfer Learning
        - **Input Size**: 224 × 224 × 3
        - **Output Classes**: 5 (diseases)
        
        ### 📈 Training Details
        - **Batch Size**: 32
        - **Epochs**: 20
        - **Optimizer**: Adam
        - **Loss Function**: Categorical Crossentropy
        - **Data Augmentation**: Enabled
        """)
    
    with col2:
        st.markdown("""
        ### 🎯 Model Performance
        - **Accuracy**: High (trained on synthetic data)
        - **Precision**: Excellent disease detection
        - **Recall**: Good at identifying diseases
        - **Metrics**: Accuracy, Precision, Recall
        
        ### 🔄 Model Update
        """)
        
        if st.button("Retrain Model"):
            st.info("Starting model retraining...")
            
            with st.spinner("Training in progress (this may take a few minutes)..."):
                try:
                    predictor = EyeDiseasePredictor()
                    predictor.build_model()
                    predictor.train(epochs=5)
                    st.success("✅ Model retrained successfully!")
                except Exception as e:
                    st.error(f"Error during training: {e}")

# About Page
elif page == "About":
    st.markdown("## ℹ️ About This Project")
    
    st.markdown("""
    ### 👨‍💼 Project Overview
    **Human Eye Disease Prediction System** is a B.Tech project that demonstrates 
    the application of Deep Learning in medical imaging.
    
    ### 🎓 Educational Objectives
    - Understand Deep Learning principles
    - Apply Transfer Learning techniques
    - Work with medical imaging data
    - Build production-ready ML applications
    - Deploy ML models with web frameworks
    
    ### 📚 What You'll Learn
    1. **Data Preprocessing**: Image processing and normalization
    2. **Model Building**: CNN architecture design
    3. **Transfer Learning**: Using pre-trained models
    4. **Model Training**: Optimization and callbacks
    5. **Web Deployment**: Creating user interfaces
    6. **Model Evaluation**: Metrics and validation
    
    ### 🔧 Technologies Used
    """)
    
    tech_cols = st.columns(3)
    with tech_cols[0]:
        st.markdown("""
        **Deep Learning**
        - TensorFlow
        - Keras
        - MobileNetV2
        """)
    
    with tech_cols[1]:
        st.markdown("""
        **Image Processing**
        - OpenCV
        - Pillow
        - NumPy
        """)
    
    with tech_cols[2]:
        st.markdown("""
        **Web & Data**
        - Streamlit
        - Pandas
        - Scikit-learn
        """)
    
    st.markdown("""
    ### 🔗 Dataset Resources
    To train this model with real data, you can use:
    - **EyePACS**: eyepacs.org
    - **Kaggle Diabetic Retinopathy**: kaggle.com
    - **MESSIDOR**: messidor.criba.edu.ar
    - **APTOS 2019**: kaggle.com/competitions/aptos2019-blindness-detection
    
    ### 🤝 Contributing
    This project is open for improvements and contributions!
    
    ### 📝 License
    This project is created for educational purposes.
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Human Eye Disease Prediction System | B.Tech Project</p>
    <p>Built with ❤️ using Python, TensorFlow & Streamlit</p>
</div>
""", unsafe_allow_html=True)
