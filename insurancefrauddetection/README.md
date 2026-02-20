# Insurance Fraud Detection ML System

## Overview
A Machine Learning-based web application that predicts whether an insurance claim is Fraud or Genuine. 
The system provides role-based login with a user dashboard for claim submission and an admin dashboard for analytics.

## Features
- User & Admin Login
- Fraud Prediction using Machine Learning
- Real-time claim analysis
- Admin Dashboard with Bar Chart and Pie Chart
- Data storage using CSV
- Clean and responsive UI

## Tech Stack
- Python
- Flask
- Scikit-learn
- Pandas
- Matplotlib
- Bootstrap
- Gunicorn (Deployment)

## Machine Learning Model
Random Forest Classifier trained on insurance claim dataset to classify claims as Fraud or Genuine.

## Project Structure
app.py
fraud_model.pkl
requirements.txt
README.md
templates/
static/

## Installation & Run Locally

1. Clone the repository:
   git clone https://github.com/yourusername/Insurance-Fraud-Detection-ML.git

2. Navigate into the folder:
   cd Insurance-Fraud-Detection-ML

3. Install dependencies:
   pip install -r requirements.txt

4. Run the application:
   python app.py

5. Open in browser:
   http://127.0.0.1:5000

## Deployment
This project can be deployed easily on Render by:
- Connecting GitHub repository
- Setting build command: pip install -r requirements.txt
- Setting start command: gunicorn app:app

## Future Improvements
- Add database integration (PostgreSQL/MySQL)
- Improve model accuracy
- Add secure authentication
- Deploy with Docker support

## Author
Vishal Singh Rajpurohit