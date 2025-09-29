"""
FRC Embedding Generator - Converts text chunks to numerical vectors
"""
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict

class FRCEmbeddingGenerator:
    """Generates embeddings for FRC document chunks"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize with embedding model"""
        print(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
    
    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Convert list of texts to embeddings"""
        
        embeddings = self.model.encode(
            texts,
            show_progress_bar=True,
            normalize_embeddings=True  # Normalize for better similarity search
        )
        
        return embeddings

    def process_chunks(self, chunks: List[Dict[str, str]]) -> tuple:
        """Process document chunks and return embeddings with metadata"""
        texts = [chunk['content'] for chunk in chunks]
        embeddings = self.generate_embeddings(texts)
        
        # Add embedding to each chunk
        processed_chunks = []
        for i, chunk in enumerate(chunks):
            processed_chunk = chunk.copy()
            processed_chunk['embedding'] = embeddings[i]
            processed_chunks.append(processed_chunk)
        
        return embeddings, processed_chunks

# Test the class
if __name__ == "__main__":
    # Test with real document chunks
    from document_loader import FRCDocumentLoader
    from text_processor import FRCTextProcessor
    
    print("=== Testing with Real Document Chunks ===")
    
    # Load and process documents
    loader = FRCDocumentLoader("data")
    documents = loader.load_text_files()
    
    processor = FRCTextProcessor(chunk_size=200, chunk_overlap=50)
    chunks = processor.process_documents(documents)
    
    # Generate embeddings
    generator = FRCEmbeddingGenerator()
    embeddings, processed_chunks = generator.process_chunks(chunks)
    
    print(f"\nFinal Results:")
    print(f"- Document chunks: {len(chunks)}")
    print(f"- Embeddings generated: {embeddings.shape[0]}")
    print(f"- Embedding dimensions: {embeddings.shape[1]}")
    
    if processed_chunks:
        print(f"\nFirst chunk with embedding:")
        chunk = processed_chunks[0]
        print(f"- Source: {chunk['source_file']}")
        print(f"- Content preview: {chunk['content'][:60]}...")
        print(f"- Embedding preview: {chunk['embedding'][:3]}...")