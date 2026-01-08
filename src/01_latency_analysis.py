import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def analyze_latency():
    """
    Simulates and analyzes web server latency data.
    """
    print("--- 📊 IT System Latency Analysis ---")

    # 1. Generate Synthetic Data
    # Most requests are fast (Normal distribution centered at 100ms)
    fast_requests = np.random.normal(loc=100, scale=20, size=9500)
    
    # Some requests are slow due to GC pauses or DB locks (Normal centered at 800ms)
    slow_requests = np.random.normal(loc=800, scale=100, size=500)
    
    # Combined data
    latencies = np.concatenate([fast_requests, slow_requests])
    df = pd.DataFrame(latencies, columns=['latency_ms'])

    # 2. Calculate Statistics
    mean_val = df['latency_ms'].mean()
    median_val = df['latency_ms'].median()
    p95 = df['latency_ms'].quantile(0.95)
    p99 = df['latency_ms'].quantile(0.99)
    std_dev = df['latency_ms'].std()

    # 3. Output Results
    print(f"Total Requests: {len(df)}")
    print(f"Mean Latency:   {mean_val:.2f} ms (Misleadingly high due to outliers)")
    print(f"Median Latency: {median_val:.2f} ms (True typical experience)")
    print(f"Standard Dev:   {std_dev:.2f} ms (High variability)")
    print("-" * 30)
    print("Service Level Objectives (SLOs):")
    print(f"p95 Latency:    {p95:.2f} ms (95% of users see better than this)")
    print(f"p99 Latency:    {p99:.2f} ms (Tail latency)")

    # 4. Interpretation
    if mean_val > median_val * 2:
        print("\n⚠️  ALERT: Significant skewed distribution detected!")
        print("    Mean is much higher than Median. Investigate the 'long tail' of slow requests.")
    else:
        print("\n✅ System performance is relatively consistent.")

if __name__ == "__main__":
    # Check if libraries are installed, otherwise print instruction
    try:
        analyze_latency()
    except ImportError as e:
        print("Error: Missing libraries.")
        print("Please run: pip install numpy pandas matplotlib")
