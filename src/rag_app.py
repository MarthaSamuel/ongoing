import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, UnstructuredPowerPointLoader
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RAGSystem:
    def __init__(self):
        """Initialize the RAG system."""
        self.vector_store = None
        self.qa_chain = None

    def load_documents(self, file_paths):
        """
        Load documents from a list of file paths.
        
        Args:
            file_paths (list): List of file paths to load
            
        Returns:
            bool: True if documents were loaded successfully, False otherwise
        """
        if not file_paths:
            return False

        documents = []
        valid_extensions = {'.pdf', '.docx', '.pptx'}
        
        for file_path in file_paths:
            # Check if file exists
            if not os.path.exists(file_path):
                logger.error(f"File does not exist: {file_path}")
                continue
                
            # Get file extension
            _, ext = os.path.splitext(file_path.lower())
            
            # Load based on file type
            if ext == '.pdf':
                loader = PyPDFLoader(file_path)
            elif ext == '.docx':
                loader = Docx2txtLoader(file_path)
            elif ext == '.pptx':
                loader = UnstructuredPowerPointLoader(file_path)
            else:
                logger.warning(f"Unsupported file type: {ext} for file {file_path}")
                continue
            
            try:
                docs = loader.load()
                documents.extend(docs)
            except Exception as e:
                logger.error(f"Error loading file {file_path}: {str(e)}")
                continue

        if not documents:
            logger.error("No documents were loaded successfully")
            return False

        # Create embeddings and vector store
        try:
            embeddings = OllamaEmbeddings(model="llama2")
            self.vector_store = FAISS.from_documents(documents, embeddings)
            
            # Create the QA chain using the new API
            llm = Ollama(model="llama2")
            
            # Create a prompt template
            prompt = ChatPromptTemplate.from_messages([
                ("system", "You are a helpful assistant that answers questions based on the provided context."),
                ("human", "Context: {context}\n\nQuestion: {input}"),
            ])
            
            # Create document chain
            document_chain = create_stuff_documents_chain(llm, prompt)
            
            # Create retrieval chain
            retriever = self.vector_store.as_retriever()
            self.qa_chain = create_retrieval_chain(retriever, document_chain)
            
            logger.info(f"Successfully loaded {len(documents)} documents")
            return True
        except Exception as e:
            logger.error(f"Error creating vector store: {str(e)}")
            return False

    def query(self, question):
        """
        Query the RAG system with a question.
        
        Args:
            question (str): The question to ask
            
        Returns:
            str: The answer to the question or an error message
        """
        if not self.qa_chain:
            return "Please load documents first."
        
        if not question.strip():
            return "Please provide a question."
        
        try:
            result = self.qa_chain.invoke({"input": question})
            return result.get("answer", "No answer found.")
        except Exception as e:
            logger.error(f"Error during query: {str(e)}")
            return f"Error processing query: {str(e)}"