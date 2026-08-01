#!/usr/bin/env python3
"""
Experiment script to evaluate Simple Forecasting Agents (3-point moving average vs last-value forecast)
on diverse synthetic time series, adhering strictly to exp_gen_sol_out.json schema.
"""

import json
import random
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error

def generate_synthetic_series(series_id, length, pattern_type, noise_std=0.5):
    np.random.seed(42 + series_id)
    random.seed(42 + series_id)

    time_steps = np.arange(length)
    
    if pattern_type == 'random_walk':
        innovations = np.random.normal(0, noise_std, length)
        series = np.cumsum(innovations)
    elif pattern_type == 'random_walk_drift':
        drift = 0.1
        innovations = np.random.normal(0, noise_std, length)
        series = np.cumsum(innovations + drift)
    elif pattern_type == 'linear_trend':
        slope = np.random.uniform(-0.5, 0.5)
        intercept = np.random.uniform(-5, 5)
        trend = slope * time_steps + intercept
        noise = np.random.normal(0, noise_std, length)
        series = trend + noise
    elif pattern_type == 'sinusoidal':
        period = np.random.uniform(10, 30)
        amplitude = np.random.uniform(1, 5)
        trend = amplitude * np.sin(2 * np.pi * time_steps / period)
        noise = np.random.normal(0, noise_std, length)
        series = trend + noise
    elif pattern_type == 'ar1':
        phi = 0.7
        innovations = np.random.normal(0, noise_std, length)
        series = np.zeros(length)
        for t in range(1, length):
            series[t] = phi * series[t-1] + innovations[t]
    else:
        innovations = np.random.normal(0, noise_std, length)
        series = np.cumsum(innovations)

    if series_id % 2 == 0 and length > 20:
        shift_point = length // 2
        shift_magnitude = np.random.uniform(-3, 3)
        series[shift_point:] += shift_magnitude

    return list(series)

def last_value_forecast(history):
    if not history:
        return 0.0
    return history[-1]

def moving_average_forecast(history, window_size=3):
    if not history:
        return 0.0
    if len(history) < window_size:
        return float(np.mean(history))
    return float(np.mean(history[-window_size:]))

def run_experiment():
    pattern_types = ['random_walk', 'random_walk_drift', 'linear_trend', 'sinusoidal', 'ar1']
    num_series_per_type = 15
    window_size = 3

    datasets_dict = {p_type: [] for p_type in pattern_types}
    global_series_id = 0

    for p_type in pattern_types:
        for i in range(num_series_per_type):
            global_series_id += 1
            length = int(np.random.randint(50, 201))
            noise_std = float(np.random.uniform(0.2, 1.5))
            series = generate_synthetic_series(global_series_id, length, p_type, noise_std)

            true_values = []
            lv_preds = []
            ma3_preds = []

            for t in range(window_size, len(series)):
                history = series[:t]
                true_val = series[t]
                true_values.append(true_val)
                lv_preds.append(last_value_forecast(history))
                ma3_preds.append(moving_average_forecast(history, window_size))

            if not true_values:
                continue

            lv_rmse = float(np.sqrt(mean_squared_error(true_values, lv_preds)))
            lv_mae = float(mean_absolute_error(true_values, lv_preds))
            ma3_rmse = float(np.sqrt(mean_squared_error(true_values, ma3_preds)))
            ma3_mae = float(mean_absolute_error(true_values, ma3_preds))

            history_str = json.dumps([round(v, 4) for v in series[:-1]])
            target_str = str(round(series[-1], 4))
            pred_lv_str = str(round(last_value_forecast(series[:-1]), 4))
            pred_ma3_str = str(round(moving_average_forecast(series[:-1], window_size), 4))

            example = {
                "input": history_str,
                "output": target_str,
                "predict_last_value": pred_lv_str,
                "predict_moving_average_3pt": pred_ma3_str,
                "metadata_series_id": global_series_id,
                "metadata_length": length,
                "metadata_noise_std": round(noise_std, 3),
                "metadata_lv_rmse": round(lv_rmse, 4),
                "metadata_ma3_rmse": round(ma3_rmse, 4)
            }
            datasets_dict[p_type].append(example)

    datasets_list = []
    for p_type in pattern_types:
        if datasets_dict[p_type]:
            datasets_list.append({
                "dataset": p_type,
                "examples": datasets_dict[p_type]
            })

    output_data = {
        "metadata": {
            "description": "Evaluation of Simple Forecasting Agents on Synthetic Time Series dataset groups",
            "model_baselines": ["last_value_forecast", "moving_average_3pt"]
        },
        "datasets": datasets_list
    }

    output_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method_out.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print("Experiment completed successfully. Generated method_out.json with datasets structure.")

if __name__ == "__main__":
    run_experiment()
