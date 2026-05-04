import os
from pathlib import Path

import streamlit as st
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline


st.set_page_config(page_title="Customer Support Assistant", page_icon=None, layout="centered")
st.title("Customer Support Assistant")

DEFAULT_MODEL = "google/flan-t5-small"
LOCAL_MODEL_DIR = Path("customer_support_model")
MODEL_ID = os.getenv("MODEL_ID", str(LOCAL_MODEL_DIR) if LOCAL_MODEL_DIR.exists() else DEFAULT_MODEL)


@st.cache_resource
def load_generator(model_id):
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_id)
    return pipeline("text2text-generation", model=model, tokenizer=tokenizer)


generator = load_generator(MODEL_ID)

question = st.text_area("Customer question", value="How can I reset my debit card PIN?", height=120)
max_tokens = st.slider("Maximum response tokens", min_value=32, max_value=160, value=96, step=16)

if st.button("Generate response", type="primary"):
    prompt = f"Answer this customer support question clearly and politely: {question}"
    response = generator(prompt, max_new_tokens=max_tokens, do_sample=False)[0]["generated_text"]
    st.subheader("Suggested response")
    st.write(response)
