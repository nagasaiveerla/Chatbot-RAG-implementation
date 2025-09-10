import os
import sys
import pickle
import numpy as np
from typing import List, Dict
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.embeddings import get_embedding_model
from config.config import CHUNK_SIZE, CHUNK_OVERLAP, MAX_CHUNKS, VECTOR_STORE_PATH

class RAGSystem:
    def __init__(self):
        self.embedding_model = None
        self.documents = []
        self.embeddings = []
        self.chunks = []
    
    def _ensure_embedding_model(self):
        if self.embedding_model is None:
            self.embedding_model = get_embedding_model()
        
    def chunk_text(self, text: str) -> List[str]:
        try:
            words = text.split()
            chunks = []
            for i in range(0, len(words), CHUNK_SIZE - CHUNK_OVERLAP):
                chunk = " ".join(words[i:i + CHUNK_SIZE])
                chunks.append(chunk)
            return chunks
        except Exception as e:
            raise RuntimeError(f"Failed to chunk text: {str(e)}")
    
    def add_document(self, text: str, filename: str = ""):
        try:
            self._ensure_embedding_model()
            chunks = self.chunk_text(text)
            for chunk in chunks:
                self.chunks.append({
                    'text': chunk,
                    'filename': filename,
                    'chunk_id': len(self.chunks)
                })
            
            chunk_embeddings = self.embedding_model.encode([chunk for chunk in chunks])
            if len(self.embeddings) == 0:
                self.embeddings = chunk_embeddings
            else:
                self.embeddings = np.vstack([self.embeddings, chunk_embeddings])
                
        except Exception as e:
            raise RuntimeError(f"Failed to add document: {str(e)}")
    
    def retrieve_relevant_chunks(self, query: str) -> List[Dict]:
        try:
            if len(self.chunks) == 0:
                return []
            
            self._ensure_embedding_model()
            query_embedding = self.embedding_model.encode([query])[0]
            
            similarities = []
            for i, chunk_embedding in enumerate(self.embeddings):
                similarity = self.embedding_model.similarity(query_embedding, chunk_embedding)
                similarities.append((similarity, i))
            
            similarities.sort(reverse=True, key=lambda x: x[0])
            
            relevant_chunks = []
            for similarity, idx in similarities[:MAX_CHUNKS]:
                chunk_info = self.chunks[idx].copy()
                chunk_info['similarity'] = similarity
                relevant_chunks.append(chunk_info)
            
            return relevant_chunks
        except Exception as e:
            raise RuntimeError(f"Failed to retrieve chunks: {str(e)}")
    
    def save_vector_store(self):
        try:
            os.makedirs(VECTOR_STORE_PATH, exist_ok=True)
            with open(f"{VECTOR_STORE_PATH}/chunks.pkl", "wb") as f:
                pickle.dump(self.chunks, f)
            with open(f"{VECTOR_STORE_PATH}/embeddings.pkl", "wb") as f:
                pickle.dump(self.embeddings, f)
        except Exception as e:
            raise RuntimeError(f"Failed to save vector store: {str(e)}")
    
    def load_vector_store(self):
        try:
            if os.path.exists(f"{VECTOR_STORE_PATH}/chunks.pkl"):
                with open(f"{VECTOR_STORE_PATH}/chunks.pkl", "rb") as f:
                    self.chunks = pickle.load(f)
                with open(f"{VECTOR_STORE_PATH}/embeddings.pkl", "rb") as f:
                    self.embeddings = pickle.load(f)
        except Exception as e:
            print(f"Could not load vector store: {str(e)}")


def get_rag_system():
    rag = RAGSystem()
    rag.load_vector_store()
    return rag