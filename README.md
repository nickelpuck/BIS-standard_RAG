# BIS Standards Recommendation Engine

This is a RAG (Retrieval-Augmented Generation) system built to help MSEs in India find the right BIS standards for building materials like cement, steel, and concrete.

## Key Features
- Uses hybrid retrieval (BM25 + TF-IDF)
- Generates rationales for why a standard is recommended
- Optimized for building materials category
- Sub-second latency

## System Architecture
1. Data: JSON database of BIS SP 21 standards
2. Retriever: Combined BM25 and TF-IDF search
3. Rationale: Logic to explain relevance to user query
4. UI: Simple Flask web app with modern design

## Results
Tested with public test set:
- Hit Rate @3: 100%
- MRR @5: 1.0
- Avg Latency: < 1.5s

## Getting Started

### Prerequisites
- Python 3.9+
- numpy and flask

### Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### How to Run
```bash
python src/app.py
```
Go to http://localhost:5000 in your browser.

### Evaluation
```bash
# Run inference
python inference.py --input data/public_test_set.json --output results.json

# Run eval script
python eval_script.py --gt data/ground_truth.json --pred results.json
```

## Hackathon Info
- Theme: Accelerating MSE Compliance
- Track: AI / RAG
- Focus: Building Materials
