"""
FRC Document Loader - Handles loading various document types
"""
from pathlib import Path
from typing import List, Dict
import os

class FRCDocumentLoader:
    """Loads FRC documentation for RAG processing"""
    
    def __init__(self, data_directory: str):
        """Initialize with path to data directory"""
        self.data_dir = Path(data_directory)
    
    def list_files(self) -> List[str]:
        """List all files in the data directory"""
        if not self.data_dir.exists():
            print(f"Directory {self.data_dir} does not exist")
            return []
        
        files = []
        for file_path in self.data_dir.iterdir():
            if file_path.is_file():
                files.append(str(file_path))
        
        return files

    def load_text_files(self) -> List[Dict[str, str]]:
        """Load all text files recursively from data directory"""
        documents = []
        
        # Walk through all subdirectories recursively
        for file_path in self.data_dir.rglob("*.txt"):
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    
                # Create relative path for better source tracking
                relative_path = file_path.relative_to(self.data_dir)
                
                documents.append({
                    'filename': file_path.name,
                    'content': content,
                    'file_path': str(file_path),
                    'source_category': str(relative_path.parent),
                    'relative_path': str(relative_path)
                })
                
            except Exception as e:
                print(f"❌ Error loading {file_path}: {e}")
                
        return documents

# Test the class
if __name__ == "__main__":
    # Test with our data directory
    loader = FRCDocumentLoader("data")
    documents = loader.load_text_files()
    print(f"\nLoaded {len(documents)} documents")
    
    # Show first document preview
    if documents:
        first_doc = documents[0]
        print(f"\nFirst document: {first_doc['filename']}")
        print(f"Content preview: {first_doc['content'][:100]}...")