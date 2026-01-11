import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("basket.png")
img = cv2.resize(img, (500, 500))
original = img.copy()

while True:
    cv2.imshow("Color image", img)
    key = cv2.waitKey(0) &0xFF
    # BGR
    if key == ord('r'):
        img = original.copy()
        img[:,:,0] = 0
        img[:,:,1] = 0
    elif key == ord('g'):
        img = original.copy()
        img[:,:,0] = 0
        img[:,:,2] = 0
    elif key == ord('b'):
        img = original.copy()
        img[:,:,1] = 0
        img[:,:,2] = 0
    elif key == ord('o'):
        img = original.copy()
    else:
        break
cv2.destroyAllWindows()