# Import the necessary libraries
from flask import Flask, render_template, request
from textblob import TextBlob

# Create the Flask web application
app = Flask(__name__)

# Define the main page of the website
@app.route('/', methods=['GET', 'POST'])
def index():
    sentiment_result = "" 
    user_input = ""

    # This code runs when the user clicks the "Analyze" button
    if request.method == 'POST':
        user_input = request.form['user_text']
        
        # Only analyze if the user actually typed something
        if user_input:
            blob = TextBlob(user_input)
            
            # Check the sentiment score (polarity)
            if blob.sentiment.polarity > 0:
                sentiment_result = "Positive 😊"
            elif blob.sentiment.polarity < 0:
                sentiment_result = "Negative 😠"
            else:
                sentiment_result = "Neutral 😐"

    # Show the webpage to the user and send the results to the HTML file
    return render_template('index.html', result=sentiment_result, user_text=user_input)

# This line starts the website
if __name__ == '__main__':
    app.run(debug=True)