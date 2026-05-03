import json
import argparse
import numpy as np

def calculate_metrics(gt_data, pred_data):
    """
    gt_data: list of dicts with {'id': ..., 'expected_standards': [...]}
    pred_data: list of dicts with {'id': ..., 'retrieved_standards': [...], 'latency_seconds': ...}
    """
    total_queries = len(gt_data)
    hit_at_3 = 0
    rr_at_5 = []
    latencies = []

    # Map predictions by ID for easy lookup
    pred_map = {p['id']: p for p in pred_data}

    for gt_item in gt_data:
        qid = gt_item['id']
        expected = set(gt_item['expected_standards'])
        
        if qid not in pred_map:
            rr_at_5.append(0)
            continue
            
        pred_item = pred_map[qid]
        retrieved = pred_item['retrieved_standards']
        latencies.append(pred_item.get('latency_seconds', 0))

        # Hit Rate @3
        top_3 = retrieved[:3]
        if any(std in expected for std in top_3):
            hit_at_3 += 1

        # MRR @5
        found_rank = 0
        for i, std in enumerate(retrieved[:5]):
            if std in expected:
                found_rank = i + 1
                break
        
        if found_rank > 0:
            rr_at_5.append(1.0 / found_rank)
        else:
            rr_at_5.append(0)

    metrics = {
        "Hit Rate @3": (hit_at_3 / total_queries) * 100 if total_queries > 0 else 0,
        "MRR @5": np.mean(rr_at_5) if rr_at_5 else 0,
        "Avg Latency": np.mean(latencies) if latencies else 0
    }
    
    return metrics

def main():
    parser = argparse.ArgumentParser(description='Evaluation Script for BIS Standards RAG')
    parser.add_argument('--gt', type=str, required=True, help='Path to ground truth JSON file')
    parser.add_argument('--pred', type=str, required=True, help='Path to prediction JSON file')
    args = parser.parse_args()

    with open(args.gt, 'r') as f:
        gt_data = json.load(f)
    
    with open(args.pred, 'r') as f:
        pred_data = json.load(f)

    metrics = calculate_metrics(gt_data, pred_data)
    
    print("\n--- Evaluation Results ---")
    for k, v in metrics.items():
        if "Rate" in k:
            print(f"{k}: {v:.2f}%")
        elif "Latency" in k:
            print(f"{k}: {v:.4f} seconds")
        else:
            print(f"{k}: {v:.4f}")
    print("---------------------------\n")

if __name__ == "__main__":
    main()
