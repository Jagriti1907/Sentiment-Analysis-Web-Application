

# Sentiment Analysis Web Application

A simple web application built with Python and Flask that analyzes the sentiment of a given text. Users can enter a piece of text, and the application will classify its sentiment as Positive, Negative, or Neutral using the TextBlob library.


## Features

-   Simple and user-friendly web interface.
-   Real-time sentiment analysis on user-provided text.
-   Classifies sentiment into three distinct categories:
    -   Positive 😊
    -   Negative 😠
    -   Neutral 😐
-   Displays the original input text along with the analysis result.

## Technologies Used

-   Backend: Python
-   Web Framework: Flask
-   NLP Library: TextBlob
-   Frontend: HTML & CSS

## Setup and Installation

Follow these steps to set up and run the project on your local machine.

#### 1. Clone the Repository
First, clone the project repository to your local machine (or simply use the folder you've already created).
git clone https://github.com/your-username/sentiment_app.git
cd sentiment_app
#### 2. Create a requirements.txt file
It's a best practice to list your project's dependencies in a requirements.txt file. You can create this file by running the following command in your terminal:
pip freeze > requirements.txt
This file will now contain the libraries needed (like Flask and TextBlob).

#### 3. Install Dependencies
Install all the necessary libraries using the requirements.txt file.
pip install -r requirements.txt
#### 4. Download Necessary NLTK Data
TextBlob requires a specific data package from the NLTK library to function correctly.

-   Open the Python interpreter in your terminal:
   
    python
    
-   Run the following commands inside the interpreter:
   
    import nltk
    nltk.download('punkt')
    exit()
    
## How to Run the Application

1.  Make sure you are in the main project directory (sentiment_app/).
2.  Run the app.py file from your terminal:
   
    python app.py
    
3.  The application will start a development server. You will see output like this:
   
     * Running on http://127.0.0.1:5000
    
4.  Open your web browser and navigate to the provided URL: http://127.0.0.1:5000

You can now use the application to analyze text!

## Project Structure

sentiment_app/
│
├── templates/
│   └── index.html      # The frontend HTML file
│
├── app.py              # The main Flask application logic
├── requirements.txt    # List of Python dependencies
└── README.md           # Project information
