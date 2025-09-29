"""
FRC RAG Knowledge Base - Main Entry Point
Complete system demonstration
"""
from src.rag_system import FRCRAGSystem

def main():
    print("\n")
    print("🤖 FRC Coding RAG Model")
    print("=" * 50)
    
    # Initialize system
    rag = FRCRAGSystem()
    
    # Build knowledge base
    success = rag.build_knowledge_base()
    
    if not success:
        print("Failed to build knowledge base!")
        return
    
    print("\n🎯 System ready! You can now ask FRC programming questions.")
    print("Type 'quit' to exit.\n")
    
    # Interactive query loop
    while True:
        query = input("FRC Question: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("👋 Thanks for using the FRC RAG system!")
            print("\n"*2)
            break
        
        if not query:
            continue
            
        ## Process query
        result = rag.generate_answer(query)
        
        print(f"📚 Sources: {', '.join(set(result['sources']))}")
        print(f"\n🤖 Generated Answer:")
        print(result['answer'])
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()