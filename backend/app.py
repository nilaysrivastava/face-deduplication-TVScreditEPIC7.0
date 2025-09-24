import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from face_processor import FaceProcessor
from liveness_detector import LivenessDetector
import cv2
import numpy as np
import base64
import os
import re

# --- Setup ---
app = Flask(__name__)
CORS(app)
logging.basicConfig(level=logging.INFO)

# --- Initialize Modules ---
face_processor = FaceProcessor()
liveness_detector = LivenessDetector()

# --- Helper Function ---
def process_image_from_base64(image_data):
    try:
        img_str = re.sub('^data:image/.+;base64,', '', image_data)
        img_bytes = base64.b64decode(img_str)
        np_arr = np.frombuffer(img_bytes, np.uint8)
        return cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    except Exception as e:
        app.logger.error(f"Error decoding base64 image: {e}")
        return None

# --- API Endpoint ---
@app.route('/api/check_and_add_face', methods=['POST'])
def check_and_add_face():
    try:
        data = request.get_json()
        name = data.get('name')
        image_data = data.get('image')

        if not name or not image_data:
            return jsonify({'success': False, 'message': 'Name and image are required.'}), 400

        img = process_image_from_base64(image_data)
        if img is None:
            return jsonify({'success': False, 'error': 'invalid_image', 'message': 'Invalid image data provided.'}), 400

        recognition_results = face_processor.recognize_face(img)

        if not recognition_results:
            return jsonify({'success': False, 'error': 'no_face', 'message': 'No face detected in the image. Please position yourself clearly.'})

        # --- LOGIC UPDATE ---
        # If a match is found, return the duplicate error along with redirect info
        if recognition_results[0]['match']:
            existing_user = recognition_results[0]['name']
            return jsonify({
                'success': False,
                'error': 'duplicate',
                'message': f'This face is already registered to: {existing_user}.',
                'customerName': existing_user # Send back the name of the existing user
            })

        is_live, live_score = liveness_detector.check(img, recognition_results[0]['box'])

        if not is_live:
            return jsonify({
                'success': False,
                'error': 'liveness_failed',
                'message': f'Liveness check failed (EAR: {live_score:.2f}). Please blink clearly to prove you are live.'
            })

        tmp_path = 'temp_face_for_add.jpg'
        cv2.imwrite(tmp_path, img)
        success = face_processor.add_face(tmp_path, name)
        os.remove(tmp_path)
        
        if success:
            # On success, return the new customer's name for the welcome message
            return jsonify({
                'success': True,
                'message': f'Verification successful! Welcome, {name}.',
                'customerName': name
            })
        else:
            return jsonify({'success': False, 'error': 'add_failed', 'message': 'Could not save the new face to the database.'})

    except Exception as e:
        app.logger.error(f"An error occurred in /api/check_and_add_face: {e}", exc_info=True)
        return jsonify({'success': False, 'message': 'An internal server error occurred.'}), 500

# --- Main Execution ---
if __name__ == '__main__':
    app.run(port=5000, debug=True)
