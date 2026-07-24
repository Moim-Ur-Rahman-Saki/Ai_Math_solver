import cv2
import numpy as np


def load_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    return image


def rotate_image(image, angle=90):
    if angle == 90:
        return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    elif angle == 180:
        return cv2.rotate(image, cv2.ROTATE_180)
    elif angle == 270:
        return cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

    return image


def crop_content(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)

    coords = cv2.findNonZero(thresh)

    if coords is None:
        return image

    x, y, w, h = cv2.boundingRect(coords)

    padding = 25

    x = max(0, x - padding)
    y = max(0, y - padding)

    w = min(image.shape[1] - x, w + padding * 2)
    h = min(image.shape[0] - y, h + padding * 2)

    return image[y:y+h, x:x+w]


def resize_image(image, width=1200):
    h, w = image.shape[:2]

    ratio = width / w

    return cv2.resize(
        image,
        (width, int(h * ratio)),
        interpolation=cv2.INTER_CUBIC
    )


def enhance_image(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    gray = cv2.equalizeHist(gray)

    binary = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        15
    )

    kernel = np.ones((2, 2), np.uint8)

    binary = cv2.morphologyEx(
        binary,
        cv2.MORPH_OPEN,
        kernel
    )

    return binary


def preprocess_image(image_path):

    image = load_image(image_path)

    image = rotate_image(image, 90)

    image = crop_content(image)

    image = resize_image(image)

    image = enhance_image(image)

    return image