#!/usr/bin/env python3
"""
Create sample HTML files for testing the document navigator
"""

import os
from pathlib import Path

def create_html_content(title, content, topic):
    """Create HTML content with proper structure."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; }}
        h1 {{ color: #333; border-bottom: 2px solid #007acc; }}
        h2 {{ color: #555; margin-top: 30px; }}
        p {{ margin-bottom: 15px; }}
        .highlight {{ background-color: #f0f8ff; padding: 10px; border-left: 4px solid #007acc; }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    
    <div class="highlight">
        <p><strong>Topic:</strong> {topic}</p>
    </div>
    
    {content}
    
    <footer>
        <hr>
        <p><em>This is a sample HTML document for testing the document navigator system.</em></p>
    </footer>
</body>
</html>"""

def create_sample_htmls():
    """Create sample HTML files with diverse content."""
    
    # Create htmls directory
    htmls_dir = Path("htmls")
    htmls_dir.mkdir(exist_ok=True)
    
    # Sample HTML content
    html_contents = [
        {
            "filename": "machine_learning_basics.html",
            "title": "Machine Learning Fundamentals",
            "topic": "Artificial Intelligence & Machine Learning",
            "content": """
            <h2>Introduction to Machine Learning</h2>
            <p>Machine Learning is a subset of artificial intelligence that focuses on algorithms that can learn and improve from experience without being explicitly programmed. There are three main types of machine learning:</p>
            
            <h3>Supervised Learning</h3>
            <p>Supervised learning uses labeled training data to learn a mapping function from inputs to outputs. Common algorithms include linear regression, decision trees, and neural networks.</p>
            
            <h3>Unsupervised Learning</h3>
            <p>Unsupervised learning finds hidden patterns in data without labeled examples. Techniques include clustering, dimensionality reduction, and association rules.</p>
            
            <h3>Reinforcement Learning</h3>
            <p>Reinforcement learning involves an agent learning to make decisions by taking actions in an environment to maximize cumulative reward.</p>
            
            <h2>Key Concepts</h2>
            <p><strong>Features:</strong> Input variables used to make predictions.</p>
            <p><strong>Training:</strong> The process of teaching a model using data.</p>
            <p><strong>Validation:</strong> Testing the model on unseen data to evaluate performance.</p>
            <p><strong>Overfitting:</strong> When a model performs well on training data but poorly on new data.</p>
            
            <h2>Popular Algorithms</h2>
            <ul>
                <li>Linear Regression</li>
                <li>Logistic Regression</li>
                <li>Random Forest</li>
                <li>Support Vector Machines</li>
                <li>Neural Networks</li>
                <li>K-Means Clustering</li>
            </ul>
            """
        },
        {
            "filename": "python_programming.html",
            "title": "Python Programming Guide",
            "topic": "Programming & Software Development",
            "content": """
            <h2>Introduction to Python</h2>
            <p>Python is a high-level, interpreted programming language known for its simplicity and readability. It was created by Guido van Rossum and first released in 1991. Python's design philosophy emphasizes code readability and simplicity.</p>
            
            <h3>Key Features</h3>
            <ul>
                <li><strong>Simple Syntax:</strong> Easy to read and write</li>
                <li><strong>Interpreted:</strong> No compilation step required</li>
                <li><strong>Cross-platform:</strong> Runs on Windows, macOS, Linux</li>
                <li><strong>Large Standard Library:</strong> Rich set of built-in modules</li>
                <li><strong>Dynamic Typing:</strong> Variables don't need type declarations</li>
            </ul>
            
            <h2>Data Types</h2>
            <p>Python supports various data types including integers, floats, strings, lists, tuples, dictionaries, and sets.</p>
            
            <h3>Example Code</h3>
            <pre><code>
# Variables and data types
name = "Alice"
age = 30
height = 5.6
is_student = True

# Lists and dictionaries
fruits = ["apple", "banana", "orange"]
person = {"name": "Bob", "age": 25}

# Functions
def greet(name):
    return f"Hello, {name}!"
            </code></pre>
            
            <h2>Popular Libraries</h2>
            <ul>
                <li><strong>NumPy:</strong> Numerical computing</li>
                <li><strong>Pandas:</strong> Data manipulation and analysis</li>
                <li><strong>Matplotlib:</strong> Data visualization</li>
                <li><strong>Django:</strong> Web development framework</li>
                <li><strong>Flask:</strong> Lightweight web framework</li>
            </ul>
            """
        },
        {
            "filename": "web_development.html",
            "title": "Web Development Fundamentals",
            "topic": "Web Development & Design",
            "content": """
            <h2>Introduction to Web Development</h2>
            <p>Web development is the process of building and maintaining websites and web applications. It encompasses both the visual aspects (frontend) and server-side logic (backend) of web applications.</p>
            
            <h3>Frontend Development</h3>
            <p>Frontend development focuses on the user interface and user experience. Key technologies include:</p>
            <ul>
                <li><strong>HTML:</strong> Structure and content</li>
                <li><strong>CSS:</strong> Styling and layout</li>
                <li><strong>JavaScript:</strong> Interactivity and dynamic behavior</li>
                <li><strong>React:</strong> JavaScript library for building UIs</li>
                <li><strong>Vue.js:</strong> Progressive JavaScript framework</li>
            </ul>
            
            <h3>Backend Development</h3>
            <p>Backend development handles server-side logic, databases, and APIs. Common technologies include:</p>
            <ul>
                <li><strong>Node.js:</strong> JavaScript runtime for server-side development</li>
                <li><strong>Python:</strong> With frameworks like Django and Flask</li>
                <li><strong>PHP:</strong> Server-side scripting language</li>
                <li><strong>Java:</strong> Enterprise-level applications</li>
                <li><strong>C#:</strong> Microsoft's web development platform</li>
            </ul>
            
            <h2>Full-Stack Development</h2>
            <p>Full-stack developers work on both frontend and backend components. They understand the complete web development process from database design to user interface implementation.</p>
            
            <h3>Modern Web Development Tools</h3>
            <ul>
                <li><strong>Git:</strong> Version control system</li>
                <li><strong>Docker:</strong> Containerization platform</li>
                <li><strong>Webpack:</strong> Module bundler</li>
                <li><strong>Babel:</strong> JavaScript compiler</li>
                <li><strong>ESLint:</strong> Code linting tool</li>
            </ul>
            
            <h2>Best Practices</h2>
            <ul>
                <li>Responsive design for mobile compatibility</li>
                <li>Performance optimization</li>
                <li>Security considerations</li>
                <li>SEO optimization</li>
                <li>Accessibility standards</li>
            </ul>
            """
        },
        {
            "filename": "data_science_guide.html",
            "title": "Introduction to Data Science",
            "topic": "Data Science & Analytics",
            "content": """
            <h2>What is Data Science?</h2>
            <p>Data science is an interdisciplinary field that uses scientific methods, processes, algorithms, and systems to extract knowledge and insights from data. It combines statistics, computer science, and domain expertise to solve complex problems.</p>
            
            <h3>The Data Science Process</h3>
            <ol>
                <li><strong>Problem Definition:</strong> Understanding the business problem</li>
                <li><strong>Data Collection:</strong> Gathering relevant data from various sources</li>
                <li><strong>Data Cleaning:</strong> Handling missing values and inconsistencies</li>
                <li><strong>Exploratory Data Analysis:</strong> Understanding data patterns and relationships</li>
                <li><strong>Feature Engineering:</strong> Creating new variables from existing data</li>
                <li><strong>Model Building:</strong> Applying machine learning algorithms</li>
                <li><strong>Model Evaluation:</strong> Testing and validating model performance</li>
                <li><strong>Deployment:</strong> Implementing the solution in production</li>
            </ol>
            
            <h2>Key Skills for Data Scientists</h2>
            <ul>
                <li><strong>Programming:</strong> Python, R, SQL</li>
                <li><strong>Statistics:</strong> Probability, hypothesis testing, regression</li>
                <li><strong>Machine Learning:</strong> Supervised and unsupervised algorithms</li>
                <li><strong>Data Visualization:</strong> Matplotlib, Seaborn, Tableau</li>
                <li><strong>Database Management:</strong> SQL, NoSQL databases</li>
                <li><strong>Domain Knowledge:</strong> Understanding the business context</li>
            </ul>
            
            <h3>Common Data Science Tools</h3>
            <ul>
                <li><strong>Python Libraries:</strong> Pandas, NumPy, Scikit-learn</li>
                <li><strong>R Packages:</strong> dplyr, ggplot2, caret</li>
                <li><strong>Jupyter Notebooks:</strong> Interactive development environment</li>
                <li><strong>Cloud Platforms:</strong> AWS, Google Cloud, Azure</li>
                <li><strong>Big Data Tools:</strong> Hadoop, Spark, Kafka</li>
            </ul>
            
            <h2>Applications of Data Science</h2>
            <p>Data science is applied across various industries including healthcare, finance, e-commerce, marketing, and technology. Common applications include predictive modeling, recommendation systems, fraud detection, and customer segmentation.</p>
            """
        }
    ]
    
    print("🌐 Creating sample HTML files...")
    
    for content_info in html_contents:
        filename = content_info["filename"]
        title = content_info["title"]
        topic = content_info["topic"]
        content = content_info["content"]
        
        # Create HTML content
        html_content = create_html_content(title, content, topic)
        
        # Write to file
        file_path = htmls_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Created: {filename}")
    
    print(f"\n🎉 Created {len(html_contents)} sample HTML files in '{htmls_dir}' directory!")
    print("\nSample files created:")
    for content_info in html_contents:
        print(f"  📄 {content_info['filename']} - {content_info['topic']}")

if __name__ == "__main__":
    create_sample_htmls()
