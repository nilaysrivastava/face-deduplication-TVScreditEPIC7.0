import cv2
import numpy as np
import face_recognition
from sklearn.metrics.pairwise import cosine_similarity
import pickle
import os

class FaceProcessor:
    def __init__(self, db_path='database/face_database.pkl'):
        self.db_path = db_path
        self.known_encodings = []
        self.known_names = []
        self.similarity_threshold = 0.75 
        self.load_database()

    def load_database(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        if os.path.exists(self.db_path):
            with open(self.db_path, 'rb') as f:
                data = pickle.load(f)
                self.known_encodings = data.get('encodings', [])
                self.known_names = data.get('names', [])
            print(f"[INFO] Loaded {len(self.known_names)} faces from database.")
        else:
            print("[INFO] No face database found. Starting a new one.")

    def save_database(self):
        data = {'encodings': self.known_encodings, 'names': self.known_names}
        with open(self.db_path, 'wb') as f:
            pickle.dump(data, f)

    def add_face(self, image_path, name):
        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)
        if encodings:
            self.known_encodings.append(encodings[0])
            self.known_names.append(name)
            self.save_database()
            return True
        return False

    def recognize_face(self, image):
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        boxes = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, boxes)
        results = []
        for encoding, box in zip(encodings, boxes):
            if self.known_encodings:
                sims = cosine_similarity([encoding], self.known_encodings)[0]
                best_idx = np.argmax(sims)
                sim_score = sims[best_idx]
                if sim_score > self.similarity_threshold:
                    name, match = self.known_names[best_idx], True
                else:
                    name, match = "New Customer", False
            else:
                name, match, sim_score = "New Customer", False, 0
            results.append({'name': name, 'box': box, 'match': match, 'similarity': float(sim_score)})
        return results
