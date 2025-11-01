# Smart Crop Disease Detection 🌾

An AI-powered web application for detecting crop diseases from leaf images using deep learning and computer vision.

## Features

- 🔍 **AI-Powered Detection**: Uses a Convolutional Neural Network (CNN) based on MobileNetV2 for accurate disease classification
- 🌐 **Web Interface**: Beautiful, modern, and responsive web UI for easy image upload and analysis
- 📊 **Multi-Class Classification**: Supports 38 different crop disease classes
- 📈 **Confidence Scores**: Shows top 3 predictions with confidence percentages
- 🎨 **User-Friendly**: Drag-and-drop image upload with real-time preview

## Project Structure

```
hackathon/
│
├── app.py                 # Flask backend application
├── train_model.py         # Model training script
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── models/               # Trained model storage (created after training)
│   └── crop_disease_model.h5
│
├── templates/            # Frontend templates
│   └── index.html       # Main web interface
│
└── dataset/             # Dataset directory (you need to add your dataset here)
    ├── train/          # Training images organized by class
    │   ├── class1/
    │   ├── class2/
    │   └── ...
    └── validation/     # Validation images organized by class
        ├── class1/
        ├── class2/
        └── ...
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Your Dataset

**Option A: Automatic Download (Requires Kaggle API)**
1. Set up Kaggle API credentials (see `SETUP_KAGGLE.md`)
2. Run: `python download_dataset.py`

**Option B: Manual Download and Organize**
1. Download the dataset from: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
2. Extract the zip file to a folder
3. Run: `python organize_dataset.py` and provide the path to the extracted folder
   - Or place it in the project directory and run: `python organize_dataset.py`

The final structure should be:

```
dataset/
  train/
    Apple___Apple_scab/
      image1.jpg
      image2.jpg
      ...
    Apple___Black_rot/
      image1.jpg
      ...
    ... (other classes)
  validation/
    Apple___Apple_scab/
      image1.jpg
      ...
    ... (same class structure as train)
```

### 3. Train the Model

After organizing your dataset, train the model:

```bash
python train_model.py
```

This will:
- Load and preprocess your training images
- Train a CNN model using transfer learning (MobileNetV2)
- Save the trained model to `models/crop_disease_model.h5`
- The training process includes data augmentation for better accuracy

**Note**: Training may take several hours depending on your dataset size and hardware.

### 4. Run the Web Application

Once the model is trained, start the Flask server:

```bash
python app.py
```

The application will be available at: `http://localhost:5001`

## Usage

1. **Open the Web Interface**: Navigate to `http://localhost:5001` in your browser
2. **Upload Image**: Click the upload area or drag and drop a crop leaf image
3. **Analyze**: Click the "Analyze Image" button
4. **View Results**: The top 3 disease predictions with confidence scores will be displayed

## Model Architecture

The model uses:
- **Base Model**: MobileNetV2 (pre-trained on ImageNet)
- **Transfer Learning**: Fine-tuned for crop disease classification
- **Input Size**: 224x224 pixels
- **Output**: 38 disease classes (configurable based on your dataset)
- **Data Augmentation**: Random flips, rotations, and zooms for robustness

## Supported Disease Classes

The model supports detection of diseases in:
- Apple
- Blueberry
- Cherry
- Corn
- Grape
- Peach
- Pepper
- Potato
- Raspberry
- Soybean
- Squash
- Strawberry
- Tomato

(Update the class names in `app.py` to match your dataset)

## Technical Details

- **Framework**: TensorFlow/Keras
- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Processing**: PIL/Pillow
- **Deployment**: Can be deployed on Heroku, AWS, or any Python hosting platform

## Troubleshooting

### Model Not Found Error
- Ensure you've trained the model first using `train_model.py`
- Check that `models/crop_disease_model.h5` exists

### Low Accuracy
- Ensure your dataset is balanced across all classes
- Increase training epochs in `train_model.py`
- Add more training data
- Try unfreezing more layers of the base model

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (recommended: Python 3.8+)

## Future Improvements

- [ ] Real-time camera integration
- [ ] Batch image processing
- [ ] Disease treatment recommendations
- [ ] Historical data tracking
- [ ] Mobile app version
- [ ] Multi-language support

## License

This project is open source and available for educational purposes.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Acknowledgments

- PlantVillage dataset
- TensorFlow/Keras community
- Flask framework

---

**Note**: This is a demonstration project. For production use, ensure you have a properly labeled and balanced dataset, and consider additional validation and testing.

