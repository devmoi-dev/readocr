import cv2
import pytesseract
from pytesseract import Output

# 1) تحميل الصورة
img = cv2.imread("image.jpg")

# 2) تحويل إلى رمادي + تحسين بسيط
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

# 3) تشغيل OCR مع إرجاع البيانات كاملة
data = pytesseract.image_to_data(gray, lang="eng", output_type=Output.DICT)

# 4) عدد العناصر (كلمات / مقاطع) التي رجعت
n_boxes = len(data['text'])

for i in range(n_boxes):
    text = data['text'][i].strip()
    conf = int(float(data['conf'][i]))  # درجة الثقة

    # نتأكد إن في نص فعلاً و الثقة معقولة
    if text != "" and conf > 60:
        x = data['left'][i]
        y = data['top'][i]
        w = data['width'][i]
        h = data['height'][i]

        # رسم مستطيل حول الكلمة
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # (اختياري) طباعة النص
        print(f"نص: {text} - ثقة: {conf}")

# 5) عرض الصورة مع المستطيلات (لو شغّالين في بيئة تدعم العرض)
cv2.imshow("Detected Text", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
