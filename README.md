# Mudrafy

**Recognize Hand Sign Letters with AI**

Mudrafy is an an AI-powered web application that recognizes static hand sign alphabet letters from A to Z using image classification. Users can upload a hand gesture photo or capture one directly through their browser. The application analyzes the image using a trained MobileNetV2 model and displays the three most likely matching letters along with their softmax probability scores.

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

- **AI-Powered Recognition:** Recognizes alphabet letters from static hand sign images using a trained MobileNetV2 model.
- **Image Upload:** Allows users to select hand gesture photos from their devices.
- **Camera Capture:** Enables users to take photos directly through their browsers.
- **Top-3 Predictions:** Displays the three most likely matching letters along with their softmax probability scores.
- **Alphabet Guide:** Provides visual references for all 26 static hand sign alphabet letters.
- **Interactive Interface:** Offers a simple and user-friendly experience for exploring hand sign recognition.

## How It Works

1. **Upload or Capture:** Select a hand gesture image from your device or take a photo using your browser camera.
2. **Image Processing:** The application prepares the image for model inference.
3. **AI Prediction:** The trained MobileNetV2 model analyzes the hand gesture image and predicts the most likely matching alphabet letters.
4. **View Results:** The application displays the top three predicted letters and their corresponding softmax probability scores.

## Tech Stack

- **Programming Language:** Python
- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Flask
- **Machine Learning:** TensorFlow and Keras
- **Model Architecture:** MobileNetV2

## Preview

### Home Page

![Mudrafy Home Page](assets/screenshots/home.png)

### Prediction Page

![Mudrafy Prediction Page](assets/screenshots/prediction.png)

### Alphabet Guide

![Mudrafy Alphabet Guide](assets/screenshots/alphabet-guide.png)

## Demo Video

Watch the demonstration video to see how the application recognizes BISINDO alphabet letters, displays prediction results, and validates uploaded file formats.

The demonstration video is presented in Indonesian.

[Watch the Demo Video](https://drive.google.com/file/d/11yBPT7ts0132csAzd95_DHR8KHN11tXp/view?usp=sharing)

## Getting Started

Follow these instructions to set up and run Mudrafy on your local machine.

### Prerequisites

Make sure the following tools are installed:

- Python 3.x
- pip
- Git

### Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/USERNAME/mudrafy.git
   ```

2. Navigate to the project directory:

   ```bash
   cd mudrafy
   ```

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

### Usage

1. Start the Flask application:

   ```bash
   python app.py
   ```

2. Open your browser and visit the local address displayed in the terminal. For a typical Flask development setup, this is:

   ```text
   http://127.0.0.1:5000
   ```

3. Choose an image from your device or capture a photo using your camera.
4. Click the prediction button to start the recognition process.
5. View the three predicted letters and their corresponding probability scores.

## Model Information

Mudrafy uses **MobileNetV2**, a convolutional neural network architecture designed for efficient image recognition.

The trained model is saved in the Keras `.keras` format and is used to classify static hand sign alphabet images into 26 letter categories, from A to Z.

For each input image, the model produces prediction scores. Mudrafy then displays the three letters with the highest softmax probability values.

## Limitations

- Mudrafy recognizes static hand sign alphabet letters from individual images.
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
