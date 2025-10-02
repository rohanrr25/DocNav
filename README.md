# Document Navigator - Hybrid Mode

A document navigator that combines **Local Search Engine** with a **Real AI Agent** for intelligent document search and Q&A. This hybrid approach provides the best of both worlds: easy setup without Docker and intelligent AI responses.

## Features

- **Local Search Engine**: Local file-based search engine (no Docker required)
- **Real AI Agent**: Intelligent responses using Ollama/LLM
- **HTML Processing**: Automatic text extraction, chunking, and embedding from HTML files
- **Semantic Search**: Vector similarity search for relevant document retrieval
- **Source Citations**: Always provides document references in responses
- **Conversational Interface**: Context-aware chat with your documents

## Prerequisites

1. **Python 3.8+**
2. **Ollama** with a model (e.g., llama2, mistral)

### Installing Ollama

```bash
# Install Ollama from: https://ollama.ai/
# Then pull a model:
ollama pull llama2
```

## Quick Setup

### Automated Setup (Recommended)
```bash
# Complete setup in one command
make setup

# Install Ollama and pull a model
ollama pull llama2

# Process documents and start chatting
make process-docs
make start-agent
```

### Manual Setup
```bash
# Install dependencies
make install

# Create sample documents
make create-samples

# Process and index documents
make process-docs

# Start the AI agent
make start-agent
```

## Usage

### Interactive Chat
```bash
make start-agent
```

This starts an interactive chat where you can ask questions about your documents:
```
You: What is machine learning?
🤖 Agent: Based on the indexed documents, machine learning is a subset of artificial intelligence...

You: Tell me about Python programming
🤖 Agent: According to the documents, Python is a high-level, interpreted programming language...
```

### Demo Mode
```bash
make demo-agent
```

Runs through sample queries to demonstrate the system's capabilities.

### Adding Your Own Documents
```bash
# Add your PDF files to the pdfs/ folder
cp /path/to/your/documents/*.pdf pdfs/

# Re-process documents to include new ones
make process-docs
```

## Available Commands

```bash
make help              # Show all available commands
make setup             # Complete setup (install + samples)
make install           # Install Python dependencies
make create-samples    # Generate sample PDF documents
make process-docs      # Process and index PDF documents
make start-agent       # Start interactive AI agent
make demo-agent        # Demo with sample queries
make check-ollama      # Check Ollama installation
make clean             # Clean up all generated files
make clean-data        # Clean only indexed data
make info              # Show system information
```

## How It Works

1. **Document Processing**: PDFs are extracted, chunked, and embedded using sentence-transformers
2. **Mock Search Engine**: Documents and embeddings are stored in local pickle files
3. **Semantic Search**: Queries are embedded and matched against document chunks
4. **AI Agent**: Ollama generates intelligent responses based on retrieved documents
5. **Source Citations**: Responses include references to source documents

## Configuration

You can modify these settings in the code:

- **PDF_FOLDER**: Path to your PDF documents (default: `./pdfs`)
- **INDEX_NAME**: Search index name (default: `documents`)
- **OLLAMA_MODEL**: Ollama model to use (default: `llama2`)

## Project Structure

```
document reader/
├── requirements.txt                    # Python dependencies
├── README.md                          # This file
├── Makefile                           # Build and run commands
├── create_sample_pdfs.py              # Sample document generator
├── local_search_engine.py             # Local search engine implementation
├── pdf_processor.py                   # PDF processing and indexing
├── test_ai_agent_hybrid.py            # Hybrid AI agent (local search + real AI)
├── documents_mock_data.pkl            # Indexed documents (auto-generated)
└── pdfs/                              # Folder for your PDF documents
    ├── machine_learning_basics.pdf
    ├── python_programming.pdf
    ├── data_science_guide.pdf
    └── web_development.pdf
```

## Troubleshooting

### Common Issues

- **Ollama not found**: Install Ollama from https://ollama.ai/ and run `ollama pull llama2`
- **No documents indexed**: Run `make process-docs` to index your PDFs
- **Python dependencies**: Run `make install` to install required packages
- **Memory issues**: Reduce chunk size if processing large documents

### Reset Everything
```bash
make clean           # Remove all generated files
make setup           # Start fresh
make process-docs    # Re-index documents
```

## Benefits of Hybrid Mode

| Feature | Benefit |
|---------|---------|
| **No Docker** | Easy setup on any system |
| **Real AI** | Intelligent, contextual responses |
| **Fast Performance** | Local file-based storage |
| **Persistent Data** | Documents saved between sessions |
| **Resource Efficient** | Low memory and storage usage |
| **Production Ready** | Real AI agent with professional responses |

## Example Workflow

```bash
# 1. Setup (one time)
make setup
ollama pull llama2

# 2. Add your documents
cp your_documents/*.pdf pdfs/

# 3. Process documents
make process-docs

# 4. Start chatting
make start-agent

# 5. Ask questions about your documents!
```

This hybrid approach gives you the full AI agent experience with the simplicity of local file-based storage - perfect for development, testing, or production use without Docker complexity!