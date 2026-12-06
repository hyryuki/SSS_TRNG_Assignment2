# Algorithm by Tsai et al.
import numpy as np

frames = np.load("webcam/result/webcam_frames.npy")

h, w = frames[0].shape[:2] # (480, 640) (y, x)

print(h,w)
# Step a: convert RBG into one integer
def get_pixel_color(R, G, B):
    color = (R << 16) + (G << 8) + B
    return int(color)

# Get the 8 neighboring pixels
def get_neighbors(initial_pixel):
    neighbors = []
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dy == 0 and dx == 0:
                continue
            neighbor = (initial_pixel[0] + dy, initial_pixel[1] + dx)
            neighbors.append(neighbor)
    return neighbors

# Get the mean of all 9 pixels
def get_mean_color(initial_pixel, frame):
    total_color_initial_pixels = []
    total_9_pixels = [initial_pixel] + get_neighbors(initial_pixel)
    for pixel in total_9_pixels:
        B, G, R = (
            int(frame[pixel][0]), 
            int(frame[pixel][1]), 
            int(frame[pixel][2])
        )
        color_neighbors = get_pixel_color(R, G, B)
        total_color_initial_pixels.append(color_neighbors)
    return sum(total_color_initial_pixels)/len(total_color_initial_pixels)

# Step b: get current_pixel from the initial pixel
def get_current_pixel(initial_pixel, frame):
    mean_color = get_mean_color(initial_pixel, frame)
    x = mean_color % (w/2) + w/4
    y = mean_color % (h/2) + h/4
    new_initial_pixel = (int(y), int(x))
    return new_initial_pixel

# Step c: get random bit using lsb 
def get_lsb(B, G, R, B1, G1, R1, B2, G2, R2):
    bit = 1 & (B ^ G ^ R ^ B1 ^ G1 ^ R1 ^ B2 ^ G2 ^ R2)
    return str(bit)

# Step d: get new coordinates 
def get_new_pixel(B, G, R, y, x):
    x_new = (((R ^ x) << 4) ^ (G ^ y)) % w
    y_new = (((G ^ x) << 4) ^ (B ^ y)) % h
    return y_new, x_new

def generate_byte(frame, current_pixel, B1, G1, R1, B2, G2, R2):
    # For byte generation
    byte = ""
    
    for i in range(8):
        print(f"\n{'='*45}")
        print(f"ITERATION {i + 1}/8")
        print(f"{'='*45}")    
        y, x = current_pixel
        print(f"Current coordinates (x, y): ({x}, {y})")
        # Retrieve BGR at current(y,x)
        B, G, R = (
            int(frame[current_pixel][0]), 
            int(frame[current_pixel][1]), 
            int(frame[current_pixel][2])
        )
        print(f"Current pixel BGR:          B={B}, G={G}, R={R}")
        # Step c: generate bit
        bit = get_lsb(B, G, R, B1, G1, R1, B2, G2, R2)
        byte += bit
        
        # Step d: update B1, G1, R1
        print(f"\nPrevious pixel (B1,G1,R1):  {B1}, {G1}, {R1}")
        B1, G1, R1 = B, G, R
        
        print(f"Previous pixel (B2,G2,R2):    {B2}, {G2}, {R2}")

        print(f"\nGenerated bit:              {bit}")
        print(f"Byte so far:                {byte}")
        
        # If not the last iteration, generate new coordinates:
        if i < 7:
            new_y, new_x = get_new_pixel(B, G, R, y, x)   
            # Update current pixel 
            current_pixel = (new_y, new_x)
            
            print(f"\nNext coordinates (x, y):    ({new_x}, {new_y})")
        
        else:
            # If last iteration, then update B2, G2, R2
            print(f"Last iteration reached: i = {i}")    
            B2, G2, R2 = B, G, R
            print(f"Updated (B2,G2,R2):   {B2}, {G2}, {R2}")
            print("\nByte completed!")
            print(f"Final byte:                 {byte}")
            print(f"Byte length:                {len(byte)}")
        # Runs for 8 times (8 bits = 1 byte)
    return byte, B1, G1, R1, B2, G2, R2

initial_pixel = (h // 2, w // 2)
bytes_in_frames = []
# For the first iteration
B1 = G1 = R1 = 0
B2 = G2 = R2 = 0
for frame_index, frame in enumerate(frames):
    print(f"\n{'='*45}")
    print(f"FRAME: {frame_index + 1}/{len(frames)}")
    print(f"{'='*45}")

    current_pixel = get_current_pixel(initial_pixel, frame)
    byte, B1, G1, R1, B2, G2, R2 = generate_byte(frame, current_pixel, B1, G1, R1, B2, G2, R2)
    bytes_in_frames.append(byte)

# print(bytes_in_frames)
# print(len(bytes_in_frames))
