"""
FRC RAG System - Complete Retrieval-Augmented Generation pipeline
"""
from typing import List, Dict
from .document_loader import FRCDocumentLoader
from .text_processor import FRCTextProcessor
from .embedding_generator import FRCEmbeddingGenerator
from .vector_store import FRCVectorStore
import ollama

class FRCRAGSystem:
    """Complete RAG system for FRC programming questions"""
    
    def __init__(self, data_directory: str = "data"):
        """Initialize the complete RAG pipeline"""
        print("🚀 Initializing FRC RAG System...")
        
        # Initialize components
        self.loader = FRCDocumentLoader(data_directory)
        self.processor = FRCTextProcessor(chunk_size=300, chunk_overlap=75)
        self.embedding_generator = FRCEmbeddingGenerator()
        self.vector_store = FRCVectorStore()
        
        # System state
        self.is_indexed = False
    
    def build_knowledge_base(self):
        """Build the complete knowledge base from documents"""
        print("\n📚 Indexing official WPILib documentation from github.com/wpilibsuite/frc-docs...")
        
        documents = self.loader.load_text_files()
        if not documents:
            print("❌ No documents found to index!")
            return False
        
        chunks = self.processor.process_documents(documents)
        embeddings, processed_chunks = self.embedding_generator.process_chunks(chunks)
        self.vector_store.add_embeddings(embeddings, processed_chunks)
        
        self.is_indexed = True
        print(f"Knowledge base ready: {len(processed_chunks)} chunks from {len(documents)} official documents")
        return True
    
    def retrieve_context(self, query: str, top_k: int = 3) -> List[Dict]:
        """Retrieve relevant context for a query"""
        if not self.is_indexed:
            print("❌ Knowledge base not built yet! Call build_knowledge_base() first.")
            return []
        
        # Generate embedding for query
        query_embedding = self.embedding_generator.model.encode(
            [query], 
            normalize_embeddings=True
        )[0]
        
        # Search for relevant chunks
        results = self.vector_store.search(query_embedding, top_k=top_k)
        
        return results
    
    def generate_answer(self, query: str) -> Dict:
        """Generate complete RAG response with LLM"""
        
        # Retrieve relevant context
        context_chunks = self.retrieve_context(query, top_k=3)
        
        if not context_chunks:
            return {
                "query": query,
                "answer": "No relevant information found in knowledge base.",
                "sources": [],
                "context": []
            }
        
        # Build context for LLM
        context_text = "\n\n".join([
            f"Source: {chunk['source_file']}\n{chunk['content']}"
            for chunk in context_chunks
        ])
        
        # Create prompt following FRC RAG best practices
        prompt = f"""You are an expert technical assistant for FIRST Robotics Competition (FRC) coding and control systems. Your primary goal is to provide accurate, organized, and high-quality answers that reflect engineering and programming best practices, using only the documents provided.

Use the following pieces of retrieved context to answer the question. 
If the information required to answer the question is not present in the context, you must clearly state that you do not know the answer, and do not attempt to fabricate or invent information.

Ensure your response is clear, well-structured, detailed, and concise (use a maximum of three sentences where possible).

Context: {context_text}

Question: {query}

Helpful Answer:"""
        
        try:
            # Generate response using Ollama
            response = ollama.chat(
                model='llama3.2',
                messages=[{'role': 'user', 'content': prompt}]
            )
            
            answer = response['message']['content']
            
        except Exception as e:
            answer = f"Error generating response: {e}"
        
        return {
            "query": query,
            "answer": answer,
            "sources": [chunk['source_file'] for chunk in context_chunks],
            "context_chunks": context_chunks
        }

# Test the complete system
if __name__ == "__main__":
    print("=== Testing Complete FRC RAG System ===")
    
    # Initialize RAG system
    rag = FRCRAGSystem()
    
    # Build knowledge base
    success = rag.build_knowledge_base()
    
    if success:
        # Test queries
        test_queries = [
            "motor safety",
            "command based programming",
            "subsystem implementation"
        ]
        
        for query in test_queries:
            result = rag.generate_answer(query)
            
            print(f"\nQuery: {result['query']}")
            print(f"Sources: {result['sources']}")
            print("Retrieved Context:")
            print(result['retrieved_context'])
            print("-" * 50)