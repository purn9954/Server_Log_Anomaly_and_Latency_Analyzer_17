# server log analyzer program

import anlyze

FILE_PATH = "access.log"

def get_line_limit():
    while True:
        user_val = input("Enter number of log lines to analyze (e.g., 100): ")
        try:
            limit = int(user_val)
            if limit > 0:
                return limit
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def load_logs(filepath, limit):
    parsed_logs = []
    line_count = 0

    file = open(filepath, "r")
    for line in file:
        if line_count >= limit:
            break

        clean_line = line.strip()
        if clean_line == "":
            continue

        parts = clean_line.split()

        try:
            timestamp = parts[3].lstrip("[")
            url = parts[6]
            status_code = int(parts[8])
            latency = float(parts[-1])

            row = (timestamp, url, status_code, latency)
            parsed_logs.append(row)
            line_count = line_count + 1
        except (IndexError, ValueError):
            continue

    file.close()
    return parsed_logs

def main():
    max_lines = get_line_limit()
    server_logs = load_logs(FILE_PATH, max_lines)
    total_logs = anlyze.get_length(server_logs)

    if total_logs == 0:
        print("No valid log lines were parsed. Check your access.log format!")
        return

    # get latency list
    latencies = []
    for log in server_logs:
        latencies.append(log[3])

    sorted_latencies = anlyze.bubble_sort(latencies)

    # calculate stats
    mean_val = anlyze.calc_mean(latencies)
    std_val = anlyze.calc_std_dev(latencies, mean_val)
    p50 = anlyze.calc_percentile(sorted_latencies, 50)
    p95 = anlyze.calc_percentile(sorted_latencies, 95)
    p99 = anlyze.calc_percentile(sorted_latencies, 99)
    err_rate = anlyze.calc_error_rate(server_logs)
    iqr_upper_bound = anlyze.calc_iqr_upper_bound(sorted_latencies)

    # moving average
    if total_logs >= 5:
        window_size = 5
    else:
        window_size = total_logs
    sma_values = anlyze.calc_moving_average(latencies, window_size)

    # print summary
    print(f"\n=== SERVER LATENCY SUMMARY (First {total_logs} Logs) ===")
    print(f"Mean Latency   : {mean_val:.4f}")
    print(f"Median (P50)   : {p50:.4f}")
    print(f"Std Deviation  : {std_val:.4f}")
    print(f"P95 Latency    : {p95:.4f}")
    print(f"P99 Latency    : {p99:.4f}")
    print(f"Error Rate     : {err_rate:.2f}%")
    print(f"IQR Upper Limit: {iqr_upper_bound:.4f}")

    # check z-score anomalies
    print("\n=== ANOMALIES DETECTED (Z-SCORE > 3.0) ===")
    z_count = 0
    for log in server_logs:
        latency = log[3]
        z_score = anlyze.calc_z_score(latency, mean_val, std_val)
        if anlyze.get_abs(z_score) > 3.0:
            print(f"Time: {log[0]} | URL: {log[1]} | Status: {log[2]} | Latency: {latency} | Z-Score: {z_score:.2f}")
            z_count = z_count + 1
    if z_count == 0:
        print("None found.")

    # check iqr anomalies
    print("\n=== ANOMALIES DETECTED (IQR METHOD) ===")
    iqr_count = 0
    for log in server_logs:
        latency = log[3]
        if latency > iqr_upper_bound:
            print(f"Time: {log[0]} | URL: {log[1]} | Status: {log[2]} | Latency: {latency}")
            iqr_count = iqr_count + 1
    if iqr_count == 0:
        print("None found.")

    # print last 5 moving averages
    print(f"\n=== SIMPLE MOVING AVERAGE (Window = {window_size}, Last 5) ===")
    sma_len = anlyze.get_length(sma_values)
    if sma_len >= 5:
        start_idx = sma_len - 5
    else:
        start_idx = 0
    for i in range(start_idx, sma_len):
        print(f"Window {i + 1}: {sma_values[i]:.4f}")

main()
