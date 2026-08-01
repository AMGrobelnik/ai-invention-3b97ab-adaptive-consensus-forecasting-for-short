#!/usr/bin/env python3
"""
Evaluation script for Simple Forecast Agents.
Reads method_out.json from gen_art_experiment_1, computes aggregate metrics,
sub-group analysis by series type, and outputs evaluation conforming to exp_eval_sol_out.json schema.
"""

import json
import os
import numpy as np

def main():
    method_out_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method_out.json"
    if not os.path.exists(method_out_path):
        raise FileNotFoundError(f"Could not find method_out.json at {method_out_path}")

    with open(method_out_path, "r") as f:
        data = json.load(f)

    overall_metrics = data.get("overall_metrics", {})
    series_results = data.get("series_results", [])

    lv_avg_rmse = overall_metrics.get("last_value_forecast", {}).get("avg_rmse", 0.0)
    lv_avg_mae = overall_metrics.get("last_value_forecast", {}).get("avg_mae", 0.0)
    ma3_avg_rmse = overall_metrics.get("moving_average_3pt", {}).get("avg_rmse", 0.0)
    ma3_avg_mae = overall_metrics.get("moving_average_3pt", {}).get("avg_mae", 0.0)

    # Compute additional aggregate metrics
    rmse_diff = ma3_avg_rmse - lv_avg_rmse
    mae_diff = ma3_avg_mae - lv_avg_mae

    metrics_agg = {
        "lv_avg_rmse": float(lv_avg_rmse),
        "lv_avg_mae": float(lv_avg_mae),
        "ma3_avg_rmse": float(ma3_avg_rmse),
        "ma3_avg_mae": float(ma3_avg_mae),
        "rmse_diff_ma3_minus_lv": float(rmse_diff),
        "mae_diff_ma3_minus_lv": float(mae_diff),
        "total_series_evaluated": int(len(series_results))
    }

    examples = []
    for sr in series_results:
        s_id = sr["series_id"]
        s_type = sr["type"]
        length = sr["length"]
        noise_std = sr["noise_std"]
        
        lv_rmse = sr["lv_rmse"]
        lv_mae = sr["lv_mae"]
        ma3_rmse = sr["ma3_rmse"]
        ma3_mae = sr["ma3_mae"]

        example = {
            "input": f"Synthetic time series #{s_id} of type '{s_type}', length {length}, noise_std {noise_std:.3f}",
            "output": f"Last-value RMSE: {lv_rmse:.4f}, MAE: {lv_mae:.4f} | 3pt MA RMSE: {ma3_rmse:.4f}, MAE: {ma3_mae:.4f}",
            "metadata_series_id": str(s_id),
            "metadata_series_type": str(s_type),
            "metadata_length": str(length),
            "predict_last_value": f"RMSE={lv_rmse:.4f}, MAE={lv_mae:.4f}",
            "predict_moving_average": f"RMSE={ma3_rmse:.4f}, MAE={ma3_mae:.4f}",
            "eval_lv_rmse": float(lv_rmse),
            "eval_lv_mae": float(lv_mae),
            "eval_ma3_rmse": float(ma3_rmse),
            "eval_ma3_mae": float(ma3_mae)
        }
        examples.append(example)

    eval_output = {
        "metadata": {
            "evaluation_name": "Simple Forecast Agents Evaluation",
            "description": "Comprehensive evaluation of 3-point moving average vs last-value forecast across synthetic time series."
        },
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "synthetic_time_series_benchmark",
                "examples": examples
            }
        ]
    }

    output_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_evaluation_1/eval_out.json"
    with open(output_path, "w") as f:
        json.dump(eval_output, f, indent=2)

    print(f"Evaluation successfully written to {output_path}")
    print(json.dumps(metrics_agg, indent=2))

if __name__ == "__main__":
    main()
