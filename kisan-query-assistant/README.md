Kisan Call Centre Query Assistant
Overview

AI-powered agricultural query assistant using FAISS + IBM Granite LLM.

Features

Offline semantic search using FAISS

Online response generation using IBM Watsonx Granite

Streamlit-based UI

Hybrid RAG architecture

Tech Stack

Python

Sentence Transformers

FAISS

IBM Watsonx Granite LLM

Streamlit

How to Run

Create virtual environment

Install dependencies:
pip install -r requirements.txt

Add .env file with:
WATSONX_API_KEY=
WATSONX_PROJECT_ID=

Run:
streamlit run app.py