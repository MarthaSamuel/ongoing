import unittest
from unittest.mock import Mock, patch, MagicMock
from src.rag_ui import RAGUI


class TestRAGUI(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.mock_rag = Mock()
        self.ui = RAGUI(self.mock_rag)

    def test_initialization(self):
        """Test RAG UI initialization."""
        self.assertIsNotNone(self.ui)
        self.assertEqual(self.ui.rag_system, self.mock_rag)

    @patch('src.rag_ui.gr')
    def test_create_interface(self, mock_gr):
        """Test creating Gradio interface."""
        # Mock the gr.Interface
        mock_interface = Mock()
        mock_gr.Interface.return_value = mock_interface
        
        # Create the interface
        interface = self.ui.create_interface()
        
        # Check that gr.Interface was called
        self.assertIsNotNone(mock_gr.Interface.call_args)
        
        # Verify the interface was configured properly
        mock_interface.queue.assert_called_once()
        mock_interface.launch.assert_not_called()  # launch shouldn't be called during creation

    def test_initialize_system_success(self):
        """Test system initialization success."""
        # Mock the load_documents method to return True
        self.mock_rag.load_documents.return_value = True
        
        result = self.ui.initialize_system()
        
        self.assertEqual(result, "System initialized successfully with documents.")

    def test_initialize_system_failure(self):
        """Test system initialization failure."""
        # Mock the load_documents method to return False
        self.mock_rag.load_documents.return_value = False
        
        result = self.ui.initialize_system()
        
        self.assertEqual(result, "Failed to initialize system.")

    def test_query(self):
        """Test querying the system."""
        # Mock the query method to return a response
        self.mock_rag.query.return_value = "Test answer"
        
        result = self.ui.query("Test question")
        
        self.assertEqual(result, "Test answer")
        self.mock_rag.query.assert_called_once_with("Test question")

    def test_query_empty_question(self):
        """Test querying with empty question."""
        result = self.ui.query("")
        
        self.assertEqual(result, "Please enter a question.")
        self.mock_rag.query.assert_not_called()

    @patch('src.rag_ui.RAGSystem')
    @patch('src.rag_ui.gr')
    def test_run_ui(self, mock_gr, mock_rag_class):
        """Test running the UI."""
        # Mock the gradio interface
        mock_interface = Mock()
        mock_gr.Interface.return_value = mock_interface
        
        # Mock the RAG system
        mock_rag_instance = Mock()
        mock_rag_class.return_value = mock_rag_instance
        mock_rag_instance.load_documents.return_value = True
        
        # Create a RAGUI instance with the mock
        ui = RAGUI(mock_rag_instance)
        
        # Mock the interface launch method
        mock_interface.launch = Mock()
        
        # Call run_ui with share=False to avoid actual server launch
        ui.run_ui(share=False)
        
        # Check that the interface was created and launched
        mock_interface.launch.assert_called_once()


if __name__ == '__main__':
    unittest.main()