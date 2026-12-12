
# AI Tech Stack Recommender

## Project Overview
The AI Tech Stack Recommender is a Python-based recommendation system that suggests career paths according to users' skills and interests.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## Features
- Accepts multiple skills from users.
- Compares user skills with career requirements.
- Calculates similarity scores.
- Displays the top 3 career recommendations.

## How to Run

1. Install the required libraries:
   pip install -r requirements.txt

2. Run the program:
   python main.py

3. Enter your skills separated by commas.

## Dataset
The dataset contains career roles, required skills, and recommended tools.

## Recommendation Method
The system uses TF-IDF to convert text into numerical vectors and cosine similarity to compare user input with career information.