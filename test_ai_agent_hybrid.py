#!/usr/bin/env python3
"""
Hybrid AI Agent: Mock Elasticsearch + Real AI Agent
This combines the mock search engine with real LangChain AI agent for intelligent responses.
"""

import os
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
from local_search_engine import LocalElasticsearch

# Try to import LangChain components
try:
    from langchain.llms import Ollama
    from langchain.schema import HumanMessage, AIMessage, SystemMessage
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("⚠️  LangChain not available. Install with: pip3 install langchain langchain-community")

class DocumentNavigatorAgentHybrid:
    def __init__(self, es_client, embedding_model, llm=None, index_name="documents"):
        self.es = es_client
        self.model = embedding_model
        self.llm = llm
        self.index_name = index_name
        self.conversation_history = []
    
    def search_documents(self, query: str, size: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant documents using semantic similarity."""
        try:
            # Generate query embedding
            query_embedding = self.model.encode(query).tolist()
            
            # Search using dense vector
            search_body = {
                "knn": {
                    "field": "embedding",
                    "query_vector": query_embedding,
                    "k": size,
                    "num_candidates": 100
                },
                "_source": ["text", "file_name", "file_path", "chunk_index", "content_type"]
            }
            
            response = self.es.search(index=self.index_name, body=search_body)
            
            results = []
            for hit in response['hits']['hits']:
                results.append({
                    'score': hit['_score'],
                    'text': hit['_source']['text'],
                    'file_name': hit['_source']['file_name'],
                    'file_path': hit['_source']['file_path'],
                    'chunk_index': hit['_source']['chunk_index'],
                    'content_type': hit['_source'].get('content_type', 'unknown')
                })
            
            return results
        except Exception as e:
            print(f"Search error: {str(e)}")
            return []
    
    def should_ask_clarification(self, query: str, search_results: List[Dict]) -> bool:
        """Determine if we should ask for clarification."""
        # Check if query is too short or vague
        if len(query.split()) < 3:
            return True
        
        # Check if search results are poor (low scores)
        if search_results and all(result['score'] < 0.7 for result in search_results):
            return True
        
        # Check for common vague terms
        vague_terms = ['help', 'information', 'about', 'what', 'how', 'tell me']
        if any(term in query.lower() for term in vague_terms) and len(query.split()) < 5:
            return True
        
        return False
    
    def generate_response_with_llm(self, query: str, search_results: List[Dict]) -> str:
        """Generate a response using the real LLM."""
        if not self.llm:
            return "LLM not available. Please install Ollama and pull a model."
        
        # Prepare context from search results
        context = ""
        sources = []
        
        if search_results:
            context = "Relevant document excerpts:\n\n"
            for i, result in enumerate(search_results[:3]):  # Use top 3 results
                content_type = result.get('content_type', 'document')
                context += f"Source {i+1} (from {result['file_name']}, chunk {result['chunk_index']}, type: {content_type}):\n"
                context += f"{result['text'][:500]}...\n\n"
                sources.append(f"{result['file_name']} (chunk {result['chunk_index']})")
        
        # Prepare conversation history
        history_context = ""
        if self.conversation_history:
            history_context = "Previous conversation:\n"
            for msg in self.conversation_history[-4:]:  # Last 4 messages
                history_context += f"{msg}\n"
        
        # Create the prompt
        system_prompt = """You are a helpful document navigator AI assistant. Your role is to:

1. Help users find relevant information from a document database
2. Ask clarifying questions when the user's query is vague or ambiguous
3. Provide comprehensive answers based on the retrieved documents
4. Always cite your sources with document names and relevant context

Guidelines:
- If a user asks a vague question, ask for clarification about what specific information they need
- When you have relevant documents, synthesize the information and provide a clear answer
- Always include source citations in your response
- If no relevant documents are found, suggest alternative search terms or ask for more specific information
- Be conversational and helpful in your responses"""

        prompt = f"""{system_prompt}

{history_context}

User Query: {query}

{context}

Instructions:
- If the query seems vague or unclear, ask clarifying questions
- If you have relevant documents, provide a comprehensive answer with source citations
- Be helpful and conversational
- Cite sources using the format: [Source: filename.html, chunk X]"""

        try:
            response = self.llm(prompt)
            return response
        except Exception as e:
            return f"I apologize, but I encountered an error while generating a response: {str(e)}"
    
    def chat(self, user_input: str) -> str:
        """Main chat interface."""
        print(f"\n🔍 Searching for: '{user_input}'")
        
        # Search for relevant documents
        search_results = self.search_documents(user_input)
        
        if search_results:
            print(f"📚 Found {len(search_results)} relevant documents")
            for i, result in enumerate(search_results[:3]):
                print(f"   {i+1}. {result['file_name']} (score: {result['score']:.3f})")
        
        # Generate response using real LLM
        response = self.generate_response_with_llm(user_input, search_results)
        
        # Add to conversation history
        self.conversation_history.append(f"User: {user_input}")
        self.conversation_history.append(f"Assistant: {response}")
        
        # Keep only last 10 messages
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]
        
        return response

def interactive_chat():
    """Interactive chat interface for the hybrid agent."""
    print("🤖 Document Navigator Hybrid AI Agent")
    print("=" * 50)
    print("Mock Elasticsearch + Real AI Agent")
    print("Ask me anything about your documents! Type 'quit' to exit.")
    print()
    
    # Initialize components
    INDEX_NAME = "documents"
    
    try:
        # Initialize Mock Elasticsearch client
        es = LocalElasticsearch(["local://localhost"])
        
        if not es.engine.exists():
            print("❌ No documents found in mock index!")
            print("Please run: make process-docs-mock")
            return
        
        print("✅ Connected to Mock Elasticsearch")
        
        # Initialize sentence transformer
        print("Loading embedding model...")
        model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize LLM
        llm = None
        if LANGCHAIN_AVAILABLE:
            try:
                # Try to use Ollama
                llm = Ollama(model="llama3.1:8b")
                print("✅ Connected to Ollama (llama3.1:8b)")
            except Exception as e:
                print(f"⚠️  Ollama not available: {e}")
                print("Install Ollama and run: ollama pull llama3.1:8b")
                print("Continuing with mock responses...")
        else:
            print("⚠️  LangChain not available. Install with: pip3 install langchain")
        
        # Initialize agent
        agent = DocumentNavigatorAgentHybrid(es, model, llm, INDEX_NAME)
        
        print("✅ Agent initialized successfully!")
        print()
        
        # Interactive chat loop
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("🤖 Agent: ", end="")
                response = agent.chat(user_input)
                print(response)
                print()
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                print()

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("Make sure you have run the document indexing first:")
        print("make process-docs-mock")

def demo_queries():
    """Run demo queries with the hybrid agent."""
    print("🤖 Document Navigator Hybrid AI Agent Demo")
    print("=" * 60)
    print("Mock Elasticsearch + Real AI Agent")
    print()
    
    # Initialize components
    INDEX_NAME = "documents"
    
    try:
        # Initialize Mock Elasticsearch client
        es = LocalElasticsearch(["local://localhost"])
        
        if not es.engine.exists():
            print("❌ No documents found in mock index!")
            print("Please run: make process-docs-mock")
            return
        
        print("✅ Connected to Mock Elasticsearch")
        
        # Initialize sentence transformer
        print("Loading embedding model...")
        model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Initialize LLM
        llm = None
        if LANGCHAIN_AVAILABLE:
            try:
                llm = Ollama(model="llama3.1:8b")
                print("✅ Connected to Ollama (llama3.1:8b)")
            except Exception as e:
                print(f"⚠️  Ollama not available: {e}")
                print("Using mock responses instead...")
        else:
            print("⚠️  LangChain not available. Using mock responses...")
        
        # Initialize agent
        agent = DocumentNavigatorAgentHybrid(es, model, llm, INDEX_NAME)
        
        print("✅ Agent initialized successfully!")
        print()
        
        # Demo queries
        demo_queries = [
            "What is machine learning?",
            "Tell me about Python programming",
            "How does data science work?",
            "What are web development frameworks?"
        ]
        
        print("🎬 Running Demo Queries")
        print("-" * 30)
        
        for i, query in enumerate(demo_queries, 1):
            print(f"\n{i}. Query: {query}")
            print("🤖 Agent Response:")
            response = agent.chat(query)
            print(response)
            print("-" * 50)
        
        print("\n🎉 Demo Complete!")
        print("This hybrid system combines:")
        print("- Mock Elasticsearch for easy document storage")
        print("- Real AI agent for intelligent responses")
        print("- Semantic search for relevant document retrieval")
        print("- Source citations and conversation context")

    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_queries()
    else:
        interactive_chat()
