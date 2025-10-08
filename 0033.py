import cv2
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Read and convert to grayscale
image = cv2.imread("")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Step 2: Apply Gaussian Blur to remove noise
blurred = cv2.GaussianBlur(gray, (5, 5), 1.4)

# Step 3: Compute Gradients (Sobel Filters)
Gx = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=3)
Gy = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=3)

magnitude = np.hypot(Gx, Gy)
magnitude = magnitude / magnitude.max() * 255
direction = np.arctan2(Gy, Gx)

# Step 4: Non-Maximum Suppression
def non_max_suppression(magnitude, direction):
    M, N = magnitude.shape
    Z = np.zeros((M, N), dtype=np.float32)
    angle = direction * 180. / np.pi
    angle[angle < 0] += 180

    for i in range(1, M-1):
        for j in range(1, N-1):
            q = 255
            r = 255
            
            # Angle 0
            if (0 <= angle[i,j] < 22.5) or (157.5 <= angle[i,j] <= 180):
                q = magnitude[i, j+1]
                r = magnitude[i, j-1]
            # Angle 45
            elif (22.5 <= angle[i,j] < 67.5):
                q = magnitude[i+1, j-1]
                r = magnitude[i-1, j+1]
            # Angle 90
            elif (67.5 <= angle[i,j] < 112.5):
                q = magnitude[i+1, j]
                r = magnitude[i-1, j]
            # Angle 135
            elif (112.5 <= angle[i,j] < 157.5):
                q = magnitude[i-1, j-1]
                r = magnitude[i+1, j+1]

            if (magnitude[i,j] >= q) and (magnitude[i,j] >= r):
                Z[i,j] = magnitude[i,j]
            else:
                Z[i,j] = 0
    return Z

nms = non_max_suppression(magnitude, direction)

# Step 5: Double Thresholding
lowThreshold = 50
highThreshold = 100
strong = 255
weak = 75

res = np.zeros_like(nms)
strong_i, strong_j = np.where(nms >= highThreshold)
weak_i, weak_j = np.where((nms >= lowThreshold) & (nms < highThreshold))

res[strong_i, strong_j] = strong
res[weak_i, weak_j] = weak

# Step 6: Edge Tracking by Hysteresis
def hysteresis(img, weak, strong=255):
    M, N = img.shape
    for i in range(1, M-1):
        for j in range(1, N-1):
            if img[i,j] == weak:
                if ((img[i+1, j-1] == strong) or (img[i+1, j] == strong) or (img[i+1, j+1] == strong)
                    or (img[i, j-1] == strong) or (img[i, j+1] == strong)
                    or (img[i-1, j-1] == strong) or (img[i-1, j] == strong) or (img[i-1, j+1] == strong)):
                    img[i,j] = strong
                else:
                    img[i,j] = 0
    return img

final_edges = hysteresis(res, weak, strong)

# Step 7: Show results
plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.title("Original Image")
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.axis('off')

plt.subplot(1,2,2)
plt.title("Canny Edge Detection (Manual)")
plt.imshow(final_edges, cmap='gray')
plt.axis('off')

plt.show()
