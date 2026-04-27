# agents/deliberative_agent.py

class DeliberativeAgent:

    def analyze_clusters(self, data, labels):
        data["cluster"] = labels
        numeric_data = data.select_dtypes(include=["number"])
        if "cluster" not in numeric_data.columns:
            numeric_data["cluster"] = data["cluster"]

        summary = numeric_data.groupby("cluster").mean()

        print("\n=== Cluster Analysis ===")
        print(summary)

        interpretations = {}

        for cluster_id, row in summary.iterrows():
            temperature = float(row.get("temperature", 0.0))
            pressure = float(row.get("pressure", 1013.0))
            precipitation = float(row.get("precipitation", 0.0))

            if temperature > 35:
                interpretations[cluster_id] = "Heatwave Pattern"
            elif pressure < 995:
                interpretations[cluster_id] = "Cyclonic Pattern"
            elif precipitation > 12:
                interpretations[cluster_id] = "Heavy Rain Pattern"
            else:
                interpretations[cluster_id] = "Normal Weather"

        print("\n=== Interpretations ===")
        for k, v in interpretations.items():
            print(f"Cluster {k}: {v}")

        return interpretations
