# clustering_engine.py

from sklearn.cluster import KMeans, DBSCAN
import joblib
from config import N_CLUSTERS, DBSCAN_EPS, DBSCAN_MIN_SAMPLES, MODEL_SAVE_PATH

class ClusteringEngine:

    def __init__(self):
        self.kmeans = KMeans(n_clusters=N_CLUSTERS, random_state=42)
        self.dbscan = DBSCAN(eps=DBSCAN_EPS, min_samples=DBSCAN_MIN_SAMPLES)

    def train_kmeans(self, X):
        labels = self.kmeans.fit_predict(X)
        joblib.dump(self.kmeans, MODEL_SAVE_PATH)
        return labels

    def predict_kmeans(self, X):
        return self.kmeans.predict(X)

    def detect_anomalies(self, X):
        return self.dbscan.fit_predict(X)
