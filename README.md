# RAG System with Gradio UI

This project implements a Retrieval-Augmented Generation (RAG) system that allows users to ask questions about their documents and receive AI-powered answers. The system supports PDF, DOCX, and PPTX document formats.

## Project Structure

```
/workspace/
├── src/                    # Source code
│   ├── rag_app.py          # Main RAG system implementation
│   ├── rag_ui.py           # Gradio UI interface
│   └── main.py             # Main entry point
├── data/                   # Data directory
│   ├── RAG_pdf/            # PDF documents
│   ├── RAG_docx/           # DOCX documents
│   └── RAG_pptx/           # PPTX documents
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Features

- Supports multiple document formats (PDF, DOCX, PPTX)
- Uses Chroma vector database for efficient document retrieval
- Implements RAG with Hugging Face models (FLAN-T5-large by default)
- Provides both command-line and web UI interfaces
- Maintains context and source documents for transparency

## Setup

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Place your documents in the appropriate subdirectories under `data/`:
   - PDF files in `data/RAG_pdf/`
   - DOCX files in `data/RAG_docx/`
   - PPTX files in `data/RAG_pptx/`

## Usage

### Command Line Interface
```bash
python src/main.py
```

### Web Interface (Gradio)
```bash
python src/main.py --ui
```

Or directly:
```bash
python src/rag_ui.py
```

## Configuration

- **Data Path**: By default, the system looks for documents in `./data`. You can change this with the `--data-path` argument.
- **Model**: The default model is `google/flan-t5-large`. You can specify a different model with the `--model` argument.

## How It Works

1. **Document Loading**: The system loads documents from the specified directories
2. **Text Processing**: Documents are cleaned and split into chunks
3. **Vector Storage**: Document chunks are embedded and stored in a Chroma vector database
4. **Query Processing**: When a question is asked, relevant documents are retrieved
5. **Answer Generation**: The LLM generates an answer based on the retrieved context

## Requirements

- Python 3.8+
- See `requirements.txt` for detailed package dependencies

## Customization

You can customize the system by modifying:
- `src/rag_app.py`: Core RAG functionality
- `src/rag_ui.py`: Web interface
- Model selection in `src/main.py` or by using the `--model` argument