import os
import numpy as np
import pandas as pd


ROOT = r"c:\Documents\IARE\project\AI Specialist\climate_agent_system"
SRC = os.path.join(ROOT, "climate_data.csv")
OUT_DIR = os.path.join(ROOT, "datasets")


def clip_frame(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["humidity"] = df["humidity"].clip(lower=0, upper=100)
    df["temperature"] = df["temperature"].clip(lower=-10, upper=55)
    df["wind_speed"] = df["wind_speed"].clip(lower=0, upper=60)
    df["pressure"] = df["pressure"].clip(lower=930, upper=1040)
    df["precipitation"] = df["precipitation"].clip(lower=0, upper=500)
    return df


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)

    base = pd.read_csv(SRC)
    numeric_cols = [
        "LAT",
        "LON",
        "YEAR",
        "DOY",
        "humidity",
        "temperature",
        "wind_speed",
        "pressure",
        "precipitation",
    ]
    base = base[numeric_cols].copy()

    for col in numeric_cols:
        base[col] = pd.to_numeric(base[col], errors="coerce")

    base = base.dropna().reset_index(drop=True)

    rng = np.random.default_rng(42)

    sample_size = min(5000, len(base))
    baseline = base.sample(n=sample_size, random_state=42).reset_index(drop=True)

    heatwave = baseline.copy()
    heatwave["temperature"] += rng.normal(4.5, 1.2, len(heatwave))
    heatwave["humidity"] -= rng.normal(7.0, 2.5, len(heatwave))
    heatwave["precipitation"] *= rng.uniform(0.1, 0.5, len(heatwave))

    heavy_rain = baseline.copy()
    heavy_rain["precipitation"] *= rng.uniform(2.0, 4.0, len(heavy_rain))
    heavy_rain["humidity"] += rng.normal(10.0, 3.0, len(heavy_rain))
    heavy_rain["temperature"] -= rng.normal(1.2, 0.8, len(heavy_rain))

    stormy_wind = baseline.copy()
    stormy_wind["wind_speed"] += rng.normal(4.0, 1.5, len(stormy_wind))
    stormy_wind["pressure"] -= rng.normal(8.5, 2.5, len(stormy_wind))
    stormy_wind["precipitation"] += rng.normal(3.0, 1.5, len(stormy_wind))

    dry_spell = baseline.copy()
    dry_spell["humidity"] -= rng.normal(14.0, 4.0, len(dry_spell))
    dry_spell["precipitation"] *= rng.uniform(0.0, 0.2, len(dry_spell))
    dry_spell["temperature"] += rng.normal(2.0, 0.8, len(dry_spell))

    mixed_extremes = baseline.copy()
    flags = rng.integers(0, 3, len(mixed_extremes))
    # 0: hot-dry, 1: heavy rain, 2: windy-low pressure
    hot_mask = flags == 0
    rain_mask = flags == 1
    wind_mask = flags == 2

    mixed_extremes.loc[hot_mask, "temperature"] += rng.normal(3.5, 1.1, hot_mask.sum())
    mixed_extremes.loc[hot_mask, "humidity"] -= rng.normal(8.0, 2.0, hot_mask.sum())

    mixed_extremes.loc[rain_mask, "precipitation"] *= rng.uniform(2.3, 4.5, rain_mask.sum())
    mixed_extremes.loc[rain_mask, "humidity"] += rng.normal(8.0, 2.5, rain_mask.sum())

    mixed_extremes.loc[wind_mask, "wind_speed"] += rng.normal(4.5, 1.6, wind_mask.sum())
    mixed_extremes.loc[wind_mask, "pressure"] -= rng.normal(7.0, 2.0, wind_mask.sum())

    outputs = {
        "climate_baseline_5k.csv": baseline,
        "climate_heatwave_5k.csv": heatwave,
        "climate_heavy_rain_5k.csv": heavy_rain,
        "climate_stormy_wind_5k.csv": stormy_wind,
        "climate_dry_spell_5k.csv": dry_spell,
        "climate_mixed_extremes_5k.csv": mixed_extremes,
    }

    for filename, frame in outputs.items():
        cleaned = clip_frame(frame)
        cleaned.to_csv(os.path.join(OUT_DIR, filename), index=False)

    print("Generated files:")
    for filename in outputs:
        print(f"- {filename}")


if __name__ == "__main__":
    main()
