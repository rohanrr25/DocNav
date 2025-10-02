# Document Navigator - Hybrid Mode (Mock Elasticsearch + Real AI Agent)
# Simplified Makefile for PDF database setup and real AI agent with mock search engine

.PHONY: help install setup clean create-samples process-docs start-agent demo-agent check-ollama clean-data

# Default target
help: ## Show this help message
	@echo "Document Navigator - Hybrid Mode Commands:"
	@echo "=========================================="
	@echo "Mock Elasticsearch + Real AI Agent"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Installation and Setup
install: ## Install Python dependencies
	@echo "📦 Installing Python dependencies..."
	pip3 install -r requirements.txt

setup: ## Complete setup (install dependencies, create directories, generate samples)
	@echo "🚀 Setting up Document Navigator (Hybrid Mode)..."
	@$(MAKE) install
	@$(MAKE) create-samples
	@echo "✅ Setup complete!"
	@echo "Next steps:"
	@echo "1. Install Ollama: https://ollama.ai/"
	@echo "2. Run: ollama pull llama2"
	@echo "3. Run: make process-docs"
	@echo "4. Run: make start-agent"

# Directory setup
dirs: ## Create necessary directories
	@echo "📁 Creating directories..."
	@mkdir -p htmls
	@echo "✅ Directories created"

# Sample Documents
create-samples: dirs ## Generate sample HTML documents for testing
	@echo "📄 Creating sample HTML documents..."
	python3 create_sample_htmls.py
	@echo "✅ Sample HTML files created in htmls/ directory"

# Document Processing
process-docs: ## Process HTML files and index them with local search engine
	@echo "📚 Processing HTML documents and indexing..."
	python3 html_processor.py
	@echo "✅ Documents processed and indexed!"

# AI Agent
check-ollama: ## Check if Ollama is installed and running
	@echo "🤖 Checking Ollama installation..."
	@if command -v ollama >/dev/null 2>&1; then \
		echo "✅ Ollama is installed"; \
		echo "Available models:"; \
		ollama list | head -5; \
	else \
		echo "❌ Ollama is not installed. Please install from https://ollama.ai/"; \
		echo "   Then run: ollama pull llama2"; \
	fi

start-agent: ## Start the hybrid AI agent (interactive chat)
	@echo "🤖 Starting Hybrid AI Agent..."
	@echo "⚠️  Make sure you have:"
	@echo "   1. Documents indexed (make process-docs)"
	@echo "   2. Ollama installed with a model (make check-ollama)"
	@echo ""
	@read -p "Press Enter to continue..." dummy
	python3 test_ai_agent_hybrid.py

demo-agent: ## Demo the hybrid agent with sample queries
	@echo "🤖 Running Hybrid AI Agent Demo..."
	python3 test_ai_agent_hybrid.py demo

# Testing and Validation
test-local-search: ## Test the local search engine
	@echo "🧪 Testing Local Search Engine..."
	python3 local_search_engine.py

# Cleanup
clean: ## Clean up generated files and data
	@echo "🧹 Cleaning up..."
	@rm -f pdfs/*.pdf
	@rm -f documents_mock_data.pkl
	@echo "✅ Cleanup complete"

clean-data: ## Clean only the indexed data (keep PDFs)
	@echo "🧹 Cleaning indexed data..."
	@rm -f documents_mock_data.pkl
	@echo "✅ Data cleaned. Run 'make process-docs' to re-index."

# Information
info: ## Show system information
	@echo "📊 Document Navigator System Info (Hybrid Mode)"
	@echo "=============================================="
	@echo "Python version: $$(python3 --version)"
	@echo "Mock data:"
	@if [ -f documents_mock_data.pkl ]; then \
		echo "  ✅ Documents indexed"; \
		python3 -c "from mock_search_engine import MockSearchEngine; engine = MockSearchEngine(); print(f'  📄 {len(engine.documents)} documents stored');" 2>/dev/null || echo "  📄 Data file exists"; \
	else \
		echo "  ❌ No documents indexed"; \
	fi
	@echo ""
	@echo "Sample documents:"
	@ls -la pdfs/ 2>/dev/null || echo "No PDFs found"
	@echo ""
	@$(MAKE) check-ollama

# Quick start for new users
quickstart: ## Quick start guide for hybrid mode
	@echo "🚀 Document Navigator Quick Start (Hybrid Mode)"
	@echo "==============================================="
	@echo "1. Run: make setup"
	@echo "2. Install Ollama: https://ollama.ai/"
	@echo "3. Run: ollama pull llama2"
	@echo "4. Run: make process-docs"
	@echo "5. Run: make start-agent"
	@echo ""
	@echo "For more commands, run: make help"