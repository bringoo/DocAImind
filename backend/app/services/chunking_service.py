from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class ChunkService:

    def __init__(
        self,
        chunk_size: int = 1200,
        chunk_overlap: int = 180
    ):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def create_chunks(self, pages, source_file):

        documents = []
        chunk_id = 1

        for page in pages:

            page_number = page["page"]
            text = page["text"]

            chunks = self.splitter.split_text(text)

            for chunk in chunks:

                documents.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "page": page_number,
                            "chunk": chunk_id,
                            "source": source_file
                        }
                    )
                )

                chunk_id += 1

        return documents