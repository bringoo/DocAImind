import streamlit as st
import requests
import os

# --------------------------------------------------
# Configuration
# --------------------------------------------------


BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="DocAImind",
    page_icon="📚",
    layout="wide"
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("📚 DocAImind")
st.subheader("AI-Powered Document Q&A with RAG")

st.write(
    "Upload PDF documents and ask questions based strictly on "
    "their content."
)


# --------------------------------------------------
# PDF Upload
# --------------------------------------------------

st.markdown("### 📄 Upload PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)


if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Process Document", type="primary"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }

        try:

            with st.spinner("Processing document..."):

                response = requests.post(
                    f"{BACKEND_URL}/upload",
                    files=files,
                    timeout=120
                )

            if response.status_code == 200:

                data = response.json()

                st.success("Document processed successfully!")

                st.write(
                    f"**Pages:** {data.get('total_pages', 0)}"
                )

                st.write(
                    f"**Chunks:** {data.get('total_chunks', 0)}"
                )

            else:

                st.error(
                    f"Upload failed: {response.text}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Unable to connect to the backend. "
                "Please make sure FastAPI is running on port 8000."
            )

        except requests.exceptions.Timeout:

            st.error(
                "The document processing request timed out."
            )

        except Exception as e:

            st.error(
                f"Unexpected error: {str(e)}"
            )


# --------------------------------------------------
# Question Section
# --------------------------------------------------

st.markdown("---")

st.markdown("### 💬 Ask a Question")

question = st.text_input(
    "Enter your question",
    placeholder="Example: Who is the applicant?"
)


ask_button = st.button(
    "🔎 Ask Question",
    type="primary"
)


# --------------------------------------------------
# Query Backend
# --------------------------------------------------

if ask_button:

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Searching documents..."):

                response = requests.post(
                    f"{BACKEND_URL}/query",
                    json={
                        "question": question
                    },
                    timeout=120
                )

            if response.status_code == 200:

                data = response.json()

                answer = data.get(
                    "answer",
                    "Information not found in the provided document."
                )

                citations = data.get(
                    "citations",
                    []
                )

                # --------------------------------------------------
                # Answer
                # --------------------------------------------------

                st.markdown("---")
                st.markdown("## 🤖 Answer")

                st.write(answer)

                # --------------------------------------------------
                # Sources
                # --------------------------------------------------

                st.markdown("## 📚 Sources")

                if citations:

                    unique_citations = []
                    seen = set()

                    for citation in citations:

                        source = citation.get(
                            "source",
                            "Unknown"
                        )

                        page = citation.get(
                            "page",
                            "Unknown"
                        )

                        chunk = citation.get(
                            "chunk",
                            "Unknown"
                        )

                        citation_id = (
                            source,
                            page,
                            chunk
                        )

                        if citation_id not in seen:

                            seen.add(citation_id)

                            unique_citations.append(
                                citation
                            )

                    for citation in unique_citations:

                        source = citation.get(
                            "source",
                            "Unknown"
                        )

                        page = citation.get(
                            "page",
                            "Unknown"
                        )

                        chunk = citation.get(
                            "chunk",
                            "Unknown"
                        )

                        st.markdown(
                            f"📄 **{source}**  \n"
                            f"Page {page} • Chunk {chunk}"
                        )

                else:

                    st.info(
                        "No relevant sources found."
                    )

            else:

                st.error(
                    f"Query failed: {response.text}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Unable to connect to the backend. "
                "Please make sure FastAPI is running on port 8000."
            )

        except requests.exceptions.Timeout:

            st.error(
                "The query request timed out."
            )

        except Exception as e:

            st.error(
                f"Unexpected error: {str(e)}"
            )