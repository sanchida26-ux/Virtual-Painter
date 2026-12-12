import cv2
import mediapipe as mp
import numpy as np
import time
class handDetector():
    def __init__(self,mode=False,max_h=2,min_det_conf=0.5,min_trac_conf=0.5):
        self.mode=mode
        self.max_h=max_h
        self.min_det_conf=min_det_conf
        self.min_trac_conf=min_trac_conf

        self.mphands= mp.solutions.hands
        self.hands=self.mphands.Hands(static_image_mode=self.mode,
    max_num_hands=self.max_h,
    min_detection_confidence=self.min_det_conf,
    min_tracking_confidence=self.min_trac_conf)
        self.mpdraw= mp.solutions.drawing_utils
        #image= cv2.VideoCapture(0)
        self.tipids=[4,8,12,16,20]

    def handtrack(self,img,draw=True):
        self.img=img
        self.imgclr= cv2.cvtColor(self.img,cv2.COLOR_BGR2RGB)
        self.res=self.hands.process(self.imgclr)


        if self.res.multi_hand_landmarks:    
                    for handlms in self.res.multi_hand_landmarks:
                        if draw:
                            self.mpdraw.draw_landmarks(self.img, handlms, self.mphands.HAND_CONNECTIONS)
        return img 

    def findposition(self,img,handno=0,draw=True):
        self.lmlist=[]
        if self.res.multi_hand_landmarks:
            myhand=self.res.multi_hand_landmarks[handno]
            for id,lm in enumerate(myhand.landmark):
                h,w,c= img.shape
                cx,cy=int(lm.x*w),int(lm.y*h)
                self.lmlist.append([id,cx,cy])
                if draw:
                    cv2.circle(img,(cx,cy),5,(255,0,255),cv2.FILLED)
        return self.lmlist   

    def fingersup(self):
        fingers=[]
        if self.lmlist[self.tipids[0]][1]<self.lmlist[self.tipids[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)
        for id in range(1,5):
            if self.lmlist[self.tipids[id]][2]<self.lmlist[self.tipids[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        return fingers           


def main():
    image= cv2.VideoCapture(0)
    d=handDetector()
    while(True):
        success, img = image.read()
        img=d.handtrack(img)
        lmlist=d.findposition(img)
        if len(lmlist)!=0:
            print(lmlist[4])

        cv2.imshow("Image", img)
        cv2.waitKey(1)  

if __name__ == "__main__":  
    main()