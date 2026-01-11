import cv2
import matplotlib.pyplot as plt
import numpy as np

WIDTH, HEIGHT = 500, 500
img = cv2.imread("basket.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img = cv2.resize(img, (WIDTH, HEIGHT))
img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

def nothing(x):
    pass

cv2.namedWindow("Controls")
cv2.createTrackbar("Kernel size","Controls",1,16,nothing)

raw = np.array(img)
kernel_size = 1


while True:
    kernel_size = cv2.getTrackbarPos("Kernel size","Controls")
    kernel_size = max(1, kernel_size | 1)

    raw = img.copy()
    blurred = img.copy()

    offset = kernel_size // 2

    for i in range(offset, HEIGHT - offset):
        for j in range(offset, WIDTH - offset):
            region = raw[i-offset:i+offset+1, j-offset:j+offset+1]
            blurred[i, j] = np.mean(region)

    cv2.imshow("Cool img", blurred)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cv2.imshow("Og img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()