import os
import pickle
import faiss
import numpy as np
from pathlib import Path
from typing import List, Dict
from src.document_loader import FRCDocumentLoader
from src.text_processor import FRCTextProcessor
from src.embedding_generator import FRCEmbeddingGenerator
from src.vector_store import FRCVectorStore

class BatchRAGProcessor:
    """Process large document collections in batches"""
    
    def __init__(self, batch_size: int = 20):
        self.batch_size = batch_size
        self.loader = FRCDocumentLoader("data")
        self.processor = FRCTextProcessor(chunk_size=300, chunk_overlap=75)
        self.embedding_generator = FRCEmbeddingGenerator()
        self.vector_store = FRCVectorStore()
        
        print(f"Batch processor initialized with batch size: {batch_size}")

if __name__ == "__main__":
    processor = BatchRAGProcessor(batch_size=15)
    print("Batch processor created successfully")