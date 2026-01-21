import cv2
import numpy as np

img_url = "download.jpg"

# 1. Reading the image
def read(img_url):
    img = cv2.imread(img_url)
    if img is None:
        print("Image not found!")
    return img


# 2. Displaying and closing the image
def show(title, img):
    cv2.imshow(title, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# 3. Save the image
def save(path, img):
    cv2.imwrite(path, img)
    print("Saved successfully at", path)


# 4. Dimensions of the image
def dimensions(img_url):
    img = read(img_url)
    h, w, c = img.shape
    print(f"Height: {h}, Width: {w}, Channels: {c}")


# 5. Grayscale conversion
def col2gray(img_url):
    img = read(img_url)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    show("Grayscale Image", gray)


# 6. Resizing the image
def resize(width, height, img_url):
    img = read(img_url)
    re_img = cv2.resize(img, (width, height))
    save("resized_img.jpg", re_img)


# 7. Cropping the image
def crop(img, startY, endY, startX, endX):
    cropped_img = img[startY:endY, startX:endX]
    save("cropped_img.jpg", cropped_img)
    show("Cropped Image", cropped_img)


# Drawing techniques (thickness -1 implies that the entire area is getting coloured)

# 1. Drawing a line
def line(img, pt1, pt2, color, thickness):
    cv2.line(img, pt1, pt2, color, thickness)
    show("Line Image", img)


# 2. Drawing a rectangle
def rect(img, pt1, pt2, color, thickness):
    cv2.rectangle(img, pt1, pt2, color, thickness)
    show("Rectangle Image", img)

# 3. Drawinig a circle

def circle(img , center , rad , color , thickness):
    cv2.circle(img , center , rad , color , thickness)
    show("Circle Image" , img)

# 4. Add text

def text(img , text , x , y , font , size , color , thickness) :
    cv2.putText(img , text ,( x , y) , font , size , color , thickness)
    show("Text on image" , img)



# Video capturing 

# 1. video capture

def vidcap():
    cap = cv2.VideoCapture(0)
    while True :
        ret , frame = cap.read()

        if not ret :
            print("No frames")
            break

        cv2.imshow('Feed' , frame)

        if(cv2.waitKey(1) &  0xFF == ord('q')) :
            print("Quiting....")
            break
    
    cap.release()
    cv2.destroyAllWindows()    



# Image filtering 

# 1. gussain blur

def GussianBlur(img_url):
    img = read(img_url)
    guss_blur = cv2.GaussianBlur(img , (7,7) , 0)
    show("gaussian blur", guss_blur)


# 2. Median Blur

def medblur(img_url):
    img = read(img_url)
    med_blur = cv2.medianBlur(img , 5 , 3)
    show("Med blur" , med_blur)


# 3. Sharpening

def sharpen(img_url):
    img = read(img_url)
    show("Normal" , img)
    kernel = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0]
    ])
    cv2.filter2D(img , -1, kernel)
    show("Sharp" , img)



# Edge Detections

# 1. Canny Edge detection

def canny(img_url):
    img = cv2.imread(img_url , 0)
    edges = cv2.Canny(img, 50, 150)
    show("Original" , img)
    show("Edges" , edges)

def bitwise():
    im1 = np.zeros((300, 300), dtype=np.uint8)
    im2 = np.zeros((300, 300), dtype=np.uint8)

    cv2.circle(im1, (150, 150), 100, 255, -1)
    cv2.rectangle(im2, (150, 150), (280, 280), 255, -1)

    bit_or = cv2.bitwise_or(im1, im2)
    bit_and = cv2.bitwise_and(im1, im2)
    bit_not = cv2.bitwise_not(im1)

    cv2.imshow("Circle", im1)
    cv2.imshow("Rectangle", im2)
    cv2.imshow("OR", bit_or)
    cv2.imshow("AND", bit_and)
    cv2.imshow("NOT", bit_not)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

#------MAIN------#

bitwise()
