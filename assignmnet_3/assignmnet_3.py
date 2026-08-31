import cv2
import numpy as np
image = cv2.imread('lambo.png')
shape_image = cv2.imread("shapes-1.png")
template = cv2.imread("shapes_template.jpg")
if image is None:
    print("Error: Could not read the image.")
else:
    print("image found!")
    
    def sobel_edge_detection(image):
        blurred_image = cv2.GaussianBlur(image, (3, 3), 0)
        sobel_image = cv2.Sobel(blurred_image, cv2.CV_64F, dx=1, dy=1, ksize=1)
        cv2.imwrite('sobel_image.png', cv2.convertScaleAbs(sobel_image))
    sobel_edge_detection(image)



def canny_edge_detection(image, threshhold1, threshhold2):
    blurred_image = cv2.GaussianBlur(image, (3, 3), 0)
    canny_image = cv2.Canny(blurred_image, threshhold1, threshhold2)
    cv2.imwrite('canny_image.png', canny_image)
canny_edge_detection(image, 50, 50)


def template_match(image, template):
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_template = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(gray_image, gray_template, cv2.TM_CCOEFF_NORMED)
    threshold = 0.9

    locations =np.where(result >= threshold)
    h, w= gray_template.shape
    for point in zip(*locations[::-1]):
        cv2.rectangle(image, point, (point[0] + w, point[1] + h), (0, 0, 255), 2)
    cv2.imwrite('template_match.png', image)

template_match(shape_image, template)



def resize(image, scale_factor: int, up_or_down:str):
    resized_image = image.copy()
    if up_or_down == "up":
        for i in range(scale_factor):
            resized_image = cv2.pyrUp(resized_image)
    elif up_or_down == "down":
        for i in range(scale_factor):
            resized_image = cv2.pyrDown(resized_image)
    cv2.imwrite("resized_image.png", resized_image)
    return resized_image

resize(image, 2, "down")