import json
import numpy as np
import os

def generate_synthetic_timeseries():
    # Set random seed for reproducibility
    np.random.seed(42)
    
    # 1. Parameter Randomization
    series_length = int(np.random.randint(50, 201)) # [50, 200] inclusive
    trend_slope = float(np.random.uniform(0.1, 1.0))
    noise_std_dev = float(np.random.uniform(0.5, 2.0))
    start_value = float(np.random.uniform(0.0, 10.0))
    
    # 2. Series Generation Logic
    time_points = np.arange(series_length, dtype=float)
    trend = start_value + trend_slope * time_points
    noise = np.random.normal(0, noise_std_dev, series_length)
    synthetic_series = trend + noise
    
    # 3. Output Formatting
    data_dict = {
        "series_data": synthetic_series.tolist(),
        "metadata": {
            "series_length": series_length,
            "trend_slope": trend_slope,
            "noise_std_dev": noise_std_dev,
            "start_value": start_value
        }
    }
    
    output_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/data_out.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(data_dict, f, indent=2)
    
    print(f"Successfully generated synthetic time series of length {series_length} at {output_path}")

if __name__ == "__main__":
    generate_synthetic_timeseries()
