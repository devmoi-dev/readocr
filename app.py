import cv2
import pytesseract

# Load image
img = cv2.imread("image.jpg")

# Define ROI coordinates (x, y, w, h)
x, y, w, h = 100, 200, 300, 100

# Crop the region
roi = img[y:y+h, x:x+w]

# (Optional) Preprocess for better OCR
gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

# Run OCR
text = pytesseract.image_to_string(gray, lang="eng")
print("Extracted text:", text)
