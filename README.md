# Server Log Anomaly and Latency Analyzer

A simple Python tool to analyze server access logs, compute latency statistics, calculate HTTP error rates, and detect latency anomalies using pure Python math and statistics functions (without external math libraries).

## Team Details

**Project Title:** Server Log Anomaly and Latency Analyzer

| Member | Name | Roll No. | Enrollment No. | Class / Division |
| :--- | :--- | :--- | :--- | :--- |
| Team Member 1 | VADODARIYA PURN DINESHBHAI | 81 | 2601442081 | DA/CSE |
| Team Member 2 | VADHER YASHKUMAR UTTAMBHAI | 80 | 2601442080 | DA/CSE |
| Team Member 3 | THAKOR PIYUSH VIKRAMSINH | 79 | 2601442079 | DA/CSE |

## Features

- Parses timestamp, URL path, HTTP status code, and response latency from access logs
- Computes latency summary metrics:
  - Mean Latency
  - Median (P50), P95, and P99 Latency
  - Standard Deviation
  - HTTP Error Rate (status codes >= 400)
  - IQR Upper Limit
- Detects latency anomalies using two methods:
  - **Z-Score** (`|z| > 3.0`)
  - **IQR Method** (`latency > Q3 + 1.5 * IQR`)
- Calculates Simple Moving Average (SMA) for latency (window size of 5, or total log count if fewer than 5)

## Project Structure

- `main.py` — Entry point that prompts for the number of log lines to analyze, loads logs from `access.log`, and prints the summary, anomalies, and moving averages.
- `anlyze.py` — Pure Python statistics module (`bubble_sort`, `calc_mean`, `calc_std_dev`, `get_sqrt`, `calc_percentile`, `calc_iqr_upper_bound`, `calc_z_score`, `calc_moving_average`, `calc_error_rate`, `get_length`, `get_abs`).
- `dataset/access.log` — Sample server access log dataset (1,000 log lines).
- `docu/` — Supporting project documentation (`ne.odt`, `numerical_example.pdf`).

## Requirements

- Python 3.x (no third-party packages required)

## How to Run

`main.py` reads `access.log` from the current working directory (`FILE_PATH = "access.log"`). You can run it from the `dataset/` directory or copy `dataset/access.log` into the project root:

```bash
cd dataset
python3 ../main.py
```

When prompted, enter the number of log lines to analyze (for example, `100`):

```text
Enter number of log lines to analyze (e.g., 100): 100
```

