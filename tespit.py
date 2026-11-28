import cv2
import pickle
coordinat=[]

        
width = 27
heigth= 14

try:
    with open("ParkPozisyonları","rb") as f:
        coordinat = pickle.load(f)
except:
    coordinat=[]

def mouse_tiklama(events,x,y,flags,params):
    if events==cv2.EVENT_LBUTTONDOWN:
        coordinat.append((x,y))
        
    if events==cv2.EVENT_RBUTTONDOWN:
        for i, coor in enumerate(coordinat):
            x1,y1=coor
            if x1<x<x1+width and y1<y<y1+heigth:
                coordinat.pop(i)
                
    with open("ParkPozisyonları","wb") as f:
        pickle.dump(coordinat, f)
        
while True:
    img = cv2.imread("first_frame.png")
    for coor in coordinat:
        cv2.rectangle(img, coor,(coor[0]+width,coor[1]+heigth), (0,255,0),2)
        
    cv2.imshow("img",img)
    print("coordinat", coordinat)
    
    
    
    
    cv2.setMouseCallback("img", mouse_tiklama)
    cv2.waitKey(1)