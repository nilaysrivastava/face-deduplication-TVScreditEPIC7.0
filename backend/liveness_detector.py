import cv2
import numpy as np
from scipy.spatial import distance as dist
import dlib # This is now a dependency

class LivenessDetector:
    def __init__(self):
        # Thresholds for Eye Aspect Ratio (EAR) and consecutive frames
        self.EAR_THRESHOLD = 0.25
        self.EAR_CONSEC_FRAMES = 2
        
        # dlib's facial landmark predictor
        self.predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
        (self.lStart, self.lEnd) = (42, 48) # Indices for the left eye
        (self.rStart, self.rEnd) = (36, 42) # Indices for the right eye

    def eye_aspect_ratio(self, eye):
        # Compute the euclidean distances between the two sets of
        # vertical eye landmarks (x, y)-coordinates
        A = dist.euclidean(eye[1], eye[5])
        B = dist.euclidean(eye[2], eye[4])
        # Compute the euclidean distance between the horizontal
        # eye landmark (x, y)-coordinates
        C = dist.euclidean(eye[0], eye[3])
        # Compute the eye aspect ratio
        ear = (A + B) / (2.0 * C)
        return ear

    def check(self, frame, face_box):
        # Convert dlib rectangle for landmark prediction
        rect = dlib.rectangle(face_box[3], face_box[0], face_box[1], face_box[2])
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        shape = self.predictor(gray, rect)
        shape = np.array([[p.x, p.y] for p in shape.parts()])

        leftEye = shape[self.lStart:self.lEnd]
        rightEye = shape[self.rStart:self.rEnd]
        
        leftEAR = self.eye_aspect_ratio(leftEye)
        rightEAR = self.eye_aspect_ratio(rightEye)

        # Average the eye aspect ratio together for both eyes
        ear = (leftEAR + rightEAR) / 2.0
        
        # A simple check: if ear is very low, it's a blink.
        # For a real app, you'd check this over several frames.
        is_blinking = ear < self.EAR_THRESHOLD
        
        # We'll consider a blink as a proxy for liveness
        return is_blinking, ear
