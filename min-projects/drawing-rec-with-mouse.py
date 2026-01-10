import cv2
import numpy as np

drawing = False
xi, yi = -1, -1

img = np.zeros((512, 512, 3), dtype=np.uint8)
img_temp = img.copy()

def draw_rec(event, x, y, flags, param):
    global xi, yi, drawing, img, img_temp

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        xi, yi = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            img_temp = img.copy()   
            cv2.rectangle(
                img_temp,
                (xi, yi),
                (x, y),
                (255, 0, 0),
                2
            )

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(
            img,
            (xi, yi),
            (x, y),
            (255, 0, 0),
            2
        )
        img_temp = img.copy()
        xi, yi = -1, -1

cv2.namedWindow("Drawing")
cv2.setMouseCallback("Drawing", draw_rec)

while True:
    cv2.imshow("Drawing", img_temp)

    if cv2.waitKey(20) & 0xFF == 27:  
        break

cv2.destroyAllWindows()
