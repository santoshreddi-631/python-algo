import cv2

img = cv2.imread('Leonardo_Ai_Thumbnail.png')#reading an image for dir

cv2.imwrite("newlogo.png" , img) #saving the read image in a another name

cv2.imshow("PS LOGO" , img) #display image
cv.waitkey(0)

cv2.destroyAllWindows()

