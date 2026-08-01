import json
import numpy as np
from collections import deque
import random # For generating synthetic data

def last_value_forecast(series, window_size=None):
    predictions = [np.nan] * len(series)
    for i in range(1, len(series)):
        predictions[i] = series[i-1]
    return predictions

def moving_average_forecast(series, window_size):
    predictions = [np.nan] * len(series)
    history = deque(maxlen=window_size)
    for i, value in enumerate(series):
        if i > 0: # We need at least one historical value to predict the next
            if len(history) == window_size:
                predictions[i] = np.mean(list(history)) # Convert deque to list for mean
            elif len(history) > 0: # For initial steps where history is less than window_size
                predictions[i] = np.mean(list(history)) # Convert deque to list for mean
            else:
                predictions[i] = np.nan # No history yet, cannot predict
        history.append(value)
    return predictions

def calculate_metrics(actuals, predictions):
    # Filter out NaNs where predictions could not be made
    valid_indices = ~np.isnan(predictions)
    actuals_valid = actuals[valid_indices]
    predictions_valid = predictions[valid_indices]

    if len(actuals_valid) == 0:
        return {'rmse': np.nan, 'mae': np.nan, 'mase': np.nan}

    # Calculate RMSE
    rmse = np.sqrt(np.mean((predictions_valid - actuals_valid)**2))

    # Calculate MAE
    mae = np.mean(np.abs(predictions_valid - actuals_valid))

    # Calculate MASE (Mean Absolute Scaled Error)
    # For MASE, we need a naive forecast (e.g., last-value forecast) for scaling
    naive_predictions = last_value_forecast(actuals)
    naive_valid_indices = ~np.isnan(naive_predictions)
    naive_actuals_valid = actuals[naive_valid_indices]
    naive_predictions_valid = np.array(naive_predictions)[naive_valid_indices]

    if len(naive_actuals_valid) > 1: # Need at least two points to calculate a meaningful naive_mae
        naive_mae = np.mean(np.abs(naive_predictions_valid - naive_actuals_valid))
        if naive_mae == 0: # Avoid division by zero if naive forecast is perfect
            mase = 0.0 # If naive is perfect, any other perfect forecast is also 0 MASE
        else:
            mase = mae / naive_mae
    else:
        mase = np.nan # Not enough data to compute naive_mae

    return {
        'rmse': float(rmse), # Convert numpy types to native Python types for JSON serialization
        'mae': float(mae),
        'mase': float(mase)
    }

# Main execution block
if __name__ == '__main__':
    # Generate 75 synthetic series as per the plan.
    num_synthetic_series = 75
    series_data_to_process = []

    for i in range(num_synthetic_series):
        # Generate a simple synthetic series: linear trend + noise
        series_length = random.randint(50, 201) # Random length between 50 and 200
        trend_slope = random.uniform(0.01, 1.0) # Random trend slope
        noise_std = random.uniform(0.1, 2.0) # Random noise level

        trend = np.linspace(0, trend_slope * series_length, series_length)
        noise = np.random.normal(0, noise_std, series_length)
        series_values = (trend + noise).tolist()

        series_data_to_process.append({
            'series_id': f'synthetic_series_{i+1}',
            'values': series_values
        })

    forecasting_agents = {
        'last_value': {'func': last_value_forecast, 'window': 1}, # Window size for input
        'ma_2': {'func': moving_average_forecast, 'window': 2},
        'ma_3': {'func': moving_average_forecast, 'window': 3},
        'ma_5': {'func': moving_average_forecast, 'window': 5},
        'ma_10': {'func': moving_average_forecast, 'window': 10}
    }

    # Initialize the structure for exp_gen_sol_out.json schema
    final_output = {
        "datasets": [
            {
                "dataset": "synthetic_time_series_forecasting",
                "examples": []
            }
        ]
    }

    for series_obj in series_data_to_process:
        series_id = series_obj['series_id']
        actual_values = np.array(series_obj['values'])

        all_agent_predictions = {}
        for agent_name, agent_info in forecasting_agents.items():
            predictions = np.array(agent_info['func'](actual_values, agent_info.get('window')))
            all_agent_predictions[agent_name] = predictions

        # Generate examples for each step where a prediction is made
        # Assuming we need 'input' as a window and 'output' as the next value
        # For simplicity and alignment with the schema, let's create examples for each point
        # where a prediction *could* be made by at least one agent (i.e., from index 1 onwards for last_value)
        # We need to ensure that the input is a list of values representing the window.
        # The schema provided in the feedback for 'input' is 'string (required)' so we will convert the input window to a string.
        # However, the previous dependency art_SRYWDr0yLmQ0 had 'input' as a string representation of a list: "[v1, v2, v3]"
        # Let's try to mimic that.

        max_window = max(agent_info.get('window', 1) for agent_info in forecasting_agents.values())

        for i in range(1, len(actual_values)): # Iterate from the second element, as the first cannot be predicted
            example = {
                "input": str(actual_values[max(0, i-max_window):i].tolist()), # Take a window as input for all agents
                "output": str(float(actual_values[i])) # Actual value to be predicted
            }

            for agent_name, preds in all_agent_predictions.items():
                if i < len(preds) and not np.isnan(preds[i]): # Check if prediction exists for this index
                    example[f"predict_{agent_name}"] = str(float(preds[i]))

            # Optionally, add metadata per example
            example["metadata_series_id"] = series_id
            example["metadata_time_index"] = i

            final_output["datasets"][0]["examples"].append(example)

    # Output results to a structured JSON format
    output_path = '/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method_out.json'
    with open(output_path, 'w') as f:
        json.dump(final_output, f, indent=4)
    print(f"Results saved to {output_path}")
