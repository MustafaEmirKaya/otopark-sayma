import cv2
import pickle
import numpy as np

video = cv2.VideoCapture("video.mp4")
width = 27
heigth= 14

with open("ParkPozisyonları","rb") as f:
    coordinat = pickle.load(f)
    
def Park_Bosluk_Tespit(imgg):
    bosPark = 0
    
    for pos in coordinat:
        x,y = pos
        resim_kirp = imgg[y:y+heigth,x:x+width]
        count = cv2.countNonZero(resim_kirp)
        
        if count<143:
            bosPark+=1
            color = (0,255,0)
        else:
            color = (0,0,255)
        
        cv2.rectangle(img, pos,(pos[0]+width,pos[1]+heigth), color,2)
        
        print("count",count) 
    cv2.putText(img, f"Bosluk:{bosPark}/{len(coordinat)}", (15,50), cv2.FONT_HERSHEY_COMPLEX,1,(255,0,0), 2)
    
while True:
    success , img = video.read()
    
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img_blur = cv2.GaussianBlur(img_gray, (3,3), 1)
    img_threashold = cv2.adaptiveThreshold(img_blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV,25,16)
    img_median = cv2.medianBlur(img_threashold, 7)
    img_dilate = cv2.dilate(img_median, np.ones((3,3)),iterations=1)
    Park_Bosluk_Tespit(img_dilate)
    
    cv2.imshow("video", img)
    # cv2.imshow("video_gray", img_gray)
    # cv2.imshow("video_THREASH", img_threashold)
    # cv2.imshow("video_median", img_median)
    # cv2.imshow("video_img_dilate", img_dilate)
    
    if cv2.waitKey(25) & 0xFF == ord("q"):
        video.release()
        cv2.destroyAllWindows()
        break