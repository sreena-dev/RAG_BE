# File: backend/app/services/vector_store_service.py

import chromadb
from chromadb.utils import embedding_functions
from ..core.settings import GOOGLE_API_KEY  # Changed to relative
import os
import uuid

# --- Constants ---
# Use os.path.join for cross-platform compatibility
DB_PATH = os.path.join("rag_backend", "db")  # Path to store the DB on disk
COLLECTION_NAME = "rag_collection"  # Name of our main collection


class VectorStoreService:
    """
    A service class to manage all interactions with the ChromaDB
    vector store.
    """

    def __init__(self):
        """
        Initializes the ChromaDB client and sets up the
        embedding function using the Google Gemini model.
        """
        try:
            # 1. Initialize the ChromaDB client
            os.makedirs(DB_PATH, exist_ok=True)  # Ensure the 'db' directory exists
            self.client = chromadb.PersistentClient(path=DB_PATH)

            # 2. Set up the Embedding Function
            self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
                # This model runs 100% on your local machine.
            )

            # 3. Get or Create the Collection
            self.collection = self.client.get_or_create_collection(
                name=COLLECTION_NAME,
                embedding_function=self.embedding_function
            )

            print(f"--- VectorStoreService initialized ---")
            print(f"Collection '{COLLECTION_NAME}' loaded/created.")
            print(f"Current document count: {self.collection.count()}")

        except Exception as e:
            print(f"Error initializing VectorStoreService: {e}")
            raise

    # --- THIS IS THE CODE THAT HAD THE BUG ---

    def _chunk_text(self, text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> list[str]:
        """
        Splits a long text into smaller chunks with overlap.
        This is our "from scratch" text splitter.
        """
        if len(text) <= chunk_size:
            return [text]

        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            # Add the chunk to the list
            chunks.append(text[start:end])
            # Move the start pointer back by the overlap amount
            start += chunk_size - chunk_overlap

            # If the next start is past the end, we're done
            if start + (chunk_size - chunk_overlap) > len(text):
                break

        return chunks

    async def add_document(self, text: str, metadata: dict) -> int:
        """
        Chunks a document, creates embeddings, and stores them.
        """
        print(f"Starting ingestion for metadata: {metadata}")

        # 1. Chunk the text
        chunks = self._chunk_text(text)
        print(f"Text split into {len(chunks)} chunks.")

        if not chunks:
            print("No text chunks to add.")
            return 0

        # 2. Prepare for ChromaDB
        source_id = metadata.get("source", "unknown")

        documents_to_add = []
        metadatas_to_add = []
        ids_to_add = []

        for i, chunk in enumerate(chunks):
            chunk_id = f"{source_id}_chunk_{i}"

            documents_to_add.append(chunk)
            metadatas_to_add.append(metadata)
            ids_to_add.append(chunk_id)

        # 3. Add to ChromaDB
        try:
            #
            # !!!!!!!!!!! THE FIX IS HERE !!!!!!!!!!!
            #
            self.collection.add(  # <-- Removed the extra dot
                documents=documents_to_add,
                metadatas=metadatas_to_add,
                ids=ids_to_add
            )

            new_count = self.collection.count()
            print(f"Successfully added {len(chunks)} chunks. New total: {new_count}")
            return len(chunks)

        except Exception as e:
            print(f"Error adding documents to Chroma: {e}")
            raise


# --- Singleton Instance ---
vector_store_service = VectorStoreService()