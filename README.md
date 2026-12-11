
# Mudrafy

**Recognize Hand Sign Letters with AI**

Mudrafy is an AI-powered web application that recognizes static Indonesian Sign Language (BISINDO) alphabet letters from A to Z using image classification. Users can upload a hand gesture photo or capture one directly through their browser. The application analyzes the image using a trained MobileNetV2 model and displays the three most likely matching letters along with their softmax probability scores.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Preview](#preview)
- [Demo Video](#demo-video)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Model Information](#model-information)
- [Limitations](#limitations)
- [Contributors](#contributors)

## Features

- **AI-Powered Recognition:** Recognizes BISINDO alphabet letters from static hand sign images using a trained MobileNetV2 model.
- **Image Upload:** Allows users to select hand gesture photos from their devices.
- **Camera Capture:** Enables users to take photos directly through their browsers.
- **Top-3 Predictions:** Displays the three most likely matching letters along with their softmax probability scores.
- **File Validation:** Supports JPG, JPEG, and PNG images with an 8 MB request size limit and rejects corrupted, empty, or unsupported files.
- **Alphabet Guide:** Provides visual references for all 26 static hand sign alphabet letters.
- **Interactive Interface:** Offers a simple and user-friendly experience for exploring hand sign recognition.

## How It Works

1. **Upload or Capture:** Select a hand gesture image from your device or take a photo using your browser camera.
2. **File Validation:** The application validates the uploaded file format, size, and readability before processing.
3. **Image Processing:** The application corrects image orientation, converts the image to RGB, resizes it to 224 × 224 pixels, and normalizes pixel values to the range [-1, 1].
4. **AI Prediction:** The trained MobileNetV2 model analyzes the hand gesture image and predicts the most likely matching alphabet letters.
5. **View Results:** The application displays the top three predicted letters and their corresponding softmax probability scores.

## Tech Stack

- **Programming Language:** Python
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Flask
- **Machine Learning:** TensorFlow and Keras
- **Image Processing:** Pillow and NumPy
- **Model Architecture:** MobileNetV2

## Preview

### Home Page

![Mudrafy Home Page](assets/screenshots/home.png)

### Prediction Page

![Mudrafy Prediction Page](assets/screenshots/prediction.png)

### Alphabet Guide

![Mudrafy Alphabet Guide](assets/screenshots/alphabet-guide.png)

## Demo Video

Watch the demonstration video to see how the application recognizes BISINDO alphabet letters, displays prediction results, and validates uploaded files.

The demonstration video is presented in Indonesian.

[Watch the Demo Video](https://drive.google.com/file/d/1Nk7moRLBTDUvotl4Qf80QHEyecG_1IU3/view?usp=sharing)

## Getting Started

Follow these instructions to set up and run Mudrafy on your local machine.

### Prerequisites

Make sure the following tools are installed:

- Python 3.x compatible with the dependencies in `requirements.txt`
- pip
- Git (optional if downloading the project as a ZIP file)

### Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/KhairunnisaS/mudrafy.git
   ```

2. Navigate to the project directory:

   ```bash
   cd mudrafy
   ```

   Alternatively, if you downloaded the project as a ZIP file, extract it and open the extracted project directory in your terminal. You can then proceed directly to step 3.

3. Create a Python virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   **Windows:**

   ```bash
   venv\Scripts\activate
   ```

   **macOS / Linux:**

   ```bash
   source venv/bin/activate
   ```

5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Ensure that the trained model and class metadata are available in the following locations:

   ```text
   model/
   ├── best_model_bisindo.keras
   └── class_names.json
   ```

   Both files are required to run the application. No additional model training is required if the trained model file is available.

## Usage

1. Start the Flask application:

   ```bash
   python app.py
   ```

2. Open your browser and visit:

   ```text
   http://127.0.0.1:5000
   ```

3. Choose an image from your device or capture a photo using your camera.
4. Click the prediction button to start the recognition process.
5. View the predicted letter and the three highest softmax probability scores.

Supported image formats are JPG, JPEG, and PNG. The application enforces an 8 MB request size limit and displays an error message when an uploaded file is invalid or corrupted.

## Model Information

Mudrafy uses **MobileNetV2**, a convolutional neural network architecture designed for efficient image recognition.

The deployed model is Experiment 3 (E3) from Scenario A, which achieved a validation Macro-F1 score of 0.8805.

| Parameter | Description |
|---|---|
| Architecture | MobileNetV2 |
| Deployed Model | E3 – Scenario A |
| Validation Macro-F1 | 0.8805 |
| Input Size | 224 × 224 × 3 |
| Number of Classes | 26 (A–Z) |
| Input Normalization | [-1, 1] |
| Model Framework | TensorFlow / Keras |
| Model Format | Keras (.keras) |
| Model Path | `model/best_model_bisindo.keras` |
| Class Metadata | `model/class_names.json` |

Image preprocessing follows the MobileNetV2 preprocessing function used during model development.

For each input image, the model produces prediction scores for all 26 alphabet classes. Mudrafy then displays the three letters with the highest softmax probability values.

## Limitations

- Mudrafy recognizes static BISINDO alphabet letters from individual images.
- Only one hand gesture image is processed at a time.
- The application does not support dynamic gestures or continuous sign language recognition.
- It is not a complete sign language translation system.
- Softmax probability scores are not calibrated confidence scores.
- Recognition performance may vary depending on image quality, lighting, hand position, and background conditions.

## Contributors

Developed by:

1. **Cantyka Laily Sabila** (231401004)
2. **Rubayyi Hasnaz** (231401019)
3. **Nur Aliza Izzati** (231401076)
4. **Nyssa Obelia** (231401097)
5. **Khairunnisa Siregar** (231401118)
