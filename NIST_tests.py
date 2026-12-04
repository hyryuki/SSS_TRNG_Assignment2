from Entropy_calculation import quantize
import csv
import math
from scipy.special import gammaincc


#interval_files = ["keyboard_intervals_type_notepad.csv", "keyboard_intervals_type_notepad_2.csv", "keyboard_intervals_type_notepad_3.csv", 
#                    "keyboard_intervals_type_racer.csv", "keyboard_intervals_type_racer_2.csv", "keyboard_intervals_type_racer_3.csv", 
#                    "keyboard_intervals_type_gaming.csv", "keyboard_intervals_type_gaming_2.csv", "keyboard_intervals_type_gaming_3.csv", 
#                    "keyboard_intervals_type_holding_key.csv", "keyboard_intervals_type_holding_key_2.csv", "keyboard_intervals_type_holding_key_3.csv",
#                    ]
interval_files = ["keyboard_intervals_type_gamin_long.csv"]

def extract_lsb(quantized_intervals):
    bits = []

    for q_interval in quantized_intervals:
        bits.append(q_interval &1)

    return bits

def monobit(bits):
    n = len(bits)
    s_n = 0

    for bit in bits:
        x_i = 2 * bit - 1
        s_n += x_i

    s_obs = abs(s_n) / math.sqrt(n)

    p_value = math.erfc(s_obs / math.sqrt(2))

    return p_value

def frequency_block(bits, block_size):
    M = block_size
    n = len(bits)

    N = n // M

    chi_squared_sum = 0

    for i in range(N):
        block = bits[i*M:(i+1)*M]

        proportion_of_ones = sum(block) / len(block)
        squared_deviation = (proportion_of_ones - 0.5) ** 2

        chi_squared_sum += squared_deviation

    chi_sqaured_obs = 4 * M * chi_squared_sum

    p_value = gammaincc(N / 2, chi_sqaured_obs / 2)

    return p_value

def runs_test(bits):
    n = len(bits)
    pi = sum(bits) / n

    #prerequisite test
    tau = 2 / math.sqrt(n)
    if (abs(pi - 0.5) >= tau):
        print("Runs test not applicable: prerequisite failed")
        return 0.0
    else:
        v_n = 0
        x_prev = None
        for bit in bits:
            if bit != x_prev:
                x_prev = bit
                v_n += 1

    p_value = math.erfc(abs(v_n - 2*n*pi*(1-pi)) / (2 * math.sqrt(2*n) * pi * (1-pi)))

    return p_value


def main():

    test_results = []
    resolutions = [100, 10, 1, 0.1, 0.01]

    for file_path in interval_files:

        intervals = []

        with open(file_path, "r") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                intervals.append(float(row["interval_ms"]))

        for res in resolutions:
            quantized_intervals = quantize(intervals, res)
            bits = extract_lsb(quantized_intervals)

            p_value_mono = monobit(bits)

            if "holding_key" in file_path:
                block = 128
            else:
                block = 32
            p_value_block = frequency_block(bits, block)

            p_value_runs = runs_test(bits)

            test_results.append({
                "Experiment": file_path,
                "Resolution in ms": res,
                "Frequency (Monobit) Test P-value": p_value_mono,
                "Frequency Test within a Block P-value": p_value_block,
                "Runs Test P-value": p_value_runs,
                "Number of bits": len(bits),
            })
        
    with open("keyboard_interval_NIST_test_results_gaming_long.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=test_results[0].keys())
        writer.writeheader()
        writer.writerows(test_results)

if __name__ == "__main__":
    main()
