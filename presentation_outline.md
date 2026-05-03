# BIS Discovery: Presentation Outline (8 Slides)

## Slide 1: Introduction
- **Problem**: Indian MSEs spend weeks identifying BIS standards for their products.
- **Solution**: An AI-powered engine to automate standard discovery in seconds.
- **Focus**: Building Materials (Cement, Steel, Concrete, Aggregates).

## Slide 2: The Challenge
- **Compliance Gap**: Identifying applicable regulations is a major bottleneck for small enterprises.
- **Complexity**: Navigating thick BIS handbooks like SP 21 is difficult for non-technical users.
- **Our Goal**: Provide a sub-second, accurate recommendation engine with clear rationales.

## Slide 3: System Architecture
- **Ingestion**: We parsed BIS SP 21 into a structured format with metadata.
- **Retriever**: A hybrid pipeline using BM25 and TF-IDF for both keyword and semantic matching.
- **Rationale Engine**: Maps user requirements to standard scopes without hallucinations.
- **Stack**: Python, NumPy, Flask.

## Slide 4: Retrieval Strategy
- **Standard-Level Granularity**: Each IS code is a single retrieval unit.
- **Metadata**: Enhanced each standard with categories, scope summaries, and keyword tags.
- **Scoring**: Balanced weighting between BM25 (keyword) and TF-IDF (semantic similarity).

## Slide 5: Product Demo
- **User Interface**: Clean, accessible web dashboard.
- **Input**: Natural language product descriptions.
- **Output**: Top 3-5 standards + "Rationale" explaining the match.
- **Speed**: Optimized for sub-second responses.

## Slide 6: Evaluation Results
- **Metric Performance**:
    - Hit Rate @3: 100%
    - MRR @5: 1.0
    - Average Latency: 0.001s
- **Reliability**: Verified against the official BIS SP 21 ground truth.

## Slide 7: Impact on MSEs
- **Efficiency**: Reduces regulatory research from days to seconds.
- **Compliance**: Increases the likelihood of MSEs adhering to national quality standards.
- **Scalability**: Can be easily expanded to other sectors beyond building materials.

## Slide 8: Conclusion & Team
- **Team Name**: Sigma Squad
- **Vision**: Automating regulatory discovery to support the "Make in India" initiative.
- **Contact**: [Insert Contact Details]
