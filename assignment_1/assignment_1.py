import cv2


def print_image_information(image):
    if image is None:
        print("Could not load the image.")
        return

    height, width, channels = image.shape

    print("Height:", height)
    print("Width:", width)
    print("Channels:", channels)
    print("Size:", image.size)
    print("Data type:", image.dtype)


image = cv2.imread("iris-1.jpg")
print_image_information(image)