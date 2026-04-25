# Streamlit Libraries
import streamlit as st
# NLP Libraries
import nltk
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

nltk.download('wordnet')
nltk.download('omw-1.4')

# Create the GUI that takes user input for sentiment analysis.
# Provide a title, and define a text area (the input text can span multiple lines).
# Create a button "Analyze") that will then return the sentiment polarity and sentiment for the given text.
# [HINT: st.title(), st.subheader(), st.text_area(), st.button()]


st.title("Sentiment Analysis App")
st.subheader("Enter the text you want to analyze:")
text = st.text_area("Enter text:", placeholder="Type your text here...")
analyze_button = st.button("Analyze")

# Process the cleaned text when the Analyze button is clicked.
# Use the following code to clean the text
# (remove whitespaces, web links, punctuations, and digits) and apply lemmatization to the text
# that will give a single word for the inflected forms.
# Keeping only Text and digits

if analyze_button:
    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    # Removes Whitespaces
    text = re.sub(r"\'s", " ", text)
    # Removing Links if any
    text = re.sub(r"http\S+", " link ", text)
    # Removes Punctuations and Numbers
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)
    # Splitting Text
    text = text.split()
    # Lemmatizer
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)

    blob = TextBlob(text)
    result = blob.sentiment.polarity
    if result > 0.0:
        custom_emoji = ':blush:'
        st.success('Happy : {}'.format(custom_emoji))
    elif result < 0.0:
        custom_emoji = ':disappointed:'
        st.warning('Sad : {}'.format(custom_emoji))
    else:
        custom_emoji = ':confused:'
        st.info('Confused: {}'.format(custom_emoji))
    st.success("Polarity Score is: {}".format(result))

