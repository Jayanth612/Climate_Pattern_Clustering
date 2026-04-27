# main.py

from data_loader import load_data
from preprocessing_agent import PreprocessingAgent
from clustering_engine import ClusteringEngine
from evaluation import evaluate_clustering

from agents.reactive_agent import ReactiveAgent
from agents.deliberative_agent import DeliberativeAgent
from agents.learning_agent import LearningAgent

from tools.visualization_tool import visualize_clusters
from tools.report_generator import generate_report


def main():

    print("\n🌍 Agent-Based Climate Pattern Clustering System")

    # Load Data
    data = load_data("climate_data.csv")
    print(data.head())
    print(data.dtypes)

    # Preprocessing Agent
    pre_agent = PreprocessingAgent()
    X = pre_agent.fit_transform(data)

    # Clustering Engine
    cluster_engine = ClusteringEngine()
    labels = cluster_engine.train_kmeans(X)

    # Evaluation
    evaluate_clustering(X, labels)

    # Anomaly Detection
    anomaly_labels = cluster_engine.detect_anomalies(X)

    # Reactive Agent
    reactive = ReactiveAgent()
    reactive.detect_extreme_events(anomaly_labels)

    # Deliberative Agent
    deliberative = DeliberativeAgent()
    interpretations = deliberative.analyze_clusters(data.copy(), labels)

    # Report Tool
    generate_report(interpretations)

    # Visualization Tool
    visualize_clusters(X, labels)

    # Learning Agent (Optional Retrain)
    learner = LearningAgent()
    learner.retrain(cluster_engine, X)


if __name__ == "__main__":
    main()
