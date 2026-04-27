# preprocessing_agent.py

from sklearn.preprocessing import StandardScaler
import joblib
from config import SCALER_SAVE_PATH

class PreprocessingAgent:

    def __init__(self):
        self.scaler = StandardScaler()

    def fit_transform(self, data):
        X = self.scaler.fit_transform(data)
        joblib.dump(self.scaler, SCALER_SAVE_PATH)
        return X

    def transform(self, data):
        return self.scaler.transform(data)
