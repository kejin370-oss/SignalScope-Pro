import cv2


class WallClassifier:

    def filter_contours(self, binary_image):
        """
        Keep only contours that are likely to be walls.
        """

        contours, _ = cv2.findContours(
            binary_image,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        wall_contours = []

        for contour in contours:

            area = cv2.contourArea(contour)

            # Ignore tiny objects (text, symbols, noise)
            if area < 100:
                continue

            x, y, w, h = cv2.boundingRect(contour)

            # Ignore tiny blobs
            if w < 10 or h < 10:
                continue

            wall_contours.append(contour)

        return wall_contours