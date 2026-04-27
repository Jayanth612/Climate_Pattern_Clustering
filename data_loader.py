# data_loader.py

import pandas as pd
import numpy as np

def generate_synthetic_climate_data(n_samples=2000):
    np.random.seed(42)

    data = pd.DataFrame({
        "temperature": np.random.normal(30, 6, n_samples),
        "humidity": np.random.normal(60, 15, n_samples),
        "wind_speed": np.random.normal(18, 6, n_samples),
        "pressure": np.random.normal(1012, 12, n_samples),
        "precipitation": np.random.normal(6, 4, n_samples)
    })

    # Inject extreme weather events
    extreme_idx = np.random.choice(n_samples, 100)
    data.loc[extreme_idx, "temperature"] += 12
    data.loc[extreme_idx, "pressure"] -= 25
    data.loc[extreme_idx, "humidity"] += 20

    return data


# data_loader.py

import pandas as pd
import numpy as np

import pandas as pd

def load_data(path=None):

    # Read full file
    df = pd.read_csv(path, low_memory=False)

    # Remove rows containing header markers
    df = df[~df.astype(str).apply(lambda row: row.str.contains("-BEGIN HEADER-").any(), axis=1)]

    # Keep only numeric columns
    df = df.apply(pd.to_numeric, errors="coerce")

    # Drop rows with NaN
    df = df.dropna()

    # Keep only climate-related columns if they exist
    possible_columns = [
        "temperature",
        "humidity",
        "wind_speed",
        "pressure",
        "precipitation",
        "T2M",
        "RH2M",
        "WS2M",
        "PS",
        "PRECTOT"
    ]

    available = [col for col in possible_columns if col in df.columns]

    df = df[available]

    return df.reset_index(drop=True)
