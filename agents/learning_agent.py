# agents/learning_agent.py

class LearningAgent:

    def retrain(self, clustering_engine, X):
        print("🔄 Learning Agent: Retraining clustering model...")
        labels = clustering_engine.train_kmeans(X)
        print("Retraining completed.")
        return labels
