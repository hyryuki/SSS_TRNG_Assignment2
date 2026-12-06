import math
from collections import Counter
from scipy.stats import entropy
from scipy.special import gammaincc

class CalculateEntropy():
    def __init__(self):
        pass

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

class CalculateNISTTests():
    def __init__(self):
        pass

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