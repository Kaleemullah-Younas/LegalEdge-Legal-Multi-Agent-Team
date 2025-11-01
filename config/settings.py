import os


class Settings:
    APP_TITLE = "LegalEdge"
    APP_ICON = "⚖️"
    LAYOUT = "wide"
    
    CHROMA_COLLECTION = "law"
    CHROMA_PATH = "tmp/chromadb"
    
    DEFAULT_CHUNK_SIZE = 1000
    DEFAULT_OVERLAP = 200
    CHUNK_SIZE_MIN = 1
    CHUNK_SIZE_MAX = 5000
    OVERLAP_MIN = 1
    OVERLAP_MAX = 1000
    
    GEMINI_MODEL = "gemini-2.0-flash-exp"
    
    @staticmethod
    def set_api_key(key: str):
        os.environ["GOOGLE_API_KEY"] = key
    
    @staticmethod
    def get_api_key() -> str:
        return os.environ.get("GOOGLE_API_KEY", "")

