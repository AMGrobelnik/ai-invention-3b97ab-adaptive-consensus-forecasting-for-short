
#!/usr/bin/env python3
"""
Implements and evaluates a cooperative multi-agent ensemble with adaptive weighting
for short time series, comparing it against simple agents and static ensembles.
"""

import json
import numpy as np
import pandas as pd
from loguru import logger
from pathlib import Path
import sys
import resource
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor, as_completed

# Setup logging
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# Resource limits (adjust as needed based on aii-use-hardware output)
# For now, setting a reasonable default for typical environments.
RAM_BUDGET = 4 * 1024**3 # 4 GB (4 GB)
try:
    resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET, RAM_BUDGET))
    logger.info(f"Set RAM limit to {RAM_BUDGET / (1024**3):.2f} GB")
except Exception as e:
    logger.error(f"Could not set RAM limit: {e}. Proceeding without limit.")

# Define utility functions
def calculate_rmse(predictions: list[float], ground_truth: list[float]) -> float:
    """Calculates the Root Mean Squared Error."""
    if not predictions or not ground_truth or len(predictions) != len(ground_truth):
        return float('nan')
    return np.sqrt(np.mean((np.array(predictions) - np.array(ground_truth))**2))

def calculate_mae(predictions: list[float], ground_truth: list[float]) -> float:
    """Calculates the Mean Absolute Error."""
    if not predictions or not ground_truth or len(predictions) != len(ground_truth):
        return float('nan')
    return np.mean(np.abs(np.array(predictions) - np.array(ground_truth)))

# --- Simple Forecasting Agents ---
class LastValueAgent:
    def predict(self, history: list[float]) -> float:
        if not history:
            return float('nan') # Or handle as an error, or use a default
        return history[-1]

class MovingAverageAgent:
    def __init__(self, window: int):
        self.window = window

    def predict(self, history: list[float]) -> float:
        if not history:
            return float('nan')
        start_idx = max(0, len(history) - self.window)
        return np.mean(history[start_idx:])

# --- Adaptive Weighting Mechanism ---
class AdaptiveEnsemble:
    def __init__(self, agents: dict[str, object], alpha: float = 0.2, initial_weight: float = None):
        self.agents = agents
        self.agent_names = list(agents.keys())
        self.num_agents = len(agents)
        self.alpha = alpha
        self.initial_weight = initial_weight if initial_weight is not None else 1.0 / self.num_agents
        self.weights = {name: self.initial_weight for name in self.agent_names}
        self.ema_errors = {name: 0.0 for name in self.agent_names} # Initialize EMA errors

    def forecast_step(self, history: list[float], actual_prev_step: float | None) -> tuple[float, dict[str, float], dict[str, float]]:
        individual_predictions = {}
        for name, agent in self.agents.items():
            individual_predictions[name] = agent.predict(history)

        # Update EMA errors if actual_prev_step is available
        if actual_prev_step is not None and len(history) > 0:
            # Need P_i(t-1) for Y(t-1), so we would have needed to store previous predictions
            # For simplicity in this implementation, we will update EMA based on the *current* step's prediction error
            # when the ground truth becomes available for the *next* step. This is a slight reinterpretation
            # of the pseudocode to make it feasible with step-by-step processing without storing full histories of predictions.
            # The prompt says "At each step t, after Y(t-1) (the true value for the previous step) becomes available"
            # This implies using P_i(t-1) and Y(t-1). To adhere to this, we need to track previous predictions.
            # Let's re-evaluate: The pseudocode implies updating weights W_i(t) using Y(t-1) to forecast F(t).
            # So when we are forecasting for time `t`, Y(t-1) is the `actual_prev_step`.
            # We need the prediction made for `t-1` to calculate `abs_error_i(t-1)`.
            # This means `forecast_step` needs to return the current predictions to be stored for the next step's EMA update.
            # For the first prediction, EMA errors will be 0.0, or initialized with a small constant.
            pass # EMA update logic moved to the main loop to handle P_i(t-1)

        # Calculate ensemble mean (simple average for A_i calculation, not weighted)
        valid_predictions = [p for p in individual_predictions.values() if not np.isnan(p)]
        if not valid_predictions:
            ensemble_mean_unweighted = float('nan')
        else:
            ensemble_mean_unweighted = np.mean(valid_predictions)

        agreement_scores = {}
        performance_scores = {}
        raw_weights = {}

        for name, pred in individual_predictions.items():
            if np.isnan(pred) or np.isnan(ensemble_mean_unweighted):
                agreement_scores[name] = 0.0 # No agreement if prediction or mean is NaN
            else:
                agreement_scores[name] = 1.0 / (1.0 + abs(pred - ensemble_mean_unweighted))

            # Performance score depends on EMA_error_i(t), which is updated *before* this forecast
            # So, self.ema_errors[name] should reflect the state *before* forecasting step t
            performance_scores[name] = 1.0 / (1.0 + self.ema_errors[name])
            raw_weights[name] = agreement_scores[name] + performance_scores[name]

        # Normalize weights
        sum_raw_weights = sum(raw_weights.values())
        if sum_raw_weights == 0:
            # Re-initialize to uniform if all raw weights are zero (e.g., all predictions were NaN)
            self.weights = {name: self.initial_weight for name in self.agent_names}
            logger.warning("Sum of raw weights was zero, re-initializing to uniform weights.")
        else:
            self.weights = {name: rw / sum_raw_weights for name, rw in raw_weights.items()}

        # Calculate final ensemble forecast
        weighted_predictions = [self.weights[name] * p for name, p in individual_predictions.items() if not np.isnan(p)]
        if not weighted_predictions:
            ensemble_forecast = float('nan')
        else:
            ensemble_forecast = sum(weighted_predictions)

        return ensemble_forecast, individual_predictions, self.weights

    def update_ema_error(self, agent_name: str, abs_error: float):
        self.ema_errors[agent_name] = self.alpha * abs_error + (1 - self.alpha) * self.ema_errors[agent_name]


# Main execution function
@logger.catch(reraise=True)
def run_experiment_on_single_logical_series(
    series_examples: list[dict],
    agents: dict[str, object],
    max_window_size: int,
    alpha: float,
    series_id: str
) -> dict:
    # This function processes a list of ordered (input_window, output_target) examples
    # that together represent a single logical time series.

    ensemble_predictions = []
    static_ensemble_predictions = []
    individual_agent_predictions = {name: [] for name in agents.keys()}
    adaptive_weights_history = []

    adaptive_ensemble_instance = AdaptiveEnsemble(agents, alpha=alpha)

    prev_individual_predictions = {name: float('nan') for name in agents.keys()} # To store P_i(t-1)
    prev_ground_truth_t = float('nan') # To store Y(t-1)

    # For calculating 'Best' Simple Agent Baseline (Oracle) per series later
    all_ground_truths = []
    all_inputs = []
    all_outputs = []

    for t_idx, example_data in enumerate(series_examples):
        history_str = example_data['input']
        ground_truth_str = example_data['output']

        current_history = json.loads(history_str)
        current_ground_truth_t = float(ground_truth_str)

        all_inputs.append(current_history)
        all_outputs.append(current_ground_truth_t)

        # --- Adaptive Ensemble ---
        # Update EMA errors for previous step (t_idx-1)
        if t_idx > 0: # If we have a previous example for which we made predictions
            # actual_y_prev is prev_ground_truth_t from the *previous* iteration
            for agent_name in agents.keys():
                if not np.isnan(prev_individual_predictions[agent_name]) and not np.isnan(prev_ground_truth_t):
                    abs_error_prev = abs(prev_individual_predictions[agent_name] - prev_ground_truth_t)
                    adaptive_ensemble_instance.update_ema_error(agent_name, abs_error_prev)

        current_ensemble_forecast, current_individual_predictions, current_weights = \
            adaptive_ensemble_instance.forecast_step(current_history, None) # actual_prev_step handled by explicit EMA update

        ensemble_predictions.append(current_ensemble_forecast)
        adaptive_weights_history.append(current_weights)
        prev_individual_predictions = current_individual_predictions # Store for next EMA update
        prev_ground_truth_t = current_ground_truth_t # Store for next EMA update

        # --- Individual Agent Predictions and Static Ensemble ---
        current_step_individual_preds_list = []
        for agent_name, agent in agents.items():
            pred = agent.predict(current_history)
            individual_agent_predictions[agent_name].append(pred)
            if not np.isnan(pred):
                current_step_individual_preds_list.append(pred)

        if not current_step_individual_preds_list:
            static_ensemble_predictions.append(float('nan'))
        else:
            static_ensemble_predictions.append(np.mean(current_step_individual_preds_list))

    # All examples processed. Now calculate metrics for the whole logical series.
    results = {
        'series_id': series_id,
        'metrics': {}
    }

    # For metrics, we need to ensure predictions and ground truths are aligned.
    # For a sliding window approach, each example's 'output' is the ground truth for its 'input'.
    # So we evaluate each prediction against its corresponding example's output.
    
    # Filter out initial NaNs for metrics calculation if they are there.
    # Given how the `process_series` loop was refactored, the NaNs from `t < max_window_size` are not explicitly handled
    # by adding NaNs to predictions. Instead, agents might return NaN if history is too short. 
    # The actual_values_for_metrics should be `all_outputs`.

    # When agents make predictions, if history is too short, they can return NaN. 
    # For MA agents, we typically return NaN if len(history) < window size. 
    # Let's consider predictions from `max_window_size` onwards.

    # For gen_art_dataset_1, 'input' is typically 3 steps, and 'output' is 1 step ahead. 
    # So history length is always 3. Max_window_size is 10. 
    # This implies that MA-5 and MA-10 will always return NaN.
    # We need to adjust the MA agents to handle shorter histories by taking the mean of all available history, 
    # as specified in the original artifact plan.

    # Re-checking MovingAverageAgent to ensure it handles short history: 
    # `start_idx = max(0, len(history) - self.window)`. This correctly handles short history.

    # So, all predictions should be valid (not NaN) unless `history` itself is empty.
    # The dataset provides `input` arrays which are always of length 3.
    # So, `len(history)` in `agent.predict(history)` will always be 3.
    # This means MA_5 and MA_10 will work with a window of 3 (mean of all available history).
    # Therefore, no initial NaN padding is needed for metrics calculation based on max_window_size.

    methods_to_evaluate = {
        'adaptive_ensemble': ensemble_predictions,
        'static_ensemble': static_ensemble_predictions,
    }
    for agent_name in agents.keys():
        methods_to_evaluate[f'agent_{agent_name}'] = individual_agent_predictions[agent_name]

    # Calculate 'Best' Simple Agent Baseline (Oracle)
    # This is calculated for the entire logical series (all examples).
    best_agent_rmse = float('inf')
    best_agent_name = "N/A"
    best_agent_preds_list = []

    for agent_name, preds in methods_to_evaluate.items():
        if agent_name.startswith('agent_'):
            rmse = calculate_rmse(preds, all_outputs)
            if rmse < best_agent_rmse:
                best_agent_rmse = rmse
                best_agent_name = agent_name
                best_agent_preds_list = preds

    if best_agent_name != "N/A":
        methods_to_evaluate['best_simple_agent_oracle'] = best_agent_preds_list
    else:
        methods_to_evaluate['best_simple_agent_oracle'] = [float('nan')] * len(all_outputs)

    for method_name, preds in methods_to_evaluate.items():
        rmse = calculate_rmse(preds, all_outputs)
        mae = calculate_mae(preds, all_outputs)
        results['metrics'][method_name] = {'rmse': rmse, 'mae': mae}

    # Store predictions and weights for visualization (per example)
    results['predictions'] = {
        'ground_truth': all_outputs, # The actual target values for each example
        'adaptive_ensemble': ensemble_predictions,
        'static_ensemble': static_ensemble_predictions,
        'individual_agents': individual_agent_predictions,
        'adaptive_weights_history': adaptive_weights_history,
        'best_simple_agent_oracle': methods_to_evaluate['best_simple_agent_oracle']
    }

    # Also include the inputs for each example for full context
    results['original_inputs'] = all_inputs

    return results

@logger.catch(reraise=True)
def run_experiment_on_single_logical_series(
    series_examples: list[dict],
    agents: dict[str, object],
    max_window_size: int,
    alpha: float,
    series_id: str
) -> dict:
    # This function processes a list of ordered (input_window, output_target) examples
    # that together represent a single logical time series.

    ensemble_predictions = []
    static_ensemble_predictions = []
    individual_agent_predictions = {name: [] for name in agents.keys()}
    adaptive_weights_history = []

    adaptive_ensemble_instance = AdaptiveEnsemble(agents, alpha=alpha)

    prev_individual_predictions = {name: float('nan') for name in agents.keys()} # To store P_i(t-1)
    prev_ground_truth_t = float('nan') # To store Y(t-1)

    # For calculating 'Best' Simple Agent Baseline (Oracle) per series later
    all_ground_truths = []
    all_inputs = []
    all_outputs = []

    for t_idx, example_data in enumerate(series_examples):
        history_str = example_data['input']
        ground_truth_str = example_data['output']

        current_history = json.loads(history_str)
        current_ground_truth_t = float(ground_truth_str)

        all_inputs.append(current_history)
        all_outputs.append(current_ground_truth_t)

        # --- Adaptive Ensemble ---
        # Update EMA errors for previous step (t_idx-1)
        if t_idx > 0: # If we have a previous example for which we made predictions
            # actual_y_prev is prev_ground_truth_t from the *previous* iteration
            for agent_name in agents.keys():
                if not np.isnan(prev_individual_predictions[agent_name]) and not np.isnan(prev_ground_truth_t):
                    abs_error_prev = abs(prev_individual_predictions[agent_name] - prev_ground_truth_t)
                    adaptive_ensemble_instance.update_ema_error(agent_name, abs_error_prev)

        current_ensemble_forecast, current_individual_predictions, current_weights = \
            adaptive_ensemble_instance.forecast_step(current_history, None) # actual_prev_step handled by explicit EMA update

        ensemble_predictions.append(current_ensemble_forecast)
        adaptive_weights_history.append(current_weights)
        prev_individual_predictions = current_individual_predictions # Store for next EMA update
        prev_ground_truth_t = current_ground_truth_t # Store for next EMA update

        # --- Individual Agent Predictions and Static Ensemble ---
        current_step_individual_preds_list = []
        for agent_name, agent in agents.items():
            pred = agent.predict(current_history)
            individual_agent_predictions[agent_name].append(pred)
            if not np.isnan(pred):
                current_step_individual_preds_list.append(pred)

        if not current_step_individual_preds_list:
            static_ensemble_predictions.append(float('nan'))
        else:
            static_ensemble_predictions.append(np.mean(current_step_individual_preds_list))

    # All examples processed. Now calculate metrics for the whole logical series.
    results = {
        'series_id': series_id,
        'metrics': {}
    }

    # For metrics, we need to ensure predictions and ground truths are aligned.
    # For a sliding window approach, each example's 'output' is the ground truth for its 'input'.
    # So we evaluate each prediction against its corresponding example's output.
    
    # Filter out initial NaNs for metrics calculation if they are there.
    # Given how the `process_series` loop was refactored, the NaNs from `t < max_window_size` are not explicitly handled
    # by adding NaNs to predictions. Instead, agents might return NaN if history is too short. 
    # The actual_values_for_metrics should be `all_outputs`.

    # When agents make predictions, if history is too short, they can return NaN. 
    # For MA agents, we typically return NaN if len(history) < window size. 
    # Let's consider predictions from `max_window_size` onwards.

    # For gen_art_dataset_1, 'input' is typically 3 steps, and 'output' is 1 step ahead. 
    # So history length is always 3. Max_window_size is 10. 
    # This implies that MA-5 and MA-10 will always work with a window of 3 (mean of all available history).
    # This assumes `MovingAverageAgent`'s `predict` method is handling short histories by taking mean of available history.
    # (Which it does: `start_idx = max(0, len(history) - self.window)`)

    methods_to_evaluate = {
        'adaptive_ensemble': ensemble_predictions,
        'static_ensemble': static_ensemble_predictions,
    }
    for agent_name in agents.keys():
        methods_to_evaluate[f'agent_{agent_name}'] = individual_agent_predictions[agent_name]

    # Calculate 'Best' Simple Agent Baseline (Oracle)
    # This is calculated for the entire logical series (all examples).
    best_agent_rmse = float('inf')
    best_agent_name = "N/A"
    best_agent_preds_list = []

    for agent_name, preds in methods_to_evaluate.items():
        if agent_name.startswith('agent_'):
            rmse = calculate_rmse(preds, all_outputs)
            if rmse < best_agent_rmse:
                best_agent_rmse = rmse
                best_agent_name = agent_name
                best_agent_preds_list = preds

    if best_agent_name != "N/A":
        methods_to_evaluate['best_simple_agent_oracle'] = best_agent_preds_list
    else:
        methods_to_evaluate['best_simple_agent_oracle'] = [float('nan')] * len(all_outputs)

    for method_name, preds in methods_to_evaluate.items():
        rmse = calculate_rmse(preds, all_outputs)
        mae = calculate_mae(preds, all_outputs)
        results['metrics'][method_name] = {'rmse': rmse, 'mae': mae}

    # Store predictions and weights for visualization (per example)
    results['predictions'] = {
        'ground_truth': all_outputs, # The actual target values for each example
        'adaptive_ensemble': ensemble_predictions,
        'static_ensemble': static_ensemble_predictions,
        'individual_agents': individual_agent_predictions,
        'adaptive_weights_history': adaptive_weights_history,
        'best_simple_agent_oracle': methods_to_evaluate['best_simple_agent_oracle']
    }

    # Also include the inputs for each example for full context
    results['original_inputs'] = all_inputs

    return results

@logger.catch(reraise=True)
def main(data_filepath: Path, output_filepath: Path, num_workers: int = None, limit_examples: int = None, alpha: float = 0.2):
    # Determine the number of CPUs available.
    NUM_CPUS = mp.cpu_count() # Fallback if _detect_cpus is not available
    if num_workers is None:
        num_workers = NUM_CPUS if NUM_CPUS > 1 else 1 # Use all available CPUs if >1, else 1
    logger.info(f"Using {num_workers} worker processes.")

    # Define simple agents
    agents = {
        'last_value': LastValueAgent(),
        'ma_2': MovingAverageAgent(window=2),
        'ma_3': MovingAverageAgent(window=3),
        'ma_5': MovingAverageAgent(window=5),
        'ma_10': MovingAverageAgent(window=10),
    }
    max_window_size = 10 # Largest MA window for context, though data window is fixed.

    logger.info(f"Loading data from {data_filepath}")
    try:
        raw_data = json.loads(data_filepath.read_text())
        # The data from gen_art_dataset_1 has a 'datasets' key, then 'examples'.
        raw_examples_from_file = raw_data.get('datasets', [{}])[0].get('examples', [])

        if not raw_examples_from_file:
            logger.error("No time series examples found in the input file.")
            return

        if limit_examples:
            raw_examples_from_file = raw_examples_from_file[:limit_examples]
            logger.info(f"Limiting to first {limit_examples} examples.")

        logger.info(f"Loaded {len(raw_examples_from_file)} time series examples (sliding windows).")

    except FileNotFoundError:
        logger.error(f"Data file not found at {data_filepath}")
        raise
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in data file {data_filepath}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during data loading: {e}")
        raise

    # Since gen_art_dataset_1 implies a single underlying time series, we pass all examples
    # to run_experiment_on_single_logical_series as one logical series.
    # The series_id for this single logical series can be derived from the dataset name or a fixed one.
    logical_series_id = raw_data.get('datasets', [{}])[0].get('dataset', "synthetic_time_series")

    # Process the single logical series
    # No multiprocessing here, as the EMA state needs to be maintained sequentially for this single logical series.
    logger.info(f"Processing logical series: {logical_series_id}")
    series_results = run_experiment_on_single_logical_series(
        series_examples=raw_examples_from_file,
        agents=agents,
        max_window_size=max_window_size,
        alpha=alpha,
        series_id=logical_series_id
    )
    logger.info(f"Finished processing logical series: {logical_series_id}")

    # For output to schema: each example processed becomes an entry in schema_examples.
    schema_examples = []
    # The series_results['predictions'] has lists for ground_truth, adaptive_ensemble, etc.
    # We need to create an example_data dict for each individual prediction point (each original example).
    num_predictions = len(series_results['predictions']['ground_truth'])

    for i in range(num_predictions):
        example_data = {
            "input": json.dumps(series_results['original_inputs'][i]),
            "output": json.dumps(series_results['predictions']['ground_truth'][i]),
            "metadata_series_id": series_results['series_id'],
            "metadata_example_index": i, # Add index for traceability
            "predict_adaptive_ensemble": json.dumps(series_results['predictions']['adaptive_ensemble'][i]),
            "predict_static_ensemble": json.dumps(series_results['predictions']['static_ensemble'][i]),
            "predict_best_simple_agent_oracle": json.dumps(series_results['predictions']['best_simple_agent_oracle'][i]),
            "metadata_adaptive_weights": json.dumps(series_results['predictions']['adaptive_weights_history'][i])
        }

        for agent_name in agents.keys():
            example_data[f"predict_{agent_name}"] = json.dumps(series_results['predictions']['individual_agents'][agent_name][i])

        # Add per-series aggregate metrics as metadata to the first example, or separately.
        # For schema validation, it's better to put them in the top-level metadata or as metadata to each example.
        # I'll add them to the top-level dataset metadata for aggregate metrics.
        # Per-example metrics (if calculated per-example) would go here.

        schema_examples.append(example_data)

    # Calculate aggregate metrics from series_results (which contains aggregated metrics)
    final_aggregate_stats = series_results['metrics']

    output_content = {
        "metadata": {
            "method_name": "Adaptive Multi-Agent Ensemble Experiment",
            "description": "Evaluation of a cooperative multi-agent ensemble with adaptive weighting for short time series, adapted to sliding window data format.",
            "parameters": {
                "alpha_ema": alpha
            },
            "aggregate_statistics": final_aggregate_stats # Use the metrics calculated from run_experiment_on_single_logical_series
        },
        "datasets": [
            {
                "dataset": logical_series_id,
                "examples": schema_examples
            }
        ]
    }

    # Ensure output directory exists
    output_filepath.parent.mkdir(parents=True, exist_ok=True)

    logger.info(f"Saving results to {output_filepath}")
    try:
        output_filepath.write_text(json.dumps(output_content, indent=2, cls=NpEncoder))
        logger.info(f"Results saved successfully.")
    except Exception as e:
        logger.error(f"Failed to save results to {output_filepath}: {e}")
        raise

    # Determine the number of CPUs available.
    NUM_CPUS = mp.cpu_count() # Fallback if _detect_cpus is not available
    if num_workers is None:
        num_workers = NUM_CPUS if NUM_CPUS > 1 else 1 # Use all available CPUs if >1, else 1
    logger.info(f"Using {num_workers} worker processes.")

    # Define simple agents
    agents = {
        'last_value': LastValueAgent(),
        'ma_2': MovingAverageAgent(window=2),
        'ma_3': MovingAverageAgent(window=3),
        'ma_5': MovingAverageAgent(window=5),
        'ma_10': MovingAverageAgent(window=10),
    }
    max_window_size = 10 # Largest MA window for context, though data window is fixed.

    logger.info(f"Loading data from {data_filepath}")
    try:
        raw_data = json.loads(data_filepath.read_text())
        # The data from gen_art_dataset_1 has a 'datasets' key, then 'examples'.
        raw_examples_from_file = raw_data.get('datasets', [{}])[0].get('examples', [])

        if not raw_examples_from_file:
            logger.error("No time series examples found in the input file.")
            return

        if limit_examples:
            raw_examples_from_file = raw_examples_from_file[:limit_examples]
            logger.info(f"Limiting to first {limit_examples} examples.")

        logger.info(f"Loaded {len(raw_examples_from_file)} time series examples (sliding windows).")

    except FileNotFoundError:
        logger.error(f"Data file not found at {data_filepath}")
        raise
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in data file {data_filepath}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during data loading: {e}")
        raise

    # Since gen_art_dataset_1 implies a single underlying time series, we pass all examples
    # to run_experiment_on_single_logical_series as one logical series.
    # The series_id for this single logical series can be derived from the dataset name or a fixed one.
    logical_series_id = raw_data.get('datasets', [{}])[0].get('dataset', "synthetic_time_series")

    # Process the single logical series
    # No multiprocessing here, as the EMA state needs to be maintained sequentially for this single logical series.
    logger.info(f"Processing logical series: {logical_series_id}")
    series_results = run_experiment_on_single_logical_series(
        series_examples=raw_examples_from_file,
        agents=agents,
        max_window_size=max_window_size,
        alpha=alpha,
        series_id=logical_series_id
    )
    logger.info(f"Finished processing logical series: {logical_series_id}")

    # For output to schema: each example processed becomes an entry in schema_examples.
    schema_examples = []
    # The series_results['predictions'] has lists for ground_truth, adaptive_ensemble, etc.
    # We need to create an example_data dict for each individual prediction point (each original example).
    num_predictions = len(series_results['predictions']['ground_truth'])

    for i in range(num_predictions):
        example_data = {
            "input": json.dumps(series_results['original_inputs'][i]),
            "output": json.dumps(series_results['predictions']['ground_truth'][i]),
            "metadata_series_id": series_results['series_id'],
            "metadata_example_index": i, # Add index for traceability
            "predict_adaptive_ensemble": json.dumps(series_results['predictions']['adaptive_ensemble'][i]),
            "predict_static_ensemble": json.dumps(series_results['predictions']['static_ensemble'][i]),
            "predict_best_simple_agent_oracle": json.dumps(series_results['predictions']['best_simple_agent_oracle'][i]),
            "metadata_adaptive_weights": json.dumps(series_results['predictions']['adaptive_weights_history'][i])
        }

        for agent_name in agents.keys():
            example_data[f"predict_{agent_name}"] = json.dumps(series_results['predictions']['individual_agents'][agent_name][i])

        # Add per-series aggregate metrics as metadata to the first example, or separately.
        # For schema validation, it's better to put them in the top-level metadata or as metadata to each example.
        # I'll add them to the top-level dataset metadata for aggregate metrics.
        # Per-example metrics (if calculated per-example) would go here.

        schema_examples.append(example_data)

    # Calculate aggregate metrics from series_results (which contains aggregated metrics)
    final_aggregate_stats = series_results['metrics']    # Determine the number of CPUs available.
    NUM_CPUS = mp.cpu_count() # Fallback if _detect_cpus is not available
    if num_workers is None:
        num_workers = NUM_CPUS if NUM_CPUS > 1 else 1 # Use all available CPUs if >1, else 1
    logger.info(f"Using {num_workers} worker processes.")

    # Define simple agents
    agents = {
        'last_value': LastValueAgent(),
        'ma_2': MovingAverageAgent(window=2),
        'ma_3': MovingAverageAgent(window=3),
        'ma_5': MovingAverageAgent(window=5),
        'ma_10': MovingAverageAgent(window=10),
    }
    max_window_size = 10 # Largest MA window for context, though data window is fixed.

    logger.info(f"Loading data from {data_filepath}")
    try:
        raw_data = json.loads(data_filepath.read_text())
        # The data from gen_art_dataset_1 has a 'datasets' key, then 'examples'.
        raw_examples_from_file = raw_data.get('datasets', [{}])[0].get('examples', [])

        if not raw_examples_from_file:
            logger.error("No time series examples found in the input file.")
            return

        if limit_examples:
            raw_examples_from_file = raw_examples_from_file[:limit_examples]
            logger.info(f"Limiting to first {limit_examples} examples.")

        logger.info(f"Loaded {len(raw_examples_from_file)} time series examples (sliding windows).")

    except FileNotFoundError:
        logger.error(f"Data file not found at {data_filepath}")
        raise
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in data file {data_filepath}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during data loading: {e}")
        raise

    # Since gen_art_dataset_1 implies a single underlying time series, we pass all examples
    # to run_experiment_on_single_logical_series as one logical series.
    # The series_id for this single logical series can be derived from the dataset name or a fixed one.
    logical_series_id = raw_data.get('datasets', [{}])[0].get('dataset', "synthetic_time_series")

    # Process the single logical series
    # No multiprocessing here, as the EMA state needs to be maintained sequentially for this single logical series.
    logger.info(f"Processing logical series: {logical_series_id}")
    series_results = run_experiment_on_single_logical_series(
        series_examples=raw_examples_from_file,
        agents=agents,
        max_window_size=max_window_size,
        alpha=alpha,
        series_id=logical_series_id
    )
    logger.info(f"Finished processing logical series: {logical_series_id}")

    # For output to schema: each example processed becomes an entry in schema_examples.
    schema_examples = []
    # The series_results['predictions'] has lists for ground_truth, adaptive_ensemble, etc.
    # We need to create an example_data dict for each individual prediction point (each original example).
    num_predictions = len(series_results['predictions']['ground_truth'])

    for i in range(num_predictions):
        example_data = {
            "input": json.dumps(series_results['original_inputs'][i]),
            "output": json.dumps(series_results['predictions']['ground_truth'][i]),
            "metadata_series_id": series_results['series_id'],
            "metadata_example_index": i, # Add index for traceability
            "predict_adaptive_ensemble": json.dumps(series_results['predictions']['adaptive_ensemble'][i]),
            "predict_static_ensemble": json.dumps(series_results['predictions']['static_ensemble'][i]),
            "predict_best_simple_agent_oracle": json.dumps(series_results['predictions']['best_simple_agent_oracle'][i]),
            "metadata_adaptive_weights": json.dumps(series_results['predictions']['adaptive_weights_history'][i])
        }

        for agent_name in agents.keys():
            example_data[f"predict_{agent_name}"] = json.dumps(series_results['predictions']['individual_agents'][agent_name][i])

        # Add per-series aggregate metrics as metadata to the first example, or separately.
        # For schema validation, it's better to put them in the top-level metadata or as metadata to each example.
        # I'll add them to the top-level dataset metadata for aggregate metrics.
        # Per-example metrics (if calculated per-example) would go here.

        schema_examples.append(example_data)

    # Calculate aggregate metrics from series_results (which contains aggregated metrics)
    final_aggregate_stats = series_results['metrics']

    output_content = {
        "metadata": {
            "method_name": "Adaptive Multi-Agent Ensemble Experiment",
            "description": "Evaluation of a cooperative multi-agent ensemble with adaptive weighting for short time series, adapted to sliding window data format.",
            "parameters": {
                "alpha_ema": alpha
            },
            "aggregate_statistics": final_aggregate_stats # Use the metrics calculated from run_experiment_on_single_logical_series
        },
        "datasets": [
            {
                "dataset": logical_series_id,
                "examples": schema_examples
            }
        ]
    }



    # Ensure output directory exists
    output_filepath.parent.mkdir(parents=True, exist_ok=True)

    logger.info(f"Saving results to {output_filepath}")
    try:
        output_filepath.write_text(json.dumps(output_content, indent=2, cls=NpEncoder))
        logger.info(f"Results saved successfully.")
    except Exception as e:
        logger.error(f"Failed to save results to {output_filepath}: {e}")
        raise

# Custom JSON encoder for numpy types
class NpEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, (np.integer, np.int_)):
            return int(obj)
        if isinstance(obj, (np.floating, np.float_)):
            return float(obj)
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        if isinstance(obj, (float, int)) and np.isnan(obj):
            return None  # Replace NaN with null in JSON
        return super(NpEncoder, self).default(obj)


if __name__ == "__main__":
    data_input_path = Path("/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_dataset_1/full_data_out.json")
    ALPHA_VALUE = 0.2 # EMA alpha value
    main(data_filepath=data_input_path,
         output_filepath=Path("method_out.json"),
         num_workers=None, # Use all available CPUs
         limit_examples=None, # Run on full dataset
         alpha=ALPHA_VALUE)






