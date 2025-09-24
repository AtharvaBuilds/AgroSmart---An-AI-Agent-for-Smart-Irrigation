AgroSmart - An AI Agent for Smart Irrigation
An intelligent, full-stack web application that uses a machine learning model to provide real-time irrigation recommendations, helping to conserve water and improve crop health.

AgroSmart Control Panel - Live Demo
(Action Required: Take a screenshot of your final, working application and upload it to a site like Imgur to get a URL to paste here.)

Overview
AgroSmart is a decision-support system designed for modern agriculture. A user enters key environmental data—such as soil moisture, temperature, humidity, and rainfall—into a user-friendly web interface. This data is processed by a backend server, which uses a trained Random Forest Classifier to predict the optimal irrigation status ("ON" or "OFF"). The recommendation is instantly displayed on the user's screen, providing an actionable, data-driven insight.

Features
Interactive UI: A sleek, modern "Control Panel" built with Tailwind CSS for entering environmental data.

Real-time Predictions: Get instant irrigation recommendations ("ON" / "OFF") from the AI model.

Prediction Confidence: The UI displays the model's confidence level (probability) for each prediction.

Full-Stack Architecture: A clear separation between the frontend (HTML/CSS/JS) and the backend (Python/FastAPI).

Extensible Model: The training script can be easily adapted to use different features or datasets.

Tech Stack
Component

Technology

Frontend

HTML, Tailwind CSS, Vanilla JavaScript (Fetch API)

Backend

Python, FastAPI (for the API framework), Uvicorn (as the server)

Machine Learning

Scikit-learn (for the Random Forest model), Pandas (for data manipulation), Joblib (for model persistence)

Project Structure
AgroSmart/
├── .venv/                # Python virtual environment
├── data/
│   └── dataset.csv       # Training data
├── backend/
│   ├── train.py          # Script to train and save the ML model
│   ├── app.py            # FastAPI server application
│   └── model.joblib      # The trained model file (created by train.py)
│   └── requirements.txt  # Backend Python dependencies
└── frontend/
    └── index.html        # The single-file frontend application
└── README.md             # This file

![WhatsApp Image 2025-09-24 at 22 58 23_943e3c45](https://github.com/user-attachments/assets/1f4b52f6-b332-4420-bb0e-c7b57580a394)
![WhatsApp Image 2025-09-24 at 22 58 24_276253b9](https://github.com/user-attachments/assets/c3d6cdff-db65-4b10-affc-64142f95fa8b)

