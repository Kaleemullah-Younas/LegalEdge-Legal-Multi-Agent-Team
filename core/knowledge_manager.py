import tempfile
from typing import Set
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.chunking.document import DocumentChunking
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.embedder.google import GeminiEmbedder


class KnowledgeManager:
    def __init__(self, collection: str, path: str):
        self.vector_db = ChromaDb(
            collection=collection,
            path=path,
            persistent_client=True,
            embedder=GeminiEmbedder()
        )
        self.knowledge_base = None
        self.processed_files: Set[str] = set()
    
    def process_document(self, file_name: str, file_content: bytes, chunk_size: int, overlap: int) -> bool:
        if file_name in self.processed_files:
            return False
        
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                temp_file.write(file_content)
                temp_path = temp_file.name
            
            kb = Knowledge(
                name="LawDocs",
                description="Knowledge base for legal documents",
                vector_db=self.vector_db
            )
            
            kb.add_content(
                name=file_name,
                path=temp_path,
                reader=PDFReader(
                    chunking_strategy=DocumentChunking(chunk_size=chunk_size, overlap=overlap)
                ),
                metadata={"source_file": file_name}
            )
            
            self.knowledge_base = kb
            self.processed_files.add(file_name)
            return True
        except Exception as e:
            raise Exception(f"Error processing document: {e}")
    
    def has_knowledge_base(self) -> bool:
        return self.knowledge_base is not None
    
    def get_knowledge_base(self) -> Knowledge:
        return self.knowledge_base

