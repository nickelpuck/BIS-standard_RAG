# BIS Discovery Presentation Outline

## Slide 1: Problem Statement
- Indian MSEs spend too much time finding BIS standards.
- Documentation is complex and hard to navigate manually.
- Goal: Use AI (RAG) to find building material standards in seconds.

## Slide 2: Solution Overview
- BIS Discovery Engine: Tool for quick standard lookup.
- Converts product descriptions into top relevant IS codes.
- Includes rationales for better understanding.

## Slide 3: System Architecture
- Data source: BIS SP 21 (Building Materials).
- Retrieval: Hybrid search (BM25 + TF-IDF Cosine Similarity).
- Rationale: Template-based logic to avoid hallucinations.
- Stack: Python, NumPy, Flask.

## Slide 4: Retrieval Strategy
- Chunking: Individual standard level metadata.
- Tagging: Category, scope, and keywords for each standard.
- Scoring: Weighted combination of keyword and semantic matching.

## Slide 5: Demo
- Minimal UI with glassmorphism design.
- Fast sub-second response times.
- Clear rationale for each recommendation.

## Slide 6: Results
- Hit Rate @3: 100% on public set.
- MRR @5: 1.0 on public set.
- Latency: ~0.001s per query.

## Slide 7: Impact
- Reduces compliance time from weeks to seconds.
- Increases confidence in standard selection for small businesses.
- Makes technical documentation accessible.

## Slide 8: Team
- Team Name: Sigma Squad
- Goal: Automating compliance for "Make in India".
