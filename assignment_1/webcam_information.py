import cv2
import os

# Connect to the webcam
webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("The webcam could not be opened.")

else:
    # Get information from the webcam
    fps = webcam.get(cv2.CAP_PROP_FPS)
    height = int(webcam.get(cv2.CAP_PROP_FRAME_HEIGHT))
    width = int(webcam.get(cv2.CAP_PROP_FRAME_WIDTH))

    print("fps:", fps)
    print("height:", height)
    print("width:", width)

    # Make the solutions folder if it does not exist
    if not os.path.exists("solutions"):
        os.mkdir("solutions")

    # Save the webcam information in a text file
    with open("solutions/camera_outputs.txt", "w") as output:
        output.write("fps: " + str(fps) + "\n")
        output.write("height: " + str(height) + "\n")
        output.write("width: " + str(width) + "\n")

    print("Press s to take a selfie.")
    print("Press q to close the webcam.")

    while True:
        frame_found, image = webcam.read()

        if not frame_found:
            print("Could not get an image from the webcam.")
            break

        cv2.imshow("My webcam", image)

        pressed_key = cv2.waitKey(1) & 0xFF

        if pressed_key == ord("s"):
            cv2.imwrite("selfie.png", image)
            print("The selfie was saved.")

        elif pressed_key == ord("q"):
            break

webcam.release()
cv2.destroyAllWindows()