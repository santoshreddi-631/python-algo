import cv2

img = cv2.imread("newlogo.png")

grayimg = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY) #color to gray

thresimg = cv2.threshold(grayimg , 50,255,cv2.THRESH_BINARY)[1]

cv2.imwrite("threshldimage1.jpg", thresimg)
