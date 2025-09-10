import os
import sys
from sentence_transformers import SentenceTransformer
import numpy as np
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config.config import EMBEDDING_MODEL

class EmbeddingModel:
    def __init__(self):
        try:
            self.model = SentenceTransformer(EMBEDDING_MODEL)
        except Exception as e:
            raise RuntimeError(f"Failed to load embedding model: {str(e)}")
    
    def encode(self, texts):
        try:
            if isinstance(texts, str):
                texts = [texts]
            embeddings = self.model.encode(texts)
            return embeddings
        except Exception as e:
            raise RuntimeError(f"Failed to encode texts: {str(e)}")
    
    def similarity(self, embedding1, embedding2):
        try:
            return np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
        except Exception as e:
            raise RuntimeError(f"Failed to calculate similarity: {str(e)}")

def get_embedding_model():
    return EmbeddingModel()