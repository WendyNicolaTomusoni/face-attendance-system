import cv2
import os

name = input("Enter student name: ")

save_path = f"dataset/student_images/{name}"

if not os.path.exists(save_path):
    os.makedirs(save_path)

camera = cv2.VideoCapture(0)

count = 0

print("Starting camera...")
print("Press Q to quit")

while True:
    ret, frame = camera.read()

    if not ret:
        break

    cv2.imshow("Face Registration", frame)

    if count < 20:
        file_name = f"{save_path}/{count}.jpg"
        cv2.imwrite(file_name, frame)
        count += 1
        print(f"Captured image {count}/20")

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


camera.release()
cv2.destroyAllWindows()

print("Face images saved successfully!")