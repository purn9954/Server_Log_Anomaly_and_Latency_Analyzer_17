# math and statistics functions without built-in libraries

def get_length(data):
    count = 0
    for item in data:
        count = count + 1
    return count

def get_abs(number):
    if number < 0:
        return -number
    else:
        return number

def get_sqrt(number):
    if number <= 0:
        return 0.0
    guess = number / 2.0
    for i in range(25):
        guess = (guess + (number / guess)) / 2.0
    return guess

def bubble_sort(data):
    arr = []
    for item in data:
        arr.append(item)

    n = get_length(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp
    return arr

def calc_mean(data):
    total = 0.0
    n = get_length(data)
    if n == 0:
        return 0.0
    for x in data:
        total = total + x
    avg = total / n
    return avg

def calc_std_dev(data, mean):
    n = get_length(data)
    if n == 0:
        return 0.0
    total = 0.0
    for x in data:
        diff = x - mean
        total = total + (diff * diff)
    variance = total / n
    result = get_sqrt(variance)
    return result

def calc_percentile(sorted_data, p):
    n = get_length(sorted_data)
    if n == 0:
        return 0.0
    pos = (p / 100.0) * (n - 1)
    low = int(pos)
    high = low + 1
    frac = pos - low

    if high >= n:
        return sorted_data[low]
    val = sorted_data[low] + frac * (sorted_data[high] - sorted_data[low])
    return val

def calc_iqr_upper_bound(sorted_data):
    q1 = calc_percentile(sorted_data, 25)
    q3 = calc_percentile(sorted_data, 75)
    iqr = q3 - q1
    limit = q3 + (1.5 * iqr)
    return limit

def calc_z_score(value, mean, std_dev):
    if std_dev == 0:
        return 0.0
    z = (value - mean) / std_dev
    return z

def calc_moving_average(data, window_size):
    n = get_length(data)
    sma_list = []
    for i in range(n - window_size + 1):
        w_sum = 0.0
        for j in range(window_size):
            w_sum = w_sum + data[i + j]
        avg = w_sum / window_size
        sma_list.append(avg)
    return sma_list

def calc_error_rate(logs):
    total = get_length(logs)
    if total == 0:
        return 0.0
    errors = 0
    for log in logs:
        if log[2] >= 400:
            errors = errors + 1
    rate = (errors / total) * 100.0
    return rate
