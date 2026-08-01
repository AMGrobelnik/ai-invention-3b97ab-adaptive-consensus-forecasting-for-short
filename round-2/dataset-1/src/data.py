import json
import numpy as np
import os

def generate_series(series_id, length):
    patterns = ['random_walk', 'random_walk_drift', 'linear_trend', 'sinusoidal', 'ar1']
    pattern_type = np.random.choice(patterns)
    sigma_noise = float(np.random.uniform(0.5, 3.0))
    initial_value = float(np.random.uniform(-10.0, 10.0))
    values = np.zeros(length)
    values[0] = initial_value

    if pattern_type == 'random_walk':
        step_scale = float(np.random.uniform(0.1, 1.5))
        noise = np.random.normal(0, step_scale, length)
        values = initial_value + np.cumsum(noise)
    elif pattern_type == 'random_walk_drift':
        step_scale = float(np.random.uniform(0.1, 1.5))
        drift = float(np.random.uniform(-0.5, 0.5))
        noise = np.random.normal(drift, step_scale, length)
        values = initial_value + np.cumsum(noise)
    elif pattern_type == 'linear_trend':
        slope = float(np.random.uniform(-0.5, 0.5))
        t = np.arange(length)
        trend = initial_value + slope * t
        noise = np.random.normal(0, sigma_noise, length)
        values = trend + noise
    elif pattern_type == 'sinusoidal':
        amplitude = float(np.random.uniform(2.0, 15.0))
        frequency = float(np.random.uniform(0.05, 0.3))
        phase = float(np.random.uniform(0, 2 * np.pi))
        t = np.arange(length)
        trend = initial_value + amplitude * np.sin(frequency * t + phase)
        noise = np.random.normal(0, sigma_noise, length)
        values = trend + noise
    elif pattern_type == 'ar1':
        phi = float(np.random.uniform(0.1, 0.95))
        c = float(np.random.uniform(-1.0, 1.0))
        noise = np.random.normal(0, sigma_noise, length)
        val = initial_value
        for i in range(length):
            if i > 0:
                val = c + phi * val + noise[i]
            values[i] = val
    if pattern_type not in ['linear_trend', 'sinusoidal']:
        obs_noise = np.random.normal(0, sigma_noise, length)
        values += obs_noise
    has_regime_shift = np.random.rand() < 0.3
    if has_regime_shift and length > 20:
        shift_point = int(np.random.randint(int(length * 0.25), int(length * 0.75)))
        shift_type = np.random.choice(['slope_change', 'noise_change', 'level_jump'])
        if shift_type == 'slope_change':
            delta_slope = float(np.random.uniform(-1.0, 1.0))
            t_shift = np.arange(length - shift_point)
            values[shift_point:] += delta_slope * t_shift
        elif shift_type == 'noise_change':
            new_sigma = float(np.random.uniform(4.0, 8.0))
            extra_noise = np.random.normal(0, new_sigma - sigma_noise, length - shift_point)
            values[shift_point:] += extra_noise
        else:
            level_jump = float(np.random.uniform(-5.0, 5.0))
            values[shift_point:] += level_jump
    split_idx = int(length * 0.8)
    history = values[:split_idx].tolist()
    target = float(values[-1])
    example = {
        "input": json.dumps(history),
        "output": str(target),
        "metadata_series_id": f'series_{series_id:03d}',
        "metadata_pattern_type": pattern_type,
        "metadata_length": length,
        "metadata_sigma_noise": sigma_noise,
        "metadata_has_regime_shift": has_regime_shift
    }
    return example
def main():
    np.random.seed(42)
    num_series = 75
    examples = [generate_series(i + 1, int(np.random.randint(50, 201))) for i in range(num_series)]

    full_data = {"datasets": [{"dataset": "synthetic_time_series_forecasting", "examples": examples}]}
    preview_data = {"datasets": [{"dataset": "synthetic_time_series_forecasting", "examples": examples[:10]}]}
    mini_data = {"datasets": [{"dataset": "synthetic_time_series_forecasting", "examples": examples[:3]}]}

    base_dir = '/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_dataset_1'
    with open(base_dir + '/full_data_out.json', 'w') as f: json.dump(full_data, f, indent=2)
    with open(base_dir + '/preview_data_out.json', 'w') as f: json.dump(preview_data, f, indent=2)
    with open(base_dir + '/mini_data_out.json', 'w') as f: json.dump(mini_data, f, indent=2)
    print('Generated successfully')
if __name__ == '__main__': main()
