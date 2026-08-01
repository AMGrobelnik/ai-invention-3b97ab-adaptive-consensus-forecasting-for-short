import json
import numpy as np
import collections

def calculate_rmse(predictions, actuals):
    """Calculates the Root Mean Squared Error."""
    if not predictions or not actuals or len(predictions) != len(actuals):
        return None
    predictions = np.array(predictions)
    actuals = np.array(actuals)
    return np.sqrt(np.mean((predictions - actuals)**2))

def calculate_mae(predictions, actuals):
    """Calculates the Mean Absolute Error."""
    if not predictions or not actuals or len(predictions) != len(actuals):
        return None
    predictions = np.array(predictions)
    actuals = np.array(actuals)
    return np.mean(np.abs(predictions - actuals))

def calculate_mase(predictions, actuals, training_series_for_naive_forecast):
    """
    Calculates the Mean Absolute Scaled Error (MASE).
    The naive forecast baseline uses the in-sample one-step-ahead last-value forecast.
    training_series_for_naive_forecast should be the *full* series that includes the values
    used to make the predictions, up to the point just before the first actual value in `actuals`.
    """
    if not predictions or not actuals or len(predictions) != len(actuals):
        return None
    if len(training_series_for_naive_forecast) < 2:
        return None # Not enough data to calculate naive forecast baseline

    # Calculate MAE of the model's predictions
    model_mae = calculate_mae(predictions, actuals)
    if model_mae is None:
        return None

    # Calculate MAE of the in-sample one-step-ahead last-value forecast as baseline
    # The naive forecast uses Y_t and Y_{t-1} from the *entire* historical series.
    # The denominator for MASE should be computed based on the *training data*,
    # not the test set. Here, we approximate it by using the historical series
    # leading up to the predictions.
    baseline_errors = []
    if len(training_series_for_naive_forecast) >= 2:
        for i in range(1, len(training_series_for_naive_forecast)):
            baseline_errors.append(
                abs(training_series_for_naive_forecast[i] - training_series_for_naive_forecast[i-1])
            )
    else:
        return None # Cannot compute baseline if series is too short

    if not baseline_errors: # This could happen if training_series_for_naive_forecast has only 1 element
        return None

    naive_forecast_mae = np.mean(baseline_errors)

    if naive_forecast_mae == 0:
        return float('inf') # Perfect naive forecast, division by zero
    
    return model_mae / naive_forecast_mae


def load_and_process_data(filepath):
    """
    Loads data from a JSON file and processes it into a structured format.
    Returns a dictionary keyed by series_id, containing a list of examples for that series.
    """
    with open(filepath, 'r') as f:
        data = json.load(f)

    processed_data = collections.defaultdict(list)
    for dataset_entry in data.get('datasets', []):
        for example in dataset_entry.get('examples', []):
            series_id = example.get('metadata_series_id', 'unknown_series')
            processed_data[series_id].append(example)
    return processed_data

def evaluate_series(series_examples):
    """
    Processes a single time series, adding per-example, per-agent evaluation metrics.
    Returns a list of examples with 'eval_<agent>_<metric>' fields.
    """
    processed_examples = []
    # Sort examples by time_index to ensure correct order for MASE calculations
    series_examples.sort(key=lambda x: x.get('metadata_time_index', 0))

    for example in series_examples:
        evaluated_example = example.copy() # example is a dict
        true_output = float(example['output'])
        input_series = json.loads(example['input']) # input is a string representation of a list

        # Identify all agents by their prediction fields
        agent_names = []
        for key in example.keys():
            if key.startswith('predict_'):
                agent_names.append(key.replace('predict_', ''))

        for agent_name in agent_names:
            prediction_key = f'predict_{agent_name}'
            if prediction_key in example:
                prediction = float(example[prediction_key])

                abs_error = abs(prediction - true_output)
                squared_error = (prediction - true_output)**2

                evaluated_example[f'eval_{agent_name}_abs_error'] = abs_error
                evaluated_example[f'eval_{agent_name}_squared_error'] = squared_error

                # Calculate MASE component for this individual prediction point
                if len(input_series) >= 2:
                    naive_baseline_errors_for_this_step = []
                    for j in range(1, len(input_series)):
                        naive_baseline_errors_for_this_step.append(
                            abs(input_series[j] - input_series[j-1])
                        )
                    current_naive_forecast_mae = np.mean(naive_baseline_errors_for_this_step)

                    if current_naive_forecast_mae == 0:
                        evaluated_example[f'eval_{agent_name}_mase_component'] = float('inf')
                    else:
                        evaluated_example[f'eval_{agent_name}_mase_component'] = abs_error / current_naive_forecast_mae
                else:
                    evaluated_example[f'eval_{agent_name}_mase_component'] = float('inf')

        processed_examples.append(evaluated_example)

    return processed_examples


def main(full_run=False):
    exp1_file = './full_method_out_exp1.json' if full_run else './mini_method_out_exp1.json'
    exp2_file = './full_method_out_exp2.json' if full_run else './mini_method_out_exp2.json'
    output_file = './full_eval_out.json' if full_run else './mini_eval_out.json'

    final_output = {
        'metadata': {
            'evaluation_name': 'Ensemble Forecast Accuracy and Robustness Evaluation',
            'description': 'Evaluates simple, static ensemble, and adaptive ensemble forecasting models on synthetic time series.',
            'metrics_descriptions': {
                'rmse': 'Root Mean Squared Error: sqrt( (1/n) * sum((P_i - Y_i)^2) )',
                'mae': 'Mean Absolute Error: (1/n) * sum(|P_i - Y_i|)',
                'mase': 'Mean Absolute Scaled Error: Ratio of MAE to in-sample naive (last-value) forecast MAE.'
            }
        },
        'metrics_agg': {},
        'datasets': [
            {
                'dataset': 'synthetic_time_series_forecasting', # Renamed from dataset_id to dataset
                'examples': [] # This will be populated later with individual examples
            }
        ]
    }

    print(f"Loading data from {exp1_file} and {exp2_file}...")
    data_exp1 = load_and_process_data(exp1_file)
    data_exp2 = load_and_process_data(exp2_file)

    # Combine data from both experiments, keyed by series_id
    # If a series_id appears in both, examples from exp2 will augment or overwrite exp1's examples
    # if they have the same time_index. For now, we assume distinct prediction fields.
    
    # We need to merge examples for each series. The 'examples' from exp2
    # will contain predictions from ensemble models that exp1 doesn't have.
    # We should ensure that for each (series_id, time_index) pair, we get *all* agent predictions.

    combined_series_data = collections.defaultdict(
        lambda: collections.defaultdict(dict)
    ) # series_id -> time_index -> example_data

    for series_id, examples in data_exp1.items():
        for example in examples:
            time_index = example.get('metadata_time_index')
            if time_index is not None:
                combined_series_data[series_id][time_index].update(example)
    
    for series_id, examples in data_exp2.items():
        for example in examples:
            time_index = example.get('metadata_time_index')
            if time_index is not None:
                combined_series_data[series_id][time_index].update(example)

    print("Evaluating series and collecting aggregate metrics...")
    all_predictions_by_agent_for_agg = collections.defaultdict(list)
    all_mase_components_by_agent_for_agg = collections.defaultdict(list)
    
    # Process each series to get evaluated examples and prepare for aggregate metrics
    for series_id, time_indexed_examples in combined_series_data.items():
        series_examples_list = list(time_indexed_examples.values())


        
        evaluated_examples_for_series = evaluate_series(series_examples_list)
        

        
        final_output['datasets'][0]['examples'].extend(evaluated_examples_for_series)

        # Collect data for aggregate metrics from these evaluated examples
        for example in evaluated_examples_for_series:
            for key, value in example.items():
                if key.startswith('predict_'):
                    agent_name = key.replace('predict_', '')
                    all_predictions_by_agent_for_agg[agent_name].append(float(value))
                if key.startswith('eval_') and key.endswith('_mase_component'):
                    agent_name = key.replace('eval_', '').replace('_mase_component', '')
                    if value is not None:
                        all_mase_components_by_agent_for_agg[agent_name].append(value)
    
    # Calculate global aggregate metrics for each agent
    global_actuals = []
    # Reconstruct global actuals in the same order as examples are processed
    # This assumes that the order of `combined_series_data.items()` is consistent
    # and that `series_examples_list` also preserves that order.
    # The `final_output['datasets'][0]['examples']` holds all examples in the order they were extended.
    for example in final_output['datasets'][0]['examples']:
        global_actuals.append(float(example['output']))


    for agent_name, predictions_list in all_predictions_by_agent_for_agg.items():
        if len(predictions_list) == len(global_actuals):
            rmse = calculate_rmse(predictions_list, global_actuals)
            mae = calculate_mae(predictions_list, global_actuals)
            mase = np.mean(all_mase_components_by_agent_for_agg[agent_name]) if all_mase_components_by_agent_for_agg[agent_name] else None
            
            final_output['metrics_agg'][f'{agent_name}_rmse'] = rmse
            final_output['metrics_agg'][f'{agent_name}_mae'] = mae
            final_output['metrics_agg'][f'{agent_name}_mase'] = mase

    print(f"Saving evaluation results to {output_file}...")
    with open(output_file, 'w') as f:
        json.dump(final_output, f, indent=2)
    print("Evaluation complete.")

if __name__ == "__main__":
    # Test with mini dataset first
    print("Running evaluation on mini dataset...")
    main(full_run=False)
    
    # Then run on full dataset
    print("\nRunning evaluation on full dataset...")
    main(full_run=True)
