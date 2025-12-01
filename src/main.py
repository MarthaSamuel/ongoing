"""
Main entry point for the RAG application.
This script can be used to either run the Gradio UI or test the RAG system directly.
"""
import argparse
import os
from rag_app import RAGSystem

def main():
    parser = argparse.ArgumentParser(description="RAG System Application")
    parser.add_argument("--ui", action="store_true", help="Launch the Gradio UI")
    parser.add_argument("--data-path", default="./data", help="Path to data directory")
    
    args = parser.parse_args()
    
    if args.ui:
        # Launch the Gradio UI
        from rag_ui import RAGUI
        print("Launching Gradio UI...")
        rag_ui = RAGUI()
        rag_ui.run_ui(share=True)
    else:
        # Run in command-line mode
        print("Initializing RAG System...")
        rag_system = RAGSystem()
        
        # Collect all document files from the data directory
        file_paths = []
        for root, dirs, files in os.walk(args.data_path):
            for file in files:
                if file.lower().endswith(('.pdf', '.docx', '.pptx')):
                    file_paths.append(os.path.join(root, file))
        
        if not file_paths:
            print(f"No documents found in {args.data_path} directory.")
            return
        
        print(f"Loading {len(file_paths)} documents...")
        success = rag_system.load_documents(file_paths)
        
        if success:
            print("RAG System initialized successfully!")
            
            print("\nYou can now ask questions. Type 'quit' to exit.")
            try:
                while True:
                    question = input("\nQuestion: ")
                    if question.lower() in ['quit', 'exit', 'q']:
                        break
                    
                    if question.strip():
                        result = rag_system.query(question)
                        print(f"Answer: {result}")
                    else:
                        print("Please enter a question.")
            except KeyboardInterrupt:
                print("\nShutting down...")
        else:
            print("Failed to initialize RAG system.")

if __name__ == "__main__":
    main()