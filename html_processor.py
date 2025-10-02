#!/usr/bin/env python3
"""
HTML Document Processor for Local Search Engine
Processes HTML files and indexes them for semantic search
"""

import os
import re
from pathlib import Path
from typing import List, Dict, Any
import json

from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
from local_search_engine import LocalElasticsearch

def extract_text_from_html(html_content: str) -> str:
    """Extract clean text from HTML content."""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text and clean it up
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    except Exception as e:
        print(f"Error parsing HTML: {e}")
        return ""

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
    """Split text into overlapping chunks."""
    if len(text) <= chunk_size:
        return [text]
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        
        # Try to break at sentence boundary
        if end < len(text):
            # Look for sentence endings
            for i in range(end, max(start + chunk_size - 100, start), -1):
                if text[i] in '.!?':
                    end = i + 1
                    break
        
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        
        start = end - overlap
        
        if start >= len(text):
            break
    
    return chunks

def process_html_file(file_path: Path) -> List[Dict[str, Any]]:
    """Process a single HTML file and return document chunks."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            html_content = file.read()
        
        # Extract text from HTML
        text = extract_text_from_html(html_content)
        
        if not text.strip():
            print(f"  ⚠️  No text content found in {file_path.name}")
            return []
        
        # Create chunks
        chunks = chunk_text(text)
        
        documents = []
        for i, chunk in enumerate(chunks):
            documents.append({
                'text': chunk,
                'file_name': file_path.name,
                'file_path': str(file_path),
                'chunk_index': i,
                'content_type': 'html'
            })
        
        print(f"  Created {len(chunks)} chunks")
        return documents
        
    except Exception as e:
        print(f"  ❌ Error processing {file_path.name}: {e}")
        return []

def process_htmls_and_index():
    """Process all HTML files in the folder and index them to Local Elasticsearch."""
    HTML_FOLDER = "./htmls"
    INDEX_NAME = "documents"
    
    # Initialize Local Elasticsearch client
    es = LocalElasticsearch(["local://localhost"])
    
    print("✅ Connected to Local Elasticsearch successfully!")
    
    # Load embedding model
    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Create index if it doesn't exist
    if not es.indices.exists(index=INDEX_NAME):
        es.indices.create(index=INDEX_NAME)
        print(f"Created new index: {INDEX_NAME}")
    
    # Process HTML files
    html_folder = Path(HTML_FOLDER)
    if not html_folder.exists():
        print(f"❌ HTML folder not found: {HTML_FOLDER}")
        return
    
    html_files = list(html_folder.glob("*.html"))
    if not html_files:
        print(f"❌ No HTML files found in {HTML_FOLDER}")
        return
    
    print(f"Found {len(html_files)} HTML files")
    
    total_documents = 0
    
    for html_file in html_files:
        print(f"Processing: {html_file.name}")
        
        # Process the HTML file
        documents = process_html_file(html_file)
        
        # Index each chunk
        for doc in documents:
            # Generate embedding
            embedding = model.encode(doc['text']).tolist()
            
            # Prepare document for indexing
            doc_body = {
                'text': doc['text'],
                'file_name': doc['file_name'],
                'file_path': doc['file_path'],
                'chunk_index': doc['chunk_index'],
                'content_type': doc['content_type'],
                'embedding': embedding
            }
            
            # Index document
            es.index(index=INDEX_NAME, body=doc_body)
            total_documents += 1
            print(f"📄 Indexed document {total_documents}")
    
    print(f"\nIndexing complete! Total documents indexed: {total_documents}")
    
    # Refresh index
    es.indices.refresh(index=INDEX_NAME)
    print("Index refreshed.")
    
    # Get index statistics
    count = es.count(index=INDEX_NAME)
    print(f"Total documents in index: {count['count']}")
    
    return total_documents

def test_search_functionality():
    """Test the search functionality with sample queries."""
    print("\n🔍 Testing Search Functionality")
    print("=" * 60)
    
    es = LocalElasticsearch(["local://localhost"])
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    test_queries = [
        "machine learning algorithms",
        "web development frameworks",
        "python programming language",
        "data science process",
        "artificial intelligence",
        "database management"
    ]
    
    for query in test_queries:
        print(f"\nSearch results for: '{query}'")
        print("=" * 50)
        
        try:
            # Generate query embedding
            query_embedding = model.encode(query).tolist()
            
            # Search
            search_body = {
                "knn": {
                    "field": "embedding",
                    "query_vector": query_embedding,
                    "k": 3,
                    "num_candidates": 100
                },
                "_source": ["text", "file_name", "file_path", "chunk_index", "content_type"]
            }
            
            response = es.search(index="documents", body=search_body)
            
            if response['hits']['hits']:
                for i, hit in enumerate(response['hits']['hits'], 1):
                    score = hit['_score']
                    file_name = hit['_source']['file_name']
                    chunk_index = hit['_source']['chunk_index']
                    content_type = hit['_source']['content_type']
                    text_preview = hit['_source']['text'][:100] + "..."
                    
                    print(f"\nResult {i} (Score: {score:.4f})")
                    print(f"File: {file_name}")
                    print(f"Chunk: {chunk_index}")
                    print(f"Type: {content_type}")
                    print(f"Text: {text_preview}")
                    print("-" * 30)
            else:
                print("No results found")
                
        except Exception as e:
            print(f"Search error: {e}")

def main():
    """Main function to process HTML files and test search."""
    print("🧪 Testing HTML Processing with Local Elasticsearch")
    print("=" * 60)
    print("This version works without Docker or real Elasticsearch!")
    
    # Process HTML files
    total_docs = process_htmls_and_index()
    
    if total_docs > 0:
        # Test search functionality
        test_search_functionality()
        
        print("\n✅ Local Elasticsearch Test Complete!")
        print("The workflow successfully:")
        print("- Used local Elasticsearch (no Docker required)")
        print("- Extracted text from HTML documents")
        print("- Created text chunks with overlap")
        print("- Generated embeddings for semantic search")
        print("- Indexed documents in local search engine")
        print("- Performed semantic search queries")
        
        # Get final statistics
        es = LocalElasticsearch(["local://localhost"])
        count = es.count(index="documents")
        print(f"\n📊 Index Statistics:")
        print(f"- Total documents: {count['count']}")
        
        # Check file size
        data_file = Path("documents_mock_data.pkl")
        if data_file.exists():
            size = data_file.stat().st_size
            print(f"- Index size: {size} bytes")
        
        print("✅ HTML documents processed and indexed!")
    else:
        print("❌ No documents were processed. Please check your HTML files.")

if __name__ == "__main__":
    main()
