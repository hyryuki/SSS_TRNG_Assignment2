import csv
import math
from collections import Counter
from scipy.stats import entropy

def extract_lsb(quantized_intervals):
    bits = []

    for q_interval in quantized_intervals:
        bits.append(q_interval &1)

    return bits

def calculate_identical_pairs(bits):
    if len(bits) < 2:
        return 0.0

    identical = 0

    for i in range(len(bits) - 1):
        if bits[i] == bits[i + 1]:
            identical += 1

    return identical / (len(bits) - 1) * 100

def quantize(intervals, resolution):
    quantized_intervals = []

    for interval in intervals:
        quantized_interval = round(interval / resolution)
        quantized_intervals.append(quantized_interval)

    return quantized_intervals


def calculate_probabilities(intervals):
    probabilities = {}

    total = len(intervals)
    count_occurrences = Counter(intervals)
    
    for interval, count in count_occurrences.items():
        probabilities[interval] = count / total

    return probabilities


def calculate_shannon_entropy(probabilities):
    result = entropy(list(probabilities.values()), base=2)

    return result

def calculate_min_entropy(probabilities):
    max_probability = max(probabilities.values())
    result = -math.log2(max_probability)

    return result


def main():
    resolutions = [100, 10, 1, 0.1, 0.01]
    #interval_files = ["keyboard_intervals_type_notepad.csv", "keyboard_intervals_type_notepad_2.csv", "keyboard_intervals_type_notepad_3.csv", 
    #                  "keyboard_intervals_type_racer.csv", "keyboard_intervals_type_racer_2.csv", "keyboard_intervals_type_racer_3.csv", 
    #                  "keyboard_intervals_type_gaming.csv", "keyboard_intervals_type_gaming_2.csv", "keyboard_intervals_type_gaming_3.csv", 
    #                  "keyboard_intervals_type_holding_key.csv", "keyboard_intervals_type_holding_key_2.csv", "keyboard_intervals_type_holding_key_3.csv",
    #                  ]
    interval_files = ["keyboard_intervals_type_gamin_long.csv"]

    test_results = []

    for file in interval_files:

        intervals = []

        with open(file, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                intervals.append(float(row["interval_ms"]))

        for res in resolutions:
            quantized_intervals = quantize(intervals, res)
            probabilities = calculate_probabilities(quantized_intervals)
            shannon_entropy = calculate_shannon_entropy(probabilities)
            min_entropy = calculate_min_entropy(probabilities)

            bits = extract_lsb(quantized_intervals)
            binary_probabilities = calculate_probabilities(bits)

            binary_shannon = calculate_shannon_entropy(binary_probabilities)
            binary_min_entropy = calculate_min_entropy(binary_probabilities)
            identical_pairs = calculate_identical_pairs(bits)

            test_results.append({
                "Experiment": file.name,
                "Resolution in ms": res,
                "Shannon entropy": shannon_entropy,
                "Min-entropy": min_entropy,
                "Number of intervals": len(quantized_intervals),
                "Number of unique intervals": len(set(quantized_intervals)),
                "Binary Shannon entropy": binary_shannon,
                "Binary min-entropy": binary_min_entropy,
                "Identical adjacent pairs (%)": identical_pairs
            })

    with open("keyboard_interval_test_results_gaming_long.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=test_results[0].keys())
        writer.writeheader()
        writer.writerows(test_results)
    


if __name__ == "__main__":
    main()