import cv2 

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

if not cap.isOpened():
    print("Could not access camera.")
    exit

window_name = 'Camera Feed'
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL | cv2.WINDOW_GUI_NORMAL)

while True:
    ret, frame = cap.read() 
    if not ret:
        print("Cant recieve frames")
        break
    
    flipped_frame = cv2.flip(frame, 1)
    gray = cv2.cvtColor(flipped_frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor = 1.1,
        minNeighbors = 5,
        minSize = (30, 30)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(flipped_frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    cv2.imshow(window_name, flipped_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cap.destroyAllWindows()
