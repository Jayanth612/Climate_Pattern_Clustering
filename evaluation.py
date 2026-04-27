# evaluation.py

from sklearn.metrics import silhouette_score, davies_bouldin_score
import numpy as np

def evaluate_clustering(X, labels):
    unique_labels = np.unique(labels)
    if len(unique_labels) < 2:
        return {
            'silhouette_score': 0.0,
            'davies_bouldin_score': 0.0
        }

    # Silhouette can be very expensive on large datasets; use a stable sample.
    max_sample_size = 10000
    if len(X) > max_sample_size:
        rng = np.random.default_rng(42)
        sample_idx = rng.choice(len(X), size=max_sample_size, replace=False)
        X_eval = X[sample_idx]
        labels_eval = labels[sample_idx]
    else:
        X_eval = X
        labels_eval = labels

    sil = silhouette_score(X_eval, labels_eval)
    db = davies_bouldin_score(X_eval, labels_eval)

    print(f"Silhouette Score: {sil:.4f}")
    print(f"Davies-Bouldin Index: {db:.4f}")
    
    return {
        'silhouette_score': sil,
        'davies_bouldin_score': db
    }
