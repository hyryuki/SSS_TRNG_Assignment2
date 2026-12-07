import math
import numpy as np

bits = np.load("mic_noise_02_bits.npy")

p1 = float(bits.mean())
p0 = 1 - p1

shannon = -sum(p * math.log2(p) for p in (p0, p1) if p > 0)
min_entropy = -math.log2(max(p0, p1))

print(f"P(0) = {p0:.6f}, P(1) = {p1:.6f}")
print(f"Shannon entropy = {shannon:.9f} bits/symbol")
print(f"Min-entropy (frequency estimate) = {min_entropy:.9f} bits/symbol")

previous = bits[:-1]
following = bits[1:]

# 将 00、01、10、11 分别编码成 0、1、2、3
pairs = 2 * previous + following
n00, n01, n10, n11 = np.bincount(pairs, minlength=4)

print(f"00: {n00}, 01: {n01}, 10: {n10}, 11: {n11}")
print(f"上一位是 0 时，下一位是 1 的比例: {n01 / (n00 + n01):.6%}")
print(f"上一位是 1 时，下一位是 1 的比例: {n11 / (n10 + n11):.6%}")
print(f"相邻两位相同的比例: {(n00 + n11) / (bits.size - 1):.6%}")