import argparse
import json
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from rag_engine import BISRAGEngine

def main():
    parser = argparse.ArgumentParser(description='BIS Standards Recommendation Inference')
    parser.add_argument('--input', type=str, required=True, help='Path to input JSON file')
    parser.add_argument('--output', type=str, required=True, help='Path to output JSON file')
    args = parser.parse_args()

    # Initialize Engine
    # Note: For the actual competition, ensure the model and data are accessible
    engine = BISRAGEngine(data_path='data/bis_standards.json')

    with open(args.input, 'r') as f:
        queries = json.load(f)

    results = []
    for item in queries:
        query_text = item.get('query', '')
        query_id = item.get('id', 'unknown')
        
        recs, latency = engine.get_recommendations(query_text, top_k=5)
        
        # Format as per required schema
        results.append({
            "id": query_id,
            "retrieved_standards": [r["id"] for r in recs],
            "latency_seconds": latency
        })

    with open(args.output, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"Inference completed. Results saved to {args.output}")

if __name__ == "__main__":
    main()
