import cv2
import numpy as np

# Lage Harris Corner Detection
def harris_corner_detection(reference_image):
    image = cv2.imread(reference_image)

    if image is None:
        print("Fant ikke bildet:", reference_image)
        return

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)

    corners = cv2.cornerHarris(
        gray,
        blockSize=2,
        ksize=3,
        k=0.04
    )

    corners = cv2.dilate(corners, None)

    image[corners > 0.01 * corners.max()] = [0, 0, 255]

    cv2.imwrite("harris.png", image)
    print("harris.png er lagret")


def align_images(image_to_align, reference_image, max_features=10, good_match_percent=0.7):
    img1 = cv2.imread(image_to_align)
    img2 = cv2.imread(reference_image)

    if img1 is None or img2 is None:
        print("Kunne ikke lese ett av bildene")
        return

    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    sift = cv2.SIFT_create()

    keypoints1, descriptors1 = sift.detectAndCompute(gray1, None)
    keypoints2, descriptors2 = sift.detectAndCompute(gray2, None)

    flann = cv2.FlannBasedMatcher(
        dict(algorithm=1, trees=5),
        dict(checks=50)
    )

    matches = flann.knnMatch(descriptors1, descriptors2, k=2)

    good_matches = []

    for m, n in matches:
        if m.distance < good_match_percent * n.distance:
            good_matches.append(m)

        good_matches = sorted(
        good_matches,
        key=lambda x: x.distance
    )

    good_matches = good_matches[:max_features]

    print("Antall gode matches:", len(good_matches))

    matches_image = cv2.drawMatches(
        img1,
        keypoints1,
        img2,
        keypoints2,
        good_matches,
        None
    )

    cv2.imwrite("matches.png", matches_image)

    if len(good_matches) < 4:
        print("Ikke nok matches til å alignere bildene")
        return

    points1 = np.float32(
        [keypoints1[m.queryIdx].pt for m in good_matches]
    ).reshape(-1, 1, 2)

    points2 = np.float32(
        [keypoints2[m.trainIdx].pt for m in good_matches]
    ).reshape(-1, 1, 2)

    homography, mask = cv2.findHomography(
        points1,
        points2,
        cv2.RANSAC
    )

    height, width = img2.shape[:2]

    aligned = cv2.warpPerspective(
        img1,
        homography,
        (width, height)
    )

    cv2.imwrite("aligned.png", aligned)

    print("matches.png og aligned.png er lagret")


harris_corner_detection("reference_img.png")

align_images(
    "align_this.jpg",
    "reference_img.png",
    max_features=10,
    good_match_percent=0.7
)