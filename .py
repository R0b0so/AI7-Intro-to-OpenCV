import cv2


img = cv2.imread("Pyramid.jpg")
cv2.namedWindow("Pyramid Image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("Pyramid Image", 800, 500)
grey_image =cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
cv2.imshow("Pyramid Image",grey_image)
print(img.shape)
key = cv2.waitKey(0)
if key == ord("s"):
    cv2.imwrite("gray_pyramid_image.jpg", grey_image)
cv2.waitKey(0)
cv2.destroyAllWindows()