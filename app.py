import streamlit as st
import os
from dotenv import load_dotenv
from pageindex import PageIndexClient

load_dotenv(dotenv_path="D:/pageindex_rag/.env")

api_key = os.getenv("PAGEINDEX_API_KEY")

st.write("Loaded key:", api_key)

client = PageIndexClient(api_key=api_key)

st.title("Live PDF RAG using PageIndex")

uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file is not None:
    st.success("PDF uploaded successfully")

    # Save uploaded file temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Correct SDK method
    result = client.submit_document("temp.pdf")

    st.write("Upload response:", result)

    if "doc_id" in result:
        doc_id = result["doc_id"]

        question = st.text_input("Ask question about PDF")

        if question:
            response = client.chat_completions(
                doc_id=doc_id,
                messages=[
                    {"role": "user", "content": question}
                ]
            )

            st.write("Answer:")
            st.write(response)