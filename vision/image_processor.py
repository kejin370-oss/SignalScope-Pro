import cv2
import numpy as np


class ImageProcessor:

    def preprocess(self, image_path):
        """
        Load and clean a floor plan image for wall detection.
        """

        # Load image
        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(
                f"Cannot load image: {image_path}"
            )

        # Convert to grayscale
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        # Remove noise
        blur = cv2.GaussianBlur(
            gray,
            (5, 5),
            0
        )

        # Adaptive threshold
        binary = cv2.adaptiveThreshold(
            blur,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            15,
            5
        )

        # Connect broken wall segments
        kernel = np.ones((3, 3), np.uint8)

        binary = cv2.morphologyEx(
            binary,
            cv2.MORPH_CLOSE,
            kernel,
            iterations=2
        )

        return binary