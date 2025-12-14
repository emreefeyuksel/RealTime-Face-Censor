import cv2
import mediapipe as mp

#Mediapipe face detection module
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

#Open the cam
cap = cv2.VideoCapture(0)

#Pixelate function
def pixelate_image(image, grid_size=15):
    #Take the size parameters of image
    (h, w) = image.shape[:2]

    #Making image smaller using linear interpolation
    small_image = cv2.resize(image, (grid_size, grid_size), interpolation=cv2.INTER_LINEAR)

    #enlarge image to its original size
    pixelated = cv2.resize(small_image, (w, h), interpolation=cv2.INTER_NEAREST)

    return pixelated


#Model precision
with mp_face_detection.FaceDetection(min_detection_confidence=0.5) as face_detection:
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Kamera bulunamadı.")
            break

        #BGR->RGB for mediapipe
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = face_detection.process(image)

        #RGB->BGR for opencv
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        if results.detections:
            for detection in results.detections:
                #Finding face coordinates
                bboxC = detection.location_data.relative_bounding_box
                ih, iw, _ = image.shape
                x, y, w, h = int(bboxC.xmin * iw), int(bboxC.ymin * ih), int(bboxC.width * iw), int(bboxC.height * ih)
                x, y = max(0, x), max(0, y)
                w, h = min(w, iw - x), min(h, ih - y)

                #Cut the face ROI
                face_roi = image[y:y + h, x:x + w]

                if face_roi.size > 0:
                    face_roi = pixelate_image(face_roi, grid_size=10)
                    image[y:y + h, x:x + w] = face_roi

        cv2.imshow('Real Time Face Censoring (Mosaic)', image)
        if cv2.waitKey(5) & 0xFF == 27:  # ESC tuşu ile çık
            break

cap.release()

cv2.destroyAllWindows()
