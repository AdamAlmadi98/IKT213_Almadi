import cv2  # bildebehandling
import numpy as np # numeriske beregninger for å jobbe med piksler
image = cv2.imread('iris.png') # leser inn bildet

if image is None: print("fant ikke bildet")
else: 
    print("fant bildet")
    print("høyde:",image.shape[0])
    print("bredde:",image.shape[1])
    print("kanaler:",image.shape[2])

#kant rundt bildet
def padding(image, boarder_width):
    return cv2.copyMakeBorder(image, boarder_width, boarder_width, boarder_width, boarder_width, cv2.BORDER_REFLECT)
#lagrer resultater
padded_image = padding(image, 100) #legger 100 piksler på hvert side
cv2.imwrite("padding.png", padded_image)








#kutte ut deler av bildet
def crop(image, x_0, x_1, y_0, y_1):
    return image[y_0:y_1, x_0:x_1]

height = image.shape[0]
width = image.shape[1]

cropped_image = crop(image, 100, width-100, 100, height-100) #beskjærer 100 piksler på hvert side
cv2.imwrite("cropped.png", cropped_image)

print("Beskjært bilde lagret som cropped.png")








#endre størrelse på bildet
def resize(image, width, height):
    return cv2.resize(image, (width, height))

resized_image =resize(image, 200, 200) #endrer størrelse til 200x200 piksler
cv2.imwrite("resized.png", resized_image)
print("Endret størrelse bilde lagret som resized.png")






# kopiere bildet
def copy(image, emptyPictureArray):
    height= image.shape[0]
    width= image.shape[1]
    channels= image.shape[2]
    for y in range(height):
        for x in range(width):
            for channel in range(channels):
                emptyPictureArray[y, x, channel] = image[y, x, channel]

    return emptyPictureArray
emptyPictureArray = np.zeros((height ,width , 3),dtype=np.uint8)
copied_image = copy(image, emptyPictureArray)
cv2.imwrite("copied.png", copied_image)
print("Kopiert bilde lagret som copied.png")





# grayscale bilde
def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray_image = grayscale(image)
cv2.imwrite("grayscale.png", gray_image)
print("Gråtonebilde lagret som grayscale.png")






# HSV bilde
def hsv(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
hsv_image = hsv(image)
cv2.imwrite("hsv.png", hsv_image)
print("HSV bilde lagret som hsv.png")




# endre farge på bildet
def hue_shifted(image, emptyPictureArray, hue):
    height = image.shape[0]
    width = image.shape[1]
    channels = image.shape[2]
    for y in range(height):
        for x in range(width):
            for channel in range(channels):
                new_value = int(image[y, x, channel]) + hue
                emptyPictureArray[y, x, channel] = max(0, min(255, new_value))

    return emptyPictureArray

shifted_image = hue_shifted(image, emptyPictureArray, 50) #skifter farge med 50
cv2.imwrite("hue_shifted.png", shifted_image)
print("Fargeskiftet bilde lagret som hue_shifted.png")




# glatte bildet
def smoothing(image):
    return cv2.GaussianBlur(image, (15, 15), 0)
smoothed_image = smoothing(image)
cv2.imwrite("smoothed.png", smoothed_image)
print("Glattet bilde lagret som smoothed.png")




# rotere bildet
def rotation(image, rotation_angle):
    if rotation_angle ==90:
        return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    elif rotation_angle ==180:
        return cv2.rotate(image, cv2.ROTATE_180)
rotated_image = rotation(image, 180)
cv2.imwrite("rotated.png", rotated_image)
print("Rotert bilde lagret som rotated.png")