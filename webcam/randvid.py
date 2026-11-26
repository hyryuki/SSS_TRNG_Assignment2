import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
import time

cap = cv.VideoCapture(0)

# Turn off auto exposure
success = cap.set(cv.CAP_PROP_AUTO_EXPOSURE, 0)
warm_up_time = 5  # seconds
collection_time = 300  # 5 minutes 
frames = []
timestamps = []
start_time = time.time()

print("Set successful:", success)
print("Auto exposure:", cap.get(cv.CAP_PROP_AUTO_EXPOSURE))
print("Exposure:", cap.get(cv.CAP_PROP_EXPOSURE))

if not cap.isOpened():
    print("Cannot open camera")
    exit()
while time.time() - start_time < warm_up_time + collection_time:
    # Capture frame-by-frame
    ret, frame = cap.read()
    
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
    
    elapsed_time = time.time() - start_time
    if elapsed_time >= warm_up_time:
        # Collect frames after warm-up time
        frames.append(frame)
        timestamps.append(time.perf_counter())
        
    # Display the resulting frame
    cv.imshow('frame', frame)
    
    # Press q to exit
    if cv.waitKey(1) == ord('q'):
        break

# When everything done, release the capture
cap.release()
cv.destroyAllWindows()

# Stats
# prev = frames[-2]
# curr = frames[-1]
# print("Number of collected frames:", len(frames))
# diff = curr.astype(int) - prev.astype(int)
# print(f"Shape of difference: {diff.shape}")                 # same shape as a frame
# print(f"Number of changed pixels: {np.count_nonzero(diff)}")     # how many values changed
# print(f"Total number of pixels: {diff.size}")                  # total number of values
# print(f"Range of changes: {diff.min()} to {diff.max()}")     # size of the changes
# print(f"Mean of prev: {prev.mean()}, Mean of curr: {curr.mean()}")  # mean pixel value
# print(np.mean(diff, axis=(0, 1)))   # mean change per channel (B, G, R)
# print(np.percentile(np.abs(diff), [50, 90, 99, 99.9]))
# flips = (curr & 1) != (prev & 1)   # True where the LSB changed
# print(f"Mean of flipped bits: {np.mean(flips)}")

identical_frames = 0
different_frames = 0

for i in range(1, len(frames)):
    if np.array_equal(frames[i], frames[i - 1]):
        identical_frames += 1
    else:
        different_frames += 1

print("Identical consecutive frames:", identical_frames)
print("Different consecutive frames:", different_frames)
print("Duplicate percentage:",
      identical_frames / (len(frames) - 1) * 100)
intervals = np.diff(timestamps)
np.save("webcam/result/webcam_frames.npy", np.array(frames))
print("webcam_frames.npy successfully saved")
# frames = np.load("result/webcam_frames.npy")