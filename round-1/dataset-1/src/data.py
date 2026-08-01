import json
import os

def process_dataset():
    input_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/data_out.json"
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Source data not found at {input_path}")
        
    with open(input_path, "r") as f:
        raw_data = json.load(f)
        
    series_data = raw_data["series_data"]
    metadata = raw_data["metadata"]
    
    examples = []
    # Create sliding window examples for time series forecasting/smoothing evaluation
    # For each index t from 3 to len(series_data)-1:
    # input: [x_{t-3}, x_{t-2}, x_{t-1}], output: x_t
    for t in range(3, len(series_data)):
        window = series_data[t-3:t]
        target = series_data[t]
        
        example = {
            "input": json.dumps(window),
            "output": str(target),
            "metadata_time_index": t,
            "metadata_series_length": metadata["series_length"],
            "metadata_trend_slope": metadata["trend_slope"],
            "metadata_noise_std_dev": metadata["noise_std_dev"]
        }
        examples.append(example)
        
    dataset_group = {
        "dataset": "synthetic_linear_timeseries",
        "examples": examples
    }
    
    output_data = {
        "datasets": [dataset_group]
    }
    
    workspace = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_dataset_1"
    
    # Save full dataset
    full_path = os.path.join(workspace, "full_data_out.json")
    with open(full_path, "w") as f:
        json.dump(output_data, f, indent=2)
    print(f"Saved full dataset with {len(examples)} examples to {full_path}")
    
    # Save preview dataset (first 10 examples)
    preview_data = {
        "datasets": [{
            "dataset": "synthetic_linear_timeseries",
            "examples": examples[:10]
        }]
    }
    preview_path = os.path.join(workspace, "preview_data_out.json")
    with open(preview_path, "w") as f:
        json.dump(preview_data, f, indent=2)
    print(f"Saved preview dataset to {preview_path}")
    
    # Save mini dataset (first 3 examples)
    mini_data = {
        "datasets": [{
            "dataset": "synthetic_linear_timeseries",
            "examples": examples[:3]
        }]
    }
    mini_path = os.path.join(workspace, "mini_data_out.json")
    with open(mini_path, "w") as f:
        json.dump(mini_data, f, indent=2)
    print(f"Saved mini dataset to {mini_path}")

if __name__ == "__main__":
    process_dataset()
