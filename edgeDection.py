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
cv2.createTrackbar("Mode","Controls",0,3,nothing)
raw = np.array(img)
kernel_size = 1



while True:
    raw = cv2.GaussianBlur(img, (kernel_size, kernel_size), 0)
    raw = cv2.medianBlur(img, kernel_size)
    kernel_size = cv2.getTrackbarPos("Kernel size","Controls")
    kernel_size = max(1, kernel_size | 1)
    mode = cv2.getTrackbarPos("Mode","Controls")
    output = None
    if mode == 0:
        output = cv2.convertScaleAbs(raw)
    elif mode == 1:
        sobel = cv2.Sobel(raw, cv2.CV_8U, 1, 0, ksize=kernel_size)
        output = cv2.convertScaleAbs(sobel)
    elif mode == 2:
        lap = cv2.Laplacian(raw, cv2.CV_8U, ksize=kernel_size)
        output = cv2.convertScaleAbs(lap)
    elif mode == 3:
        can = cv2.Canny(raw, 50, 150)
        output = cv2.convertScaleAbs(can)

    cv2.imshow("Cool img", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cv2.imshow("Og img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()