"""
FRC Vector Store - Handles vector storage and similarity search
"""
import faiss
import numpy as np
from typing import List, Dict, Tuple

class FRCVectorStore:
    """Manages vector storage and retrieval for FRC documents"""
    
    def __init__(self, embedding_dimension: int = 384):
        """Initialize FAISS index for vector storage"""
        self.embedding_dim = embedding_dimension
        self.index = faiss.IndexFlatIP(embedding_dimension)  # Inner Product for cosine similarity
        self.chunks = []  # Store chunk metadata
        print(f"Vector store initialized with {embedding_dimension} dimensions")
    
    def add_embeddings(self, embeddings: np.ndarray, chunks: List[Dict]):
        """Add embeddings and corresponding chunks to the store"""
        # Convert to float32 (FAISS requirement)
        embeddings_f32 = embeddings.astype('float32')
        
        # Add to FAISS index
        self.index.add(embeddings_f32)
        
        # Store chunk metadata
        self.chunks.extend(chunks)
        
        # Has added {len(embeddings)} embeddings to vector store
    
    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Dict]:
        """Search for most similar chunks to query"""
        if self.index.ntotal == 0:
            print("❌ No vectors in store yet!")
            return []
        
        # Convert query to float32 and reshape
        query_f32 = query_embedding.astype('float32').reshape(1, -1)
        
        # Search for similar vectors
        scores, indices = self.index.search(query_f32, top_k)
        
        # Collect results with metadata
        results = []
        for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
            if idx < len(self.chunks):  # Valid index
                result = self.chunks[idx].copy()
                result['similarity_score'] = float(score)
                result['rank'] = i + 1
                results.append(result)
        
        return results

    # In vector_store.py, add these methods to FRCVectorStore:

def save_index(self, filepath="data/vector_index.faiss"):
    """Save the FAISS index and metadata to disk"""
    if self.index.ntotal > 0:
        faiss.write_index(self.index, filepath)
        # Save chunk metadata separately
        import pickle
        with open(filepath.replace('.faiss', '_metadata.pkl'), 'wb') as f:
            pickle.dump(self.chunks, f)
        print(f"Saved vector index with {self.index.ntotal} vectors")

def load_index(self, filepath="data/vector_index.faiss"):
    """Load FAISS index and metadata from disk"""
    try:
        self.index = faiss.read_index(filepath)
        import pickle
        with open(filepath.replace('.faiss', '_metadata.pkl'), 'rb') as f:
            self.chunks = pickle.load(f)
        print(f"Loaded vector index with {self.index.ntotal} vectors")
        return True
    except:
        return False

# Test the class
if __name__ == "__main__":
    # Test with real FRC document embeddings
    from document_loader import FRCDocumentLoader
    from text_processor import FRCTextProcessor
    from embedding_generator import FRCEmbeddingGenerator
    
    print("=== Testing Vector Store with Real FRC Data ===")
    
    # Load and process documents
    loader = FRCDocumentLoader("data")
    documents = loader.load_text_files()
    
    processor = FRCTextProcessor(chunk_size=200, chunk_overlap=50)
    chunks = processor.process_documents(documents)
    
    # Generate embeddings
    generator = FRCEmbeddingGenerator()
    embeddings, processed_chunks = generator.process_chunks(chunks)
    
    # Store in vector database
    store = FRCVectorStore()
    store.add_embeddings(embeddings, processed_chunks)
    
    # Test search with a query about motor safety
    print(f"\n=== Testing Query: 'motor safety' ===")
    query_text = "motor safety"
    query_embedding = generator.model.encode([query_text], normalize_embeddings=True)[0]
    
    results = store.search(query_embedding, top_k=2)
    
    print(f"Query: '{query_text}'")
    print(f"Found {len(results)} relevant chunks:\n")
    
    for result in results:
        print(f"Rank {result['rank']} (Score: {result['similarity_score']:.4f}):")
        print(f"Source: {result['source_file']}")
        print(f"Content: {result['content'][:100]}...")
        print()