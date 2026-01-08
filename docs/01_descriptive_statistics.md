# Descriptive Statistics for IT Specialists

Descriptive statistics helps us summarize and understand the behavior of our systems through data. In IT, this is crucial for **Observability**, **Performance Tuning**, and **Capacity Planning**.

## 1. Measures of Central Tendency

### Mean (Average)
*   **Definition:** The sum of all values divided by the count.
*   **IT Context:** Often used for "Average Response Time".
*   **⚠️ Danger:** Highly sensitive to outliers. A single 30-second timeout can skew the average of thousands of 100ms requests, giving a false sense of slowness.

### Median (50th Percentile)
*   **Definition:** The middle value when data is sorted.
*   **IT Context:** A more robust measure for "Typical User Experience". If the median latency is 150ms, it means 50% of your users are getting requests served in 150ms or less.

### Mode
*   **Definition:** The most frequent value.
*   **IT Context:** Useful for analyzing HTTP Status Codes (e.g., Mode = 200 OK) or identifying valid cache hits vs misses.

## 2. Measures of Variability (Dispersion)

### Range
*   **Definition:** Max Value - Min Value.
*   **IT Context:** The spread of your latency. High range indicates unstable system performance (jitter).

### Variance ($s^2$) & Standard Deviation ($s$)
*   **Definition:** How much data points deviate from the mean.
*   **IT Context:** Crucial for Load Balancing.
    *   **Low Std Dev:** Consistent performance (Predictable).
    *   **High Std Dev:** Erratic performance (Unpredictable).

## 3. Percentiles (The Gold Standard)

In Service Level Objectives (SLOs), averages are rarely used. We use percentiles.

*   **p50 (Median):** The typical experience.
*   **p95:** The experience of the slowest 5% of users. (Often the "tail latency").
*   **p99:** The experience of the slowest 1% of users.
*   **p99.9:** The "worst-case" scenario for almost everyone.

> **Rule of Thumb:** Optimizing p99 often yields better system stability than optimizing the average.

## 4. Visualization in Monitoring

*   **Histograms:** Best for visualizing the distribution of request latencies.
*   **Time Series:** Tracking CPU/Memory usage over time.
*   **Heatmaps:** identifying latency bands over time.
