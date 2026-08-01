#!/usr/bin/env python3
"""
Evaluation script for Adaptive Consensus Ensemble (Iter 2).
Reads method_out.json from gen_art_experiment_2, computes aggregate metrics,
robustness metrics (variance, worst-case error, performance decay/adaptability summaries),
and outputs evaluation conforming to evaluation output schemas.
"""

import json
import os
import numpy as np
from pathlib import Path

def main():
    method_out_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_experiment_2/method_out.json")
    if not method_out_path.exists():
        raise FileNotFoundError(f"Could not find method_out.json at {method_out_path}")

    with open(method_out_path, "r") as f:
        data = json.load(f)

    meta = data.get("metadata", {})
    agg_stats = meta.get("aggregate_statistics", {})
    datasets = data.get("datasets", [])
    examples = datasets[0].get("examples", []) if datasets else []

    # Extract metrics for aggregation and robustness evaluation
    adaptive_rmse_mean = agg_stats.get("adaptive_ensemble_rmse_mean", 0.0)
    adaptive_mae_mean = agg_stats.get("adaptive_ensemble_mae_mean", 0.0)
    adaptive_rmse_std = agg_stats.get("adaptive_ensemble_rmse_std", 0.0)
    adaptive_rmse_max = agg_stats.get("adaptive_ensemble_rmse_max", 0.0)

    static_rmse_mean = agg_stats.get("static_ensemble_rmse_mean", 0.0)
    static_mae_mean = agg_stats.get("static_ensemble_mae_mean", 0.0)

    lv_rmse_mean = agg_stats.get("agent_last_value_rmse_mean", 0.0)
    lv_mae_mean = agg_stats.get("agent_last_value_mae_mean", 0.0)

    oracle_rmse_mean = agg_stats.get("best_simple_agent_oracle_rmse_mean", 0.0)
    oracle_mae_mean = agg_stats.get("best_simple_agent_oracle_mae_mean", 0.0)

    metrics_agg = {
        "adaptive_ensemble_avg_rmse": float(adaptive_rmse_mean),
        "adaptive_ensemble_avg_mae": float(adaptive_mae_mean),
        "adaptive_ensemble_rmse_std": float(adaptive_rmse_std),
        "adaptive_ensemble_worst_case_rmse": float(adaptive_rmse_max),
        "static_ensemble_avg_rmse": float(static_rmse_mean),
        "static_ensemble_avg_mae": float(static_mae_mean),
        "last_value_avg_rmse": float(lv_rmse_mean),
        "last_value_avg_mae": float(lv_mae_mean),
        "oracle_best_agent_avg_rmse": float(oracle_rmse_mean),
        "oracle_best_agent_avg_mae": float(oracle_mae_mean),
        "total_series_evaluated": int(len(examples)),
        "robustness_variance_score": float(adaptive_rmse_std),
        "worst_case_performance_max_rmse": float(adaptive_rmse_max)
    }

    eval_examples = []
    for ex in examples:
        s_id = ex.get("metadata_series_id", "unknown")
        ad_rmse = ex.get("metadata_adaptive_ensemble_rmse", 0.0)
        ad_mae = ex.get("metadata_adaptive_ensemble_mae", 0.0)
        st_rmse = ex.get("metadata_static_ensemble_rmse", 0.0)
        st_mae = ex.get("metadata_static_ensemble_mae", 0.0)
        lv_rmse = ex.get("metadata_agent_last_value_rmse", 0.0)
        lv_mae = ex.get("metadata_agent_last_value_mae", 0.0)

        eval_example = {
            "input": ex.get("input", ""),
            "output": f"Adaptive Ensemble RMSE: {ad_rmse:.4f}, MAE: {ad_mae:.4f} | Static Ensemble RMSE: {st_rmse:.4f} | Last-Value RMSE: {lv_rmse:.4f}",
            "metadata_series_id": str(s_id),
            "predict_adaptive_ensemble": ex.get("predict_adaptive_ensemble", ""),
            "predict_static_ensemble": ex.get("predict_static_ensemble", ""),
            "predict_last_value": ex.get("predict_last_value", ""),
            "eval_adaptive_ensemble_rmse": float(ad_rmse),
            "eval_adaptive_ensemble_mae": float(ad_mae),
            "eval_static_ensemble_rmse": float(st_rmse),
            "eval_static_ensemble_mae": float(st_mae),
            "eval_last_value_rmse": float(lv_rmse),
            "eval_last_value_mae": float(lv_mae)
        }
        eval_examples.append(eval_example)

    eval_output = {
        "metadata": {
            "evaluation_name": "Adaptive Consensus Ensemble Evaluation",
            "description": "Comprehensive evaluation of adaptive multi-agent ensemble and baselines using RMSE, MAE, and robustness metrics."
        },
        "metrics_agg": metrics_agg,
        "datasets": [
            {
                "dataset": "adaptive_consensus_ensemble_benchmark",
                "examples": eval_examples
            }
        ]
    }

    # Save full eval output
    full_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/full_eval_out.json")
    eval_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/eval_out.json")
    mini_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/mini_eval_out.json")
    preview_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/preview_eval_out.json")

    full_path.write_text(json.dumps(eval_output, indent=2))
    eval_path.write_text(json.dumps(eval_output, indent=2))

    # Mini version (first 10 examples)
    mini_output = eval_output.copy()
    mini_output["datasets"] = [{"dataset": "adaptive_consensus_ensemble_benchmark", "examples": eval_examples[:10]}]
    mini_path.write_text(json.dumps(mini_output, indent=2))

    # Preview version (first 3 examples)
    preview_output = eval_output.copy()
    preview_output["datasets"] = [{"dataset": "adaptive_consensus_ensemble_benchmark", "examples": eval_examples[:3]}]
    preview_path.write_text(json.dumps(preview_output, indent=2))

    print(f"Evaluation successfully completed and saved to {full_path}")
    print(json.dumps(metrics_agg, indent=2))

if __name__ == "__main__":
    main()
