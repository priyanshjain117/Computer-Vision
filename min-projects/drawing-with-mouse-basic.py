import cv2
import numpy as np

def draw_circle(event,x,y,flags,param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(blank_img,center=(x,y),radius=45,thickness=8,color=(0,250,0))
    elif event == cv2.EVENT_RBUTTONDOWN:
        cv2.circle(blank_img,center=(x,y),radius=45,thickness=8,color=(255,0,0))

cv2.namedWindow(winname='Drawing Slate')
cv2.setMouseCallback('Drawing Slate',draw_circle)

blank_img=np.zeros((480,480,3),np.uint8)

while True:
    cv2.imshow('Drawing Slate',blank_img)

    if cv2.waitKey(20) & 0xFF ==27:
        break

cv2.destroyAllWindows()