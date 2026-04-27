# tools/report_generator.py

def generate_report(interpretations):

    print("\n=== Climate Intelligence Report ===")
    for cluster, meaning in interpretations.items():
        print(f"Cluster {cluster} represents {meaning}")
