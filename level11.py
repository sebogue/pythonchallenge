import cv2
import numpy as np

image = cv2.imread('cave.jpg')
odd_rows_and_cols = image[::2, ::2, :]
cv2.imwrite('odd_lines.jpg', odd_rows_and_cols)