import cv2
import numpy as np
import os
from handtracking import HandtrackModule as htm

brushThickness= 15
eraserThickness= 50
folderPath= "Header"
mylist= os.listdir(folderPath)
print(mylist)
overlay=[]
for imPath in mylist:
    image=cv2.imread(f'{folderPath}/{imPath}')
    overlay.append(image)
print(len(overlay))
header= overlay[1]
drawclr=(255,0,255)
cap=cv2.VideoCapture(0)
cap.set(3,1280)
cap.set(4,720)


detector= htm.handDetector(min_det_conf=0.75)
xp,yp=0,0
imgcanvas= np.zeros((720,1280,3),np.uint8)
while True:
    success,img=cap.read()
    img=cv2.flip(img,1)

    #find landmarks nd check which fingers are up
    img = detector.handtrack(img)
    lmlist=detector.findposition(img,draw=False)
    if len(lmlist)!=0:
        #print(lmlist)
        x1,y1=lmlist[8][1:]
        x2,y2=lmlist[12][1:]

        fingers=detector.fingersup()
        #print(fingers)
        if fingers[1] and fingers[2]:
            xp,yp=0,0
            print("Selection Mode")
            
            if y1 < 125:
                if 480 < x1 < 570:
                    header = overlay[1]  # Pink
                    drawclr=(255,0,255)
                elif 570 < x1 < 660:
                    header = overlay[2]  # Orange
                    drawclr=(0, 140, 255)
                elif 660 < x1 < 750:
                    header = overlay[3]  # Yellow
                    drawclr=(0,255,255)
                elif 750 < x1 < 835:
                    header = overlay[4]  # Blue
                    drawclr=(255,165,0)
                elif 1150 < x1 < 1240:
                    header = overlay[5]  # Eraser
                    drawclr=(0,0,0)
            cv2.rectangle(img,(x1,y1-25),(x2,y2+25 ),drawclr,cv2.FILLED)        
        if fingers[1] and fingers[2]==False:
            print("Drawing Mode")
            cv2.circle(img,(x1,y1),15,drawclr,cv2.FILLED)
            if xp==0 and yp==0:
                xp,yp=x1,y1

            if drawclr==(0,0,0):
                cv2.line(img,(xp,yp),(x1,y1),drawclr,eraserThickness)
                cv2.line(imgcanvas,(xp,yp),(x1,y1),drawclr,eraserThickness)
            else:
                cv2.line(img,(xp,yp),(x1,y1),drawclr,brushThickness)
                cv2.line(imgcanvas,(xp,yp),(x1,y1),drawclr,brushThickness)
            xp,yp=x1,y1

    imgGray=cv2.cvtColor(imgcanvas,cv2. COLOR_BGR2GRAY) 
    _, imginv=cv2.threshold(imgGray,50,255,cv2.THRESH_BINARY_INV)
    imginv=cv2.cvtColor(imginv,cv2.COLOR_GRAY2BGR)
    img=cv2.bitwise_and(img,imginv)
    img=cv2.bitwise_or(img,imgcanvas)

    img[0:119,0:1280]=header
    #img=cv2.addWeighted(img,0.5,imgcanvas,0.5,0)
    cv2.imshow("Image",img)
    #cv2.imshow("Image",imgcanvas)
    cv2.waitKey(1)