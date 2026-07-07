import cv2
img = cv2.imread("waterfall.jpg")

# resizing
# greyscale
# blurring
# edge detection

resizing = cv2.resize(img,(640,480))
grey = cv2.cvtColor(resizing,cv2.COLOR_BGR2GRAY)
blurring = cv2.GaussianBlur(resizing,(5,5),0) #here (2,2) is a filter -kernel size ,0->sigmaX Automatically calculate the blur strength based on the kernel size I provided.-controls wright distribution of blur
edges = cv2.Canny(resizing,100,200) #threshod for gradient min-100 and max- 200

# cv2.imshow("Resized Image",resizing)
# cv2.imshow("Grey Image",grey)
# cv2.imshow("Blurring Image",blurring)
cv2.imshow("Edges Image",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

