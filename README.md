# AI Text Summarizer & Sentiment Analyzer

A beginner-friendly NLP application built with Python, Hugging Face Transformers, and Streamlit.

## Features

- Summarizes user-provided text.
- Detects positive or negative sentiment.
- Shows model confidence.
- Provides a simple Streamlit web interface.
- Uses pretrained transformer models instead of training models from scratch.

## Models

- **Summarization:** `facebook/bart-large-cnn`
- **Sentiment Analysis:** `distilbert-base-uncased-finetuned-sst-2-english`

## Tech Stack

- Python
- Hugging Face Transformers
- PyTorch
- Streamlit
- NLP

## How to Run

### 1. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the application

```bash
streamlit run app.py
```

The browser should open automatically. If not, open the local URL shown in the terminal.

## Project Flow

User Text
   ↓
Streamlit Interface
   ↓
Hugging Face Transformers
   ↓
 ┌─────────────────────┐
 │ Summarization Model │
 │ Sentiment Model     │
 └─────────────────────┘
   ↓
Summary + Sentiment

## Resume Description

Developed an NLP application using Python and Hugging Face Transformers to summarize text and perform sentiment analysis. Built a Streamlit interface for user interaction and integrated pretrained transformer models for NLP tasks.

## Interview Explanation

"I built a simple NLP application using Python, Streamlit, and Hugging Face Transformers. The application accepts text from the user and performs two tasks: summarization and sentiment analysis. For summarization, I used a pretrained BART model, and for sentiment analysis I used a pretrained DistilBERT model. I chose pretrained models because the goal was to build a practical NLP application without training a model from scratch."
