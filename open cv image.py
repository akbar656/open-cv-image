import cv2

###load the image
image = cv2.imread('example.jpg')

#resixe the windoe to a specific size without resizing the image
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL) #create a resizable window
cv2.resizeWindow('Loaded Image',800,500) #set the window size to 800x500 (width x height)

#display the image in the resized window
cv2.imshow('Loaded Image', image)
cv2.waitKey(0) #wait for a key press
cv2.destroyAllWindows() #close the window

#print image properties
print(f"Image Dimensions: {image.shape}") #height, width, channels