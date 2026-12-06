import math

import numpy as np
from entropy_calculation import CalculateEntropy as ce
from entropy_calculation import CalculateNISTTests as cnist
import os
# Get the list of all files and directories
path = "C:/Users/yukyu/Desktop/SSS/SSS_TRNG_Assignment2/webcam/result/"
dir_list = os.listdir(path)
byte_files = []
for file in dir_list:
    if "generated_bytes_setup" in file:
        byte_files.append(file)

setup_names = {
    "setup1": "Covered",
    "setup2": "Covered with post-it",
    "setup3": "Static person",
    "setup4": "Moving person"
}

test_results = []


for byte_file in byte_files:
    path = f"webcam/result/{byte_file}"
    byte_values = np.load(path)

    # Extract setup and run from filename
    filename = byte_file.replace("generated_bytes_", "").replace(".npy", "")
    parts = filename.split(".")

    setup = parts[0]
    run = int(parts[1]) if len(parts) > 1 else 1

    experiment_name = setup_names[setup]

    # Convert bytes into individual bits
    all_bits = np.unpackbits(byte_values)

    # Calculate adjacent bit pairs
    previous = all_bits[:-1]
    following = all_bits[1:]
    pairs = 2 * previous + following
    n00, n01, n10, n11 = np.bincount(pairs, minlength=4)

    identical_pairs = (n00 + n11) / (all_bits.size - 1) * 100

    # Calculate entropy
    probabilities = ce.calculate_probabilities(all_bits)
    shannon_entropy = ce.calculate_shannon_entropy(probabilities)
    min_entropy = ce.calculate_min_entropy(probabilities)

    # Print LaTeX table row
    # print(
    #     f"{experiment_name} & {run} & {len(all_bits)} & "
    #     f"{len(np.unique(byte_values))} & "
    #     f"{shannon_entropy:.6f} & {min_entropy:.6f} & "
    #     f"{identical_pairs:.2f} \\\\"
    # )

    # test_results.append({
    #     "Setup": experiment_name,
    #     "Run": run,
    #     "Shannon entropy": shannon_entropy,
    #     "Min-entropy": min_entropy,
    #     "Number of bits": len(all_bits),
    #     "Number of unique bytes": len(np.unique(byte_values)),
    #     "Identical pairs (%)": identical_pairs
    # })

    nist_test_counts = {
        "monobit": {
            "setup1": 0,
            "setup2": 0,
            "setup3": 0,
            "setup4": 0
        },
        "runs": {
            "setup1": 0,
            "setup2": 0,
            "setup3": 0,
            "setup4": 0
        },
        "frequency_block": {
            "setup1": 0,
            "setup2": 0,
            "setup3": 0,
            "setup4": 0
        }
    }
    
for byte_file in byte_files:
    path = f"webcam/result/{byte_file}"
    byte_values = np.load(path)
    keep = np.r_[True, byte_values[1:] != byte_values[:-1]]   # drop consecutive repeats
    byte_values = byte_values[keep]
    all_bits = np.unpackbits(byte_values).astype(np.int64)
    
    if "setup1" in byte_file:
        setup = "setup1"
    elif "setup2" in byte_file:
        setup = "setup2"
    elif "setup3" in byte_file:
        setup = "setup3"
    elif "setup4" in byte_file:
        setup = "setup4"
    # Convert bytes into individual bits
    all_bits = np.unpackbits(byte_values).astype(np.int64)
    
    monobit_p_value = cnist.monobit(all_bits)
    frequency_block_p_value = cnist.frequency_block(all_bits, block_size=100)
    run_test_p_value = cnist.runs_test(all_bits)
    

    if monobit_p_value > 0.01:
        nist_test_counts["monobit"][setup] += 1
    
    if frequency_block_p_value > 0.01:
        nist_test_counts["frequency_block"][setup] += 1

    if run_test_p_value > 0.01:
        nist_test_counts["runs"][setup] += 1
    
total_runs = 3  # or whatever number of runs each setup has

for setup in ["setup1", "setup2", "setup3", "setup4"]:
    print(
        f"{setup}: "
        f"Monobit {nist_test_counts['monobit'][setup]}/{total_runs}, "
        f"Frequency Block {nist_test_counts['frequency_block'][setup]}/{total_runs}, "
        f"Runs Test {nist_test_counts['runs'][setup]}/{total_runs}"
    )