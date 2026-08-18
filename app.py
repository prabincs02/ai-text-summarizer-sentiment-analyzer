import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="AI Text Summarizer & Sentiment Analyzer",
    page_icon="🤖",
    layout="centered"
)

@st.cache_resource
def load_models():
    summarizer = pipeline(
        "summarization",
        model="facebook/bart-large-cnn"
    )
    sentiment = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )
    return summarizer, sentiment

st.title("🤖 AI Text Summarizer & Sentiment Analyzer")
st.write("Enter text below to generate a summary and analyze its sentiment.")

text = st.text_area(
    "Enter your text",
    height=220,
    placeholder="Paste an article, paragraph, review, or any text here..."
)

if st.button("Analyze Text", type="primary"):
    if not text.strip():
        st.warning("Please enter some text first.")
    elif len(text.split()) < 20:
        st.warning("Please enter at least 20 words for better results.")
    else:
        with st.spinner("Loading AI models and analyzing your text..."):
            summarizer, sentiment_model = load_models()

            word_count = len(text.split())

            # Keep very long inputs within a practical range for this demo.
            words = text.split()
            model_text = " ".join(words[:700])

            summary = summarizer(
                model_text,
                max_length=100,
                min_length=30,
                do_sample=False
            )[0]["summary_text"]

            sentiment_result = sentiment_model(text[:512])[0]
            label = sentiment_result["label"]
            score = sentiment_result["score"]

        st.subheader("📝 Summary")
        st.write(summary)

        st.subheader("😊 Sentiment")
        st.write(f"**{label}** ({score:.2%} confidence)")

        st.caption(f"Input length: approximately {word_count} words")

st.divider()
st.caption("Built with Python, Streamlit, and Hugging Face Transformers.")
