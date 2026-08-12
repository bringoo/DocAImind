import streamlit as st
import requests

# -----------------------------
# Configuration
# -----------------------------
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="DocMind AI",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("📄 DocMind AI")
st.markdown("### Enterprise Intelligent Document Assistant")

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.header("📂 Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if st.button("Upload PDF"):

        if uploaded_file is None:
            st.warning("Please choose a PDF first.")

        else:

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    "application/pdf"
                )
            }

            with st.spinner("Uploading and processing PDF..."):

                response = requests.post(
                    f"{BACKEND_URL}/upload",
                    files=files
                )

            if response.status_code == 200:
                st.success("✅ PDF uploaded successfully!")

            else:
                st.error(response.text)

# -----------------------------
# Question Section
# -----------------------------

st.header("💬 Ask Questions")

question = st.text_input(
    "Ask anything about your uploaded PDF"
)

if st.button("Ask"):

    if question == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Thinking..."):

            response = requests.post(
                f"{BACKEND_URL}/query",
                json={
                    "question": question
                }
            )

        if response.status_code != 200:

            st.error(response.text)

        else:

            result = response.json()

            # -----------------------------
            # Answer
            # -----------------------------

            st.subheader("📖 Answer")

            st.write(result["answer"])

            # -----------------------------
            # Citations
            # -----------------------------

            st.subheader("📚 Sources")

            for citation in result["citations"]:

                st.write(
                    f"Page {citation['page']} | Chunk {citation['chunk']}"
                )

            # -----------------------------
            # Retrieved Context
            # -----------------------------

            if "retrieved_chunks" in result:

                st.subheader("🔍 Retrieved Context")

                for chunk in result["retrieved_chunks"]:

                    with st.expander(
                        f"Page {chunk['page']} | Chunk {chunk['chunk']}"
                    ):

                        st.write(chunk["text"])