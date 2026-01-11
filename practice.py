import cv2
import numpy as np
import matplotlib.pyplot as plt

WIDTH, HEIGHT = 500, 200
img = cv2.imread('basket.png')
converted = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
converted = cv2.resize(converted, (WIDTH, HEIGHT))
text = cv2.putText(converted, "Hello, world", [int(WIDTH / 2), int(HEIGHT / 2)], cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 0, 0), 1)
circle = cv2.circle(converted, (200, 100), 50, (200, 200, 0), 5, 2)
plt.imshow(converted)
plt.title("Basket image")
plt.show()