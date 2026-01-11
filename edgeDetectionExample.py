import cv2
import numpy as np

def nothing(x):
    pass
image=cv2.imread("basket.png")
image=cv2.resize(image,(500,500))
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

cv2.namedWindow("Controls")

cv2.createTrackbar("Gaussian Blur","Controls",1,15,nothing)
cv2.createTrackbar("Median Kernel","Controls",1,15,nothing)
cv2.createTrackbar("Canny Min","Controls",50,255,nothing)
cv2.createTrackbar("Canny Max","Controls",150,255,nothing)
cv2.createTrackbar("Mode","Controls",0,3,nothing)

'''
0-Original
1-Sobel
2-Laplacian
3-Canny
'''
while True:
    gk=cv2.getTrackbarPos("Gaussian Blur","Controls")
    mk=cv2.getTrackbarPos("Median Kernel","Controls")
    cmin=cv2.getTrackbarPos("Canny Min","Controls")
    cmax=cv2.getTrackbarPos("Canny Max","Controls")
    mode=cv2.getTrackbarPos("Mode","Controls")

    gk=max(1,gk|1)
    mk=max(1,mk|1)

    blurred=cv2.GaussianBlur(gray,(gk,gk),0)
    blurred=cv2.medianBlur(blurred,mk)
    output = None
    if mode==0:
        output=gray
    elif mode==1:
        sobelx=cv2.Sobel(blurred,cv2.CV_64F,1,0,ksize=3)
        sobelY=cv2.Sobel(blurred,cv2.CV_64F,0,1,ksize=3)
        output=cv2.convertScaleAbs(sobelx+sobelY)
    elif mode==2:
        laplacian=cv2.Laplacian(blurred,cv2.CV_64F)
        output=cv2.convertScaleAbs(laplacian)
    elif mode==3:
        output=cv2.Canny(blurred,cmin,cmax)
    cv2.imshow("Original",image)
    cv2.imshow("Processed Op",output)
    if cv2.waitKey(1) &0xFF==27:
        break
cv2.destroyAllWindows()