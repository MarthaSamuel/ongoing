import unittest
import os
import tempfile
from unittest.mock import Mock, patch
from src.rag_app import RAGSystem


class TestRAGSystem(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.temp_dir = tempfile.mkdtemp()
        self.rag = RAGSystem()

    def tearDown(self):
        """Clean up after each test method."""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_initialization(self):
        """Test RAG system initialization."""
        self.assertIsNotNone(self.rag)
        self.assertIsNone(self.rag.vector_store)

    @patch('src.rag_app.PyPDFLoader')
    @patch('src.rag_app.Docx2txtLoader')
    @patch('src.rag_app.UnstructuredPowerPointLoader')
    @patch('src.rag_app.OllamaEmbeddings')
    @patch('src.rag_app.FAISS')
    def test_load_documents_pdf(self, mock_faiss, mock_embeddings, mock_ppt_loader, mock_docx_loader, mock_pdf_loader):
        """Test loading PDF documents."""
        # Mock the loader to return some documents
        mock_loader_instance = Mock()
        mock_loader_instance.load.return_value = ["mock_document"]
        mock_pdf_loader.return_value = mock_loader_instance
        
        mock_embeddings_instance = Mock()
        mock_embeddings.return_value = mock_embeddings_instance
        
        mock_faiss_instance = Mock()
        mock_faiss.from_documents.return_value = mock_faiss_instance

        # Create a temporary PDF file for testing
        pdf_path = os.path.join(self.temp_dir, "test.pdf")
        with open(pdf_path, "w") as f:
            f.write("dummy pdf content")

        result = self.rag.load_documents([pdf_path])
        
        self.assertTrue(result)
        mock_pdf_loader.assert_called_once_with(pdf_path)

    @patch('src.rag_app.PyPDFLoader')
    @patch('src.rag_app.Docx2txtLoader')
    @patch('src.rag_app.UnstructuredPowerPointLoader')
    @patch('src.rag_app.OllamaEmbeddings')
    @patch('src.rag_app.FAISS')
    def test_load_documents_docx(self, mock_faiss, mock_embeddings, mock_ppt_loader, mock_docx_loader, mock_pdf_loader):
        """Test loading DOCX documents."""
        # Mock the loader to return some documents
        mock_loader_instance = Mock()
        mock_loader_instance.load.return_value = ["mock_document"]
        mock_docx_loader.return_value = mock_loader_instance
        
        mock_embeddings_instance = Mock()
        mock_embeddings.return_value = mock_embeddings_instance
        
        mock_faiss_instance = Mock()
        mock_faiss.from_documents.return_value = mock_faiss_instance

        # Create a temporary DOCX file for testing
        docx_path = os.path.join(self.temp_dir, "test.docx")
        with open(docx_path, "w") as f:
            f.write("dummy docx content")

        result = self.rag.load_documents([docx_path])
        
        self.assertTrue(result)
        mock_docx_loader.assert_called_once_with(docx_path)

    @patch('src.rag_app.PyPDFLoader')
    @patch('src.rag_app.Docx2txtLoader')
    @patch('src.rag_app.UnstructuredPowerPointLoader')
    @patch('src.rag_app.OllamaEmbeddings')
    @patch('src.rag_app.FAISS')
    def test_load_documents_pptx(self, mock_faiss, mock_embeddings, mock_ppt_loader, mock_docx_loader, mock_pdf_loader):
        """Test loading PPTX documents."""
        # Mock the loader to return some documents
        mock_loader_instance = Mock()
        mock_loader_instance.load.return_value = ["mock_document"]
        mock_ppt_loader.return_value = mock_loader_instance
        
        mock_embeddings_instance = Mock()
        mock_embeddings.return_value = mock_embeddings_instance
        
        mock_faiss_instance = Mock()
        mock_faiss.from_documents.return_value = mock_faiss_instance

        # Create a temporary PPTX file for testing
        pptx_path = os.path.join(self.temp_dir, "test.pptx")
        with open(pptx_path, "w") as f:
            f.write("dummy pptx content")

        result = self.rag.load_documents([pptx_path])
        
        self.assertTrue(result)
        mock_ppt_loader.assert_called_once_with(pptx_path)

    def test_load_documents_invalid_extension(self):
        """Test loading documents with invalid extension."""
        invalid_path = os.path.join(self.temp_dir, "test.txt")
        with open(invalid_path, "w") as f:
            f.write("dummy txt content")

        result = self.rag.load_documents([invalid_path])
        
        self.assertFalse(result)

    def test_load_documents_nonexistent_file(self):
        """Test loading non-existent document."""
        result = self.rag.load_documents([os.path.join(self.temp_dir, "nonexistent.pdf")])
        
        self.assertFalse(result)

    @patch('src.rag_app.OllamaEmbeddings')
    @patch('src.rag_app.FAISS')
    def test_query_without_initialization(self, mock_faiss, mock_embeddings):
        """Test querying before initialization."""
        result = self.rag.query("test question")
        
        self.assertEqual(result, "Please load documents first.")


if __name__ == '__main__':
    unittest.main()