import cv2

sunflower_pikachu=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\pikachu 2.png",-1)
cv2.imshow("sunflower pikachu",sunflower_pikachu)
cv2.waitKey(0)

cntrpnt=(150,200)
radius=50
colour=(195, 232, 215)
thickness=7
csfpikachu=cv2.circle(sunflower_pikachu,cntrpnt,radius,colour,thickness)
cv2.imshow("sunflower pikachu with circle",csfpikachu)
cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2

sunflower_pikachu=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\pikachu 2.png",-1)
cv2.imshow("sunflower pikachu",sunflower_pikachu)

cntrpnt=(150,200)
radius=50
colour=(195, 232, 215)
thickness=-1
csfpikachu=cv2.circle(sunflower_pikachu,cntrpnt,radius,colour,thickness)
cv2.imshow("sunflower pikachu with circle",csfpikachu)
cv2.waitKey(0)
cv2.destroyAllWindows()

#text on images

import cv2

font=cv2.FONT_HERSHEY_SIMPLEX
origin=(670,500)
colour=(195, 232, 215)
thickness=5

sunflower_pikachu=cv2.imread(r"C:\Users\olada\OneDrive\Desktop\Opencv\opencvimages\pikachu 2.png",-1)
textonpikachu=cv2.putText(sunflower_pikachu,origin,colour,thickness,text="hello",sunflower_pikachu)
cv2.imshow("hello sunflower pikachu", textonpikachu)
cv2.imshow("sunflower pikachu",sunflower_pikachu)
cv2.waitKey(0)