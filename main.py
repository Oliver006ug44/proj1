import cv2
import numpy as np
import matplotlib.pyplot as plt

WIDTH, HEIGHT = 500, 200
img = cv2.imread("basket.png")
resized = cv2.resize(img, (500, 200))
resized = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
cv2.putText(resized, "Big basket", [int(WIDTH / 4 ), int(HEIGHT / 4)], cv2.FONT_HERSHEY_SIMPLEX, 2,(0, 0, 0), 2)
cv2.rectangle(resized, (30, 30), (100, 100), (0, 0, 255), 20)
cv2.circle(resized, center=[int(WIDTH / 4 ), int(HEIGHT / 4)], radius=10, color=(0, 0, 255), thickness=2)
cv2.arrowedLine(resized, (100, 100), (10, 10), (200, 0, 0), 10,)

plt.imshow(resized)
plt.show()