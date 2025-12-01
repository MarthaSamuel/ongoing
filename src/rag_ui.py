import gradio as gr
import os
import sys
from rag_app import RAGSystem
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RAGUI:
    def __init__(self, rag_system=None):
        """
        Initialize the RAG UI.
        
        Args:
            rag_system: An instance of RAGSystem. If None, creates a new one.
        """
        self.rag_system = rag_system or RAGSystem()
        self.is_initialized = False

    def initialize_system(self):
        """Initialize the RAG system by loading documents from data directory."""
        try:
            # Define paths to document directories
            data_dir = "./data"
            file_paths = []
            
            # Collect all document files from subdirectories
            for root, dirs, files in os.walk(data_dir):
                for file in files:
                    if file.lower().endswith(('.pdf', '.docx', '.pptx')):
                        file_paths.append(os.path.join(root, file))
            
            if not file_paths:
                return "No documents found in data directory."
            
            success = self.rag_system.load_documents(file_paths)
            if success:
                self.is_initialized = True
                return "System initialized successfully with documents."
            else:
                return "Failed to initialize system."
        except Exception as e:
            logger.error(f"Error initializing system: {str(e)}")
            return f"Error initializing system: {str(e)}"

    def query(self, question):
        """Query the RAG system and return the answer."""
        if not question or not question.strip():
            return "Please enter a question."
        
        if not self.is_initialized:
            return "System not initialized. Please click 'Initialize System' first."
        
        try:
            result = self.rag_system.query(question)
            return result
        except Exception as e:
            logger.error(f"Error during query: {str(e)}")
            return f"Error during query: {str(e)}"

    def create_interface(self):
        """Create the Gradio interface."""
        with gr.Blocks(title="RAG System UI") as demo:
            gr.Markdown("# 🤖 RAG System Interface")
            gr.Markdown("Ask questions about your documents and get AI-powered answers!")
            
            with gr.Row():
                init_btn = gr.Button("Initialize System")
                init_status = gr.Textbox(label="Initialization Status", interactive=False)
            
            with gr.Row():
                question = gr.Textbox(label="Your Question", placeholder="Enter your question here...")
            
            with gr.Row():
                submit_btn = gr.Button("Get Answer")
            
            with gr.Row():
                answer = gr.Textbox(label="Answer", interactive=False, lines=8)
            
            # Event handling
            init_btn.click(
                fn=self.initialize_system,
                inputs=[],
                outputs=[init_status]
            )
            
            submit_btn.click(
                fn=self.query,
                inputs=[question],
                outputs=[answer]
            )
            
            # Allow question submission with Enter key
            question.submit(
                fn=self.query,
                inputs=[question],
                outputs=[answer]
            )
        
        return demo

    def run_ui(self, share=False, server_name="0.0.0.0", server_port=7860):
        """Run the Gradio UI."""
        interface = self.create_interface()
        interface.launch(share=share, server_name=server_name, server_port=server_port)

if __name__ == "__main__":
    # Create RAG UI instance and run it
    rag_ui = RAGUI()
    rag_ui.run_ui(share=True)