import cv2

img1= cv2.imread('waterfall.jpg')
cv2.imshow("The original image of waterfall", img1)
cv2.waitKey(0)

cv2.imwrite('saved_original_image.jpg',img1)