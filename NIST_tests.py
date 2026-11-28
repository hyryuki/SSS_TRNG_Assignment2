from Entropy_calculation import quantize
import csv
import math
from scipy.special import gammaincc


interval_files = ["keyboard_intervals_type_notepad.csv", "keyboard_intervals_type_racer.csv", 
                  "keyboard_intervals_type_gaming.csv", "keyboard_intervals_type_holding_key.csv",]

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
    for file_path in interval_files:

        intervals = []

        with open(file_path, "r") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                intervals.append(float(row["interval_ms"]))
                
        quantized_intervals = quantize(intervals, 0.1)
        bits = extract_lsb(quantized_intervals)

        print(f"{file_path} - Number of bits: {len(bits)}")
        p_value_mono = monobit(bits)
        print(f"P value of Monobit test is: {p_value_mono}")

        p_value_runs = runs_test(bits)
        print(f"P value of Runs test is: {p_value_runs}")

        if file_path == "keyboard_intervals_type_holding_key.csv":
            block = 128
        else:
            block = 32
        p_value_block = frequency_block(bits, block)
        print(f"P value of Frequency Test within a Block is: {p_value_block}")

if __name__ == "__main__":
    main()
