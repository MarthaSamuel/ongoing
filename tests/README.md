# Tests for RAG Application

This directory contains unit tests for the RAG application components.

## Test Structure

- `test_rag_app.py`: Tests for the core RAG system functionality
- `test_rag_ui.py`: Tests for the Gradio UI components
- `run_tests.py`: Script to run all tests

## Running Tests

### Run all tests:
```bash
python tests/run_tests.py
```

### Run specific test file:
```bash
python tests/run_tests.py test_rag_app
```

### Run tests with Python unittest directly:
```bash
python -m unittest discover tests/ -v
```

## Test Coverage

The tests cover:

- RAG system initialization
- Document loading for PDF, DOCX, and PPTX formats
- Query functionality
- Error handling
- UI component functionality
- Edge cases and invalid inputs

## Mocking

Tests use mocking to avoid actual document processing and external API calls, focusing on logic and flow validation.