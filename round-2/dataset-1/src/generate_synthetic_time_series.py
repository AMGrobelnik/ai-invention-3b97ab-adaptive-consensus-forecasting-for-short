import json
import numpy as np

def generate_series(series_id, length):
    # Choose pattern type
    patterns = ['random_walk', 'random_walk_drift', 'linear_trend', 'sinusoidal', 'ar1']
    pattern_type = np.random.choice(patterns)
    
    sigma_noise = float(np.random.uniform(0.5, 3.0))
    initial_value = float(np.random.uniform(-10.0, 10.0))
    
    # Generate base pattern
    values = np.zeros(length)
    values[0] = initial_value
    
    params = {
        "initial_value": initial_value,
        "sigma_noise": sigma_noise,
        "has_regime_shift": False,
        "shift_point": None,
        "shift_details": None
    }
    
    if pattern_type == 'random_walk':
        step_scale = float(np.random.uniform(0.1, 1.5))
        params["step_scale"] = step_scale
        noise = np.random.normal(0, step_scale, length)
        values = initial_value + np.cumsum(noise)
    elif pattern_type == 'random_walk_drift':
        step_scale = float(np.random.uniform(0.1, 1.5))
        drift = float(np.random.uniform(-0.5, 0.5))
        params["step_scale"] = step_scale
        params["drift"] = drift
        noise = np.random.normal(drift, step_scale, length)
        values = initial_value + np.cumsum(noise)
    elif pattern_type == 'linear_trend':
        slope = float(np.random.uniform(-0.5, 0.5))
        params["slope"] = slope
        t = np.arange(length)
        trend = initial_value + slope * t
        noise = np.random.normal(0, sigma_noise, length)
        values = trend + noise
    elif pattern_type == 'sinusoidal':
        amplitude = float(np.random.uniform(2.0, 15.0))
        frequency = float(np.random.uniform(0.05, 0.3))
        phase = float(np.random.uniform(0, 2 * np.pi))
        params["amplitude"] = amplitude
        params["frequency"] = frequency
        params["phase"] = phase
        t = np.arange(length)
        trend = initial_value + amplitude * np.sin(frequency * t + phase)
        noise = np.random.normal(0, sigma_noise, length)
        values = trend + noise
    elif pattern_type == 'ar1':
        phi = float(np.random.uniform(0.1, 0.95))
        c = float(np.random.uniform(-1.0, 1.0))
        params["phi"] = phi
        params["constant"] = c
        noise = np.random.normal(0, sigma_noise, length)
        val = initial_value
        for i in range(length):
            if i > 0:
                val = c + phi * val + noise[i]
            values[i] = val

    # Add Gaussian observation noise if not already added
    if pattern_type not in ['linear_trend', 'sinusoidal']:
        obs_noise = np.random.normal(0, sigma_noise, length)
        values += obs_noise

    # Regime shift inclusion (~30% probability)
    has_regime_shift = np.random.rand() < 0.3
    if has_regime_shift and length > 20:
        shift_point = int(np.random.randint(int(length * 0.25), int(length * 0.75)))
        params["has_regime_shift"] = True
        params["shift_point"] = shift_point
        
        # Apply regime shift to second half
        shift_type = np.random.choice(['slope_change', 'noise_change', 'level_jump'])
        if shift_type == 'slope_change':
            delta_slope = float(np.random.uniform(-1.0, 1.0))
            t_shift = np.arange(length - shift_point)
            values[shift_point:] += delta_slope * t_shift
            params["shift_details"] = {
                "old_param_name": "none",
                "old_param_value": 0.0,
                "new_param_name": "delta_slope",
                "new_param_value": delta_slope
            }
        elif shift_type == 'noise_change':
            new_sigma = float(np.random.uniform(4.0, 8.0))
            extra_noise = np.random.normal(0, new_sigma - sigma_noise, length - shift_point)
            values[shift_point:] += extra_noise
            params["shift_details"] = {
                "old_param_name": "sigma_noise",
                "old_param_value": sigma_noise,
                "new_param_name": "sigma_noise",
                "new_param_value": new_sigma
            }
        else:
            level_jump = float(np.random.uniform(-5.0, 5.0))
            values[shift_point:] += level_jump
            params["shift_details"] = {
                "old_param_name": "none",
                "old_param_value": 0.0,
                "new_param_name": "level_jump",
                "new_param_value": level_jump
            }

    data_points = [{"time": int(t), "value": float(v)} for t, v in enumerate(values)]
    
    series_obj = {
        "id": f"series_{series_id:03d}",
        "length": length,
        "pattern_type": pattern_type,
        "parameters": params,
        "data": data_points
    }
    return series_obj

def main():
    np.random.seed(42)
    num_series = 75
    dataset = []
    
    for i in range(num_series):
        length = int(np.random.randint(50, 201))
        series_obj = generate_series(i + 1, length)
        dataset.append(series_obj)
        
    output_path = "/ai-inventor/aii_data/runs/run_GT54FjbwWlQA/3_invention_loop/iter_2/gen_art/gen_art_dataset_1/data_out.json"
    with open(output_path, "w") as f:
        json.dump(dataset, f, indent=2)
    print(f"Successfully generated {num_series} time series and saved to {output_path}")

    # Also test moving average vs naive forecast as requested
    test_series = dataset[0]["data"]
    vals = [pt["value"] for pt in test_series]
    
    # Evaluation: 3-point moving average vs naive last value
    ma_errors = []
    naive_errors = []
    for i in range(3, len(vals)):
        actual = vals[i]
        naive_pred = vals[i-1]
        ma_pred = np.mean(vals[i-3:i])
        naive_errors.append((actual - naive_pred)**2)
        ma_errors.append((actual - ma_pred)**2)
        
    print(f"Test Series 0 MSE - Naive: {np.mean(naive_errors):.4f}, 3-pt MA: {np.mean(ma_errors):.4f}")

if __name__ == "__main__":
    main()
