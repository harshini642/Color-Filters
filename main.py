import cv2
import numpy as np
cap=cv2.VideoCapture(0)
while True:
    ret,frame=cap.read()
    if not ret:
        break
    red=frame.copy()
    green=frame.copy()
    blue=frame.copy()

    red[:,:,0]=0
    red[:,:,1]=0

    blue[:,:,1]=0
    blue[:,:,2]=0

    green[:,:,0]=0
    green[:,:,2]=0

    cv2.imshow("Red",red)
    cv2.imshow("Blue",blue)
    cv2.imshow("Green",green)

    if cv2.waitKey(1) &0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()