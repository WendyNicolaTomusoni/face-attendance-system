import face_recognition
import os
import pickle


dataset_path = "dataset/student_images"

known_encodings = []
known_names = []


print("Starting face encoding...")


for person_name in os.listdir(dataset_path):

    person_folder = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_folder):
        continue

    print(f"Processing {person_name}...")

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(person_folder, image_name)

        image = face_recognition.load_image_file(image_path)

        face_locations = face_recognition.face_locations(image)

        if len(face_locations) == 0:
            print(f"No face found in {image_name}")
            continue

        encoding = face_recognition.face_encodings(
            image,
            face_locations
        )[0]

        known_encodings.append(encoding)
        known_names.append(person_name)


data = {
    "encodings": known_encodings,
    "names": known_names
}


os.makedirs("encodings", exist_ok=True)


with open("encodings/face_encodings.pkl", "wb") as file:
    pickle.dump(data, file)


print("Face encoding completed successfully!")