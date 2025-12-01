#!/usr/bin/env python3
"""
Test script to verify the RAG system functionality.
"""

import os
from src.rag_app import RAGSystem

def test_basic_functionality():
    print("Testing basic RAG system functionality...")
    
    # Create RAG system instance
    rag_system = RAGSystem()
    print("✓ RAGSystem created successfully")
    
    # Test with empty file list
    result = rag_system.load_documents([])
    assert result == False, "Expected False for empty file list"
    print("✓ Empty file list handled correctly")
    
    # Test query without initialization
    result = rag_system.query("test question")
    assert result == "Please load documents first.", "Expected initialization message"
    print("✓ Query without initialization handled correctly")
    
    print("\nAll basic functionality tests passed!")

if __name__ == "__main__":
    test_basic_functionality()