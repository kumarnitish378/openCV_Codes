import cv2
import numpy as np

blankImage = np.zeros((512, 512, 3), np.uint8)

rect = cv2.rectangle(blankImage, (384, 0), (510, 128), (0, 0, 255), 3)

# rotate the rectangle
angle = 63
center = (256, 256)

rotationMatrix = np.array([[np.cos(np.deg2rad(angle)), -np.sin(np.deg2rad(angle))], [np.sin(np.deg2rad(angle)), np.cos(np.deg2rad(angle))]])

rotatedRect = cv2.transform(rect, rotationMatrix)   # transform is a function that rotates the rectangle

cv2.imshow('Rotated Rectangle', rotatedRect)
cv2.waitKey(0)

cv2.imshow('Rectangle', rect)
cv2.waitKey(0)
cv2.destroyAllWindows()