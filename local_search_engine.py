#!/usr/bin/env python3
"""
Local Search Engine for Document Navigator
This provides a local file-based search engine as an alternative to Elasticsearch.
"""

import os
import json
import pickle
from pathlib import Path
from typing import List, Dict, Any, Optional
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class LocalSearchEngine:
    """Local search engine that stores documents and performs semantic search locally."""
    
    def __init__(self, index_name: str = "documents"):
        self.index_name = index_name
        self.documents = []
        self.embeddings = []
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.data_file = f"{index_name}_mock_data.pkl"
        self.load_data()
    
    def load_data(self):
        """Load existing data if available."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'rb') as f:
                    data = pickle.load(f)
                    self.documents = data.get('documents', [])
                    self.embeddings = data.get('embeddings', [])
                print(f"✅ Loaded {len(self.documents)} documents from {self.data_file}")
            except Exception as e:
                print(f"⚠️  Could not load existing data: {e}")
                self.documents = []
                self.embeddings = []
    
    def save_data(self):
        """Save data to disk."""
        try:
            data = {
                'documents': self.documents,
                'embeddings': self.embeddings
            }
            with open(self.data_file, 'wb') as f:
                pickle.dump(data, f)
            print(f"💾 Saved {len(self.documents)} documents to {self.data_file}")
        except Exception as e:
            print(f"❌ Could not save data: {e}")
    
    def ping(self):
        """Mock ping method."""
        return True
    
    def indices(self):
        """Mock indices interface."""
        return self
    
    def exists(self, index=None):
        """Check if index exists."""
        return len(self.documents) > 0
    
    def delete(self, index=None):
        """Delete all documents."""
        self.documents = []
        self.embeddings = []
        if os.path.exists(self.data_file):
            os.remove(self.data_file)
        print(f"🗑️  Deleted all documents from local index: {self.index_name}")
    
    def create(self, index=None, body=None):
        """Create index."""
        print(f"📝 Created local index: {self.index_name}")
    
    def refresh(self, index=None):
        """Refresh index."""
        self.save_data()
        print(f"🔄 Refreshed local index: {self.index_name}")
    
    def count(self, index=None):
        """Get document count."""
        return {"count": len(self.documents)}
    
    def index(self, index=None, body=None):
        """Index a document."""
        if body is None:
            return
        
        # Generate embedding for the document text
        text = body.get('text', '')
        embedding = self.model.encode(text).tolist()
        
        # Store document and embedding
        doc_id = len(self.documents) + 1
        self.documents.append(body)
        self.embeddings.append(embedding)
        
        print(f"📄 Indexed document {doc_id} to local index {self.index_name}")
    
    def search(self, index=None, body=None):
        """Search documents using semantic similarity."""
        if not self.documents:
            return {
                "hits": {
                    "total": {"value": 0},
                    "hits": []
                }
            }
        
        # Extract query vector from search body
        query_vector = None
        k = 5
        
        if body and 'knn' in body:
            query_vector = body['knn'].get('query_vector', [])
            k = body['knn'].get('k', 5)
        
        if not query_vector:
            # If no vector search, return all documents
            hits = []
            for i, doc in enumerate(self.documents):
                hits.append({
                    "_score": 1.0,
                    "_source": doc
                })
            return {
                "hits": {
                    "total": {"value": len(self.documents)},
                    "hits": hits[:k]
                }
            }
        
        # Convert embeddings to numpy array for similarity calculation
        embeddings_array = np.array(self.embeddings)
        query_array = np.array(query_vector).reshape(1, -1)
        
        # Calculate cosine similarities
        similarities = cosine_similarity(query_array, embeddings_array)[0]
        
        # Get top k results
        top_indices = np.argsort(similarities)[::-1][:k]
        
        hits = []
        for idx in top_indices:
            hits.append({
                "_score": float(similarities[idx]),
                "_source": self.documents[idx]
            })
        
        return {
            "hits": {
                "total": {"value": len(self.documents)},
                "hits": hits
            }
        }
    
    def stats(self, index=None):
        """Get index statistics."""
        return {
            "indices": {
                self.index_name: {
                    "total": {
                        "docs": {
                            "count": len(self.documents)
                        },
                        "store": {
                            "size_in_bytes": len(pickle.dumps(self.documents))
                        }
                    }
                }
            }
        }

class LocalElasticsearch:
    """Local Elasticsearch client that uses the LocalSearchEngine."""
    
    def __init__(self, hosts):
        self.hosts = hosts
        self.engine = LocalSearchEngine()
    
    def ping(self):
        return True
    
    @property
    def indices(self):
        """Return the indices interface."""
        return self.engine
    
    def index(self, index=None, body=None):
        return self.engine.index(index=index, body=body)
    
    def search(self, index=None, body=None):
        return self.engine.search(index=index, body=body)
    
    def count(self, index=None):
        return self.engine.count(index=index)

def test_local_search():
    """Test the local search engine."""
    print("🧪 Testing Local Search Engine")
    print("=" * 40)
    
    # Initialize local engine
    local_es = LocalElasticsearch(["local://localhost"])
    
    print("✅ Local Elasticsearch initialized")
    
    # Test indexing
    test_doc = {
        "text": "This is a test document about machine learning algorithms.",
        "file_name": "test.pdf",
        "chunk_index": 0
    }
    
    local_es.index(index="documents", body=test_doc)
    print("✅ Document indexed")
    
    # Test search
    model = SentenceTransformer('all-MiniLM-L6-v2')
    query = "machine learning"
    query_vector = model.encode(query).tolist()
    
    search_body = {
        "knn": {
            "field": "embedding",
            "query_vector": query_vector,
            "k": 3
        }
    }
    
    results = local_es.search(index="documents", body=search_body)
    print(f"✅ Search successful! Found {len(results['hits']['hits'])} results")
    
    # Clean up
    local_es.engine.delete()
    print("✅ Test complete")

if __name__ == "__main__":
    test_local_search()
