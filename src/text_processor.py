"""
FRC Text Processor - Handles text chunking and preprocessing
"""
from typing import List, Dict

class FRCTextProcessor:
    """Processes text documents for RAG system"""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """Initialize with chunking parameters"""
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        print(f"Text processor initialized - chunk_size: {chunk_size}, overlap: {chunk_overlap}")
    
    def simple_chunk_text(self, text: str) -> List[str]:
        """Split text into overlapping chunks"""
        if len(text) <= self.chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            # Get chunk end position
            end = start + self.chunk_size
            
            # If we're not at the end, try to break at word boundary
            if end < len(text):
                # Look for last space within chunk to avoid splitting words
                last_space = text.rfind(' ', start, end)
                if last_space > start:
                    end = last_space
            
            chunk = text[start:end].strip()
            if chunk:  # Only add non-empty chunks
                chunks.append(chunk)
            
            # Move start position with overlap
            start = end - self.chunk_overlap
            
            # Prevent infinite loop
            if start >= end:
                start = end
        
        return chunks

    def process_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """Process a list of documents and return chunked versions"""
        all_chunks = []
        
        for doc in documents:
            text = doc['content']
            chunks = self.simple_chunk_text(text)
            
            
            for i, chunk in enumerate(chunks):
                all_chunks.append({
                    'content': chunk,
                    'source_file': doc['filename'],
                    'chunk_id': f"{doc['filename']}_chunk_{i}",
                    'chunk_index': i
                })
        
        return all_chunks

# Test the class
if __name__ == "__main__":
    # Test with our document loader
    from document_loader import FRCDocumentLoader
    
    print("=== Testing with Real Documents ===")
    loader = FRCDocumentLoader("data")
    documents = loader.load_text_files()
    
    processor = FRCTextProcessor(chunk_size=200, chunk_overlap=50)
    chunks = processor.process_documents(documents)
    
    print(f"\nFinal Results:")
    print(f"- Input documents: {len(documents)}")
    print(f"- Output chunks: {len(chunks)}")
    
    # Show all chunks
    for i, chunk in enumerate(chunks):
        print(f"\n--- Chunk {i+1} ---")
        print(f"Source: {chunk['source_file']}")
        print(f"ID: {chunk['chunk_id']}")
        print(f"Content: {chunk['content']}")
        print(f"Length: {len(chunk['content'])} chars")