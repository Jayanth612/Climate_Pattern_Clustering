# agents/reactive_agent.py

import numpy as np

class ReactiveAgent:

    def detect_extreme_events(self, anomaly_labels):
        extreme_indices = np.where(anomaly_labels == -1)[0]

        if len(extreme_indices) > 0:
            print(f"⚠ ALERT: {len(extreme_indices)} extreme weather patterns detected.")
        else:
            print("No extreme weather detected.")

        return extreme_indices
