Text Summarization Tool using NLP
Overview
This project is a Python-based Text Summarization Tool that uses Natural Language Processing (NLP) techniques to generate concise summaries from lengthy articles.

Features
Summarizes long articles automatically
Removes stopwords
Performs word frequency analysis
Scores sentences based on importance
Generates an extractive summary
Technologies Used
Python
NLTK (Natural Language Toolkit)
NLP Techniques Used
Sentence Tokenization
Word Tokenization
Stopword Removal
Word Frequency Analysis
Sentence Scoring
Extractive Text Summarization
Project Structure
TextSummarizationTool/ │ ├── summarizer.py ├── sample_article.txt ├── requirements.txt └── README.md

Installation
Install the required library:

pip install nltk
Download NLTK resources:

import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
How to Run
python summarizer.py
Input
A lengthy article stored in sample_article.txt.

Output
A concise summary generated using NLP techniques.

Internship Task
This project was developed as part of the CODTECH Internship Program.

Task 1: Create a Text Summarization Tool using Natural Language Processing (NLP) techniques.