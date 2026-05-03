from flask import Flask, render_template, request, jsonify
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '.'))
from rag_engine import BISRAGEngine

app = Flask(__name__, template_folder='../templates', static_folder='../static')

# Initialize RAG engine
# Use data_path relative to project root
engine = BISRAGEngine(data_path=os.path.join(os.path.dirname(__file__), '../data/bis_standards.json'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    query = data.get('query', '')
    if not query:
        return jsonify({"error": "Query is required"}), 400
    
    recommendations, latency = engine.get_recommendations(query)
    return jsonify({
        "recommendations": recommendations,
        "latency": f"{latency:.2f}s"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
