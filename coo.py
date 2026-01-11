import cv2
import numpy as np
import matplotlib.pyplot as plt


img = cv2.imread("basket.png")
img = cv2.resize(img, (100, 100))
raw = np.array(img)
kernel_size = 1

for i in range(100):
    for j in range(100):
        img[i, j] = np.mean(raw[i:i + kernel_size, j:j + kernel_size])


plt.imshow(img)
plt.show()