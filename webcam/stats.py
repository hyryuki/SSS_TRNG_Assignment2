import numpy as np
import matplotlib.pyplot as plt

# Results from 1 frame
frames = np.load("result/webcam_frames.npy")
frame = frames[-1]

# Mean and std
for i, color in enumerate(["Blue", "Green", "Red"]):
    channel = frame[:, :, i]

    mean = np.mean(channel)
    std = np.std(channel)

    print(f"{color}: Mean={mean:.2f}, Std={std:.2f}")

# Count of last bit zeros and ones (is there a preference for 0 or 1 in the last bit of pixel values?) 
for i, color in enumerate(["Blue", "Green", "Red"]):
    channel = frames[-1][:, :, i]

    bits = channel & 1

    zeros = np.count_nonzero(bits == 0)
    ones = np.count_nonzero(bits == 1)

    print(f"{color}:")
    print(f"  Zeros: {zeros}")
    print(f"  Ones: {ones}")
    print(f"  Proportion of ones: {np.mean(bits):.4f}")
    
# Plot intensity distribution for each colour channel
colors = ('b', 'g', 'r')

for i, color in enumerate(colors):
    plt.hist(
        frame[:, :, i].flatten(),
        bins=256,
        range=(0, 256),
        alpha=0.5,
        color=color
    )

plt.xlabel("Pixel intensity")
plt.ylabel("Frequency")
plt.title("Webcam pixel intensity distribution")
plt.show()