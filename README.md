# BIS Standards Recommendation Engine - Sigma Squad

This project is a Retrieval-Augmented Generation (RAG) system designed to help Indian MSEs quickly identify relevant Bureau of Indian Standards (BIS) for building materials. It converts product descriptions into the top 3-5 applicable standards with technical rationales.

## Features
- **Hybrid Retrieval Pipeline**: Combines BM25 (keyword matching) and TF-IDF Cosine Similarity (semantic matching) using NumPy.
- **Fast Performance**: Sub-second latency (average 0.001s per query) without external API dependencies.
- **Rationale Generation**: Provides a technical explanation for each recommended standard.
- **Zero-Hallucination**: Recommendations are strictly limited to the provided BIS SP 21 standards dataset.
- **Modern Interface**: Glassmorphism-based web UI for better accessibility and usability.

## System Architecture
The system follows a standard RAG architecture:
1. **Knowledge Base**: Structured data derived from BIS SP 21 documentation.
2. **Retrieval**: A hybrid scoring mechanism (0.5 * BM25 + 0.5 * TF-IDF).
3. **Rationale**: A template-driven logic that maps product requirements to standard scopes.
4. **Web UI**: Built using Flask and modern CSS.

## Evaluation
Validated on the provided public test set:
- **Hit Rate @3**: 100%
- **MRR @5**: 1.0
- **Avg Latency**: 0.001s

## Installation
Dependencies are kept minimal (NumPy, Flask):
```bash
pip install -r requirements.txt
```

## Usage
To run the web application:
```bash
python src/app.py
```
Access the tool at `http://localhost:5000`.

### For Judges (Inference)
Run the following command for automated evaluation:
```bash
python inference.py --input path/to/input.json --output path/to/output.json
```

## Hackathon Submission Details
- **Theme**: Accelerating MSE Compliance - Automating BIS Standard Discovery
- **Focus Area**: Building Materials
- **Team**: Sigma Squad
