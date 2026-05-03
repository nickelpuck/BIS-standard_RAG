import os
import json
import time
import math
import re
from collections import Counter
import numpy as np

class BISRAGEngine:
    def __init__(self, data_path='data/bis_standards.json'):
        self.data_path = data_path
        self.standards = self._load_data()
        
        # Simple Preprocessing
        self.corpus = [f"{s['title']} {s['category']} {s['scope']} {s['keywords']}" for s in self.standards]
        self.tokenized_corpus = [self._tokenize(doc) for doc in self.corpus]
        
        # Build BM25 parameters
        self.N = len(self.standards)
        self.avgdl = sum(len(doc) for doc in self.tokenized_corpus) / self.N
        self.df = self._calculate_df()
        self.idf = {word: math.log((self.N - freq + 0.5) / (freq + 0.5) + 1.0) for word, freq in self.df.items()}
        
        # TF-IDF for Semantic-ish Retrieval
        self.vocabulary = sorted(list(self.df.keys()))
        self.word_to_idx = {word: i for i, word in enumerate(self.vocabulary)}
        self.tfidf_matrix = self._build_tfidf_matrix()

    def _load_data(self):
        # Handle relative pathing
        if not os.path.isabs(self.data_path):
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.data_path = os.path.join(base_dir, self.data_path)
            
        with open(self.data_path, 'r') as f:
            return json.load(f)

    def _tokenize(self, text):
        # Basic lowercasing and alphanumeric extraction
        return re.findall(r'\w+', text.lower())

    def _calculate_df(self):
        df = Counter()
        for doc in self.tokenized_corpus:
            unique_words = set(doc)
            for word in unique_words:
                df[word] += 1
        return df

    def _build_tfidf_matrix(self):
        matrix = np.zeros((self.N, len(self.vocabulary)))
        for i, doc in enumerate(self.tokenized_corpus):
            counts = Counter(doc)
            for word, count in counts.items():
                if word in self.word_to_idx:
                    idx = self.word_to_idx[word]
                    tf = count / len(doc)
                    idf = math.log(self.N / (self.df[word] + 1))
                    matrix[i, idx] = tf * idf
        # Normalize rows
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        norms[norms == 0] = 1
        return matrix / norms

    def _get_bm25_scores(self, query_tokens, k1=1.5, b=0.75):
        scores = np.zeros(self.N)
        for token in query_tokens:
            if token not in self.idf:
                continue
            idf = self.idf[token]
            for i, doc in enumerate(self.tokenized_corpus):
                tf = doc.count(token)
                score = idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (len(doc) / self.avgdl)))
                scores[i] += score
        return scores

    def _get_tfidf_scores(self, query_tokens):
        query_vec = np.zeros(len(self.vocabulary))
        counts = Counter(query_tokens)
        for word, count in counts.items():
            if word in self.word_to_idx:
                idx = self.word_to_idx[word]
                tf = count / len(query_tokens)
                idf = math.log(self.N / (self.df[word] + 1))
                query_vec[idx] = tf * idf
        
        norm = np.linalg.norm(query_vec)
        if norm > 0:
            query_vec /= norm
            
        return np.dot(self.tfidf_matrix, query_vec)

    def retrieve(self, query, top_k=5):
        query_tokens = self._tokenize(query)
        
        # Combine BM25 and TF-IDF Cosine Similarity
        bm25_scores = self._get_bm25_scores(query_tokens)
        tfidf_scores = self._get_tfidf_scores(query_tokens)
        
        # Normalize
        if np.max(bm25_scores) > 0:
            bm25_scores /= np.max(bm25_scores)
        
        # Hybrid Score
        hybrid_scores = 0.5 * bm25_scores + 0.5 * tfidf_scores
        
        top_indices = np.argsort(hybrid_scores)[::-1][:top_k]
        results = []
        for idx in top_indices:
            results.append({
                "standard": self.standards[idx],
                "score": float(hybrid_scores[idx])
            })
        return results

    def generate_rationale(self, query, retrieved_standards):
        # Template-based rationale generator to explain relevance
        rationales = []
        for item in retrieved_standards:
            std = item['standard']
            cat = std['category']
            scope = std['scope'].split('.')[0] # First sentence of scope
            
            # Find matching terms for a personalized feel
            q_terms = set(self._tokenize(query))
            s_terms = set(self._tokenize(std['keywords']))
            matches = list(q_terms.intersection(s_terms))[:3]
            
            if matches:
                match_text = f" and addresses your requirement for {', '.join(matches)}"
            else:
                match_text = ""
                
            rationale = f"This standard ({std['id']}) provides the definitive specification for {std['title']} in the {cat} category{match_text}. It covers the necessary {scope.lower()}."
            rationales.append(rationale)
        return rationales

    def get_recommendations(self, query, top_k=3):
        start_time = time.time()
        retrieved = self.retrieve(query, top_k=top_k)
        rationales = self.generate_rationale(query, retrieved)
        
        results = []
        for i, item in enumerate(retrieved):
            results.append({
                "id": item["standard"]["id"],
                "title": item["standard"]["title"],
                "rationale": rationales[i]
            })
        
        latency = time.time() - start_time
        return results, latency

if __name__ == "__main__":
    engine = BISRAGEngine(data_path='data/bis_standards.json')
    query = "Standard for high strength concrete with TMT bars"
    recs, lat = engine.get_recommendations(query)
    print(f"Latency: {lat:.4f}s")
    for r in recs:
        print(f"[{r['id']}] {r['title']}\nRationale: {r['rationale']}\n")
