import cv2, os #import opencv , os 
haar_file = "haarcascade_frontalface_default.xml" #store haarcascade algo
datasets = "datasets" #folder to store the readed images
sub_data = "santosh" #name of the person

path = os.path.join(datasets, sub_data) # stored path in sysytem
if not os.path.isdir(path):
    os.makedirs(path, exist_ok=True)
(width, height) = (130, 100)

face_cascade = cv2.CascadeClassifier(haar_file)
webcam =cv2.VideoCapture(0) #cam id

count= 1
while count<101: #read 100 images
    print(count)
    (_, img) = webcam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 4)
    for (x,y,w,h) in faces:
        cv2.rectangle(img, (x,y), (x+w,y+h),(255,0,0),2)
        face = gray[y:y + h, x:x +w]
        face_resize = cv2.resize(face, (width, height))
        cv2.imwrite("%s/%s.png" % (path,count), face_resize)
        count+=1

    cv2.imshow("openCV", img)
    key = cv2.waitKey(10)
    if key == 27:
        break
webcam.release()
cv2.destroyAllWindows()
