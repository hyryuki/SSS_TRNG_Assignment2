from Entropy_calculation import quantize
import csv


interval_files = ["keyboard_intervals_type_notepad.csv", "keyboard_intervals_type_racer.csv", 
                  "keyboard_intervals_type_gaming.csv", "keyboard_intervals_type_holding_key.csv",]

def extract_lsb(quantized_intervals):
    bits = []

    for q_interval in quantized_intervals:
        bits.append(q_interval &1)

    return bits

#def monobit(bits):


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
        print(bits)

if __name__ == "__main__":
    main()
