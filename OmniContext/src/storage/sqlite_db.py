import sqlite3
import sqlite_vec
import os
from typing import List, Tuple
from langchain_openai import OpenAIEmbeddings # Or your preferred embedding model

class VectorDB:
    def __init__(self, db_path: str = "data/vector_store.db"):
        self.db_path = db_path
        # Ensure the data directory exists
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        # Initialize connection and load the vector extension
        self.conn = sqlite3.connect(self.db_path)
        self.conn.enable_load_extension(True)
        sqlite_vec.load(self.conn)
        
        self.create_tables()

    def create_tables(self):
        """Creates the relational and vector tables."""
        # Table for raw text and metadata
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                metadata TEXT -- Stores JSON string of page_no, filename, etc.
            );
        """)

        # Virtual Table for vector search (384 is common for small, fast models)
        # Change dimensions based on your embedding model (e.g., 1536 for OpenAI)
        self.conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS vec_index USING vec0(
                embedding float[384], 
                document_id integer
            );
        """)
        self.conn.commit()

    def insert_document(self, content: str, embedding: List[float], metadata: str):
        """Inserts text into standard table and vector into virtual table."""
        cursor = self.conn.cursor()
        
        # 1. Insert text content
        cursor.execute(
            "INSERT INTO documents (content, metadata) VALUES (?, ?)", 
            (content, metadata)
        )
        doc_id = cursor.lastrowid
        
        # 2. Insert vector (must be serialized as a blob for sqlite-vec)
        # Note: sqlite-vec handles the conversion if passed correctly
        cursor.execute(
            "INSERT INTO vec_index(document_id, embedding) VALUES (?, ?)",
            (doc_id, embedding)
        )
        self.conn.commit()

    def search(self, query_embedding: List[float], k: int = 3) -> List[Tuple[str, float]]:
        """Performs a K-Nearest Neighbor search."""
        query = """
            SELECT 
                d.content, 
                v.distance 
            FROM documents d
            JOIN vec_index v ON d.id = v.document_id
            WHERE v.embedding MATCH ? AND v.k = ?
            ORDER BY v.distance ASC
        """
        cursor = self.conn.execute(query, (query_embedding, k))
        return cursor.fetchall()