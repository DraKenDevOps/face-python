import cv2
import os
import numpy as np
import face_recognition
from flask import Flask, request, jsonify, send_from_directory, Blueprint
# from datetime import datetime
from config import PWD, BASE_PATH
from functions import euclidean_distance, cosine_similarity

app = Flask(__name__)
from flask_cors import CORS
CORS(app)

@app.route("/")
def health_check():
    return "OK"

@app.route("/version", methods=["GET"])
def get_version():
    return jsonify({"status":"success","version":"1.0.0"})

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"status":"success","message":"pong"})

@app.route("/<path:filename>")
def uploaded_static(filename):
    return send_from_directory(os.path.join(PWD, "static", "uploads"), filename)

@app.route("/thumbnail/<path:filename>")
def thumbnail_static(filename):
    return send_from_directory(os.path.join(PWD, "static", "thumbnails"), filename)

@app.route("/image/<path:filename>")
def images_static(filename):
    return send_from_directory(os.path.join(PWD, "static", "images"), filename)

mBp = Blueprint("mBp", __name__)
app.register_blueprint(mBp, url_prefix=f"/{BASE_PATH}")

@app.route("/detect", methods=["POST"])
def detect_faces():
    if "file" not in request.files:
        return jsonify({"status":"error","message":"No file uploaded"})
    
    file = request.files["file"]
    image = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(image, cv2.IMREAD_COLOR)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Detect faces
    face_locations = face_recognition.face_locations(rgb_image)
    face_encodings = face_recognition.face_encodings(rgb_image, face_locations)

    # Format response
    results = []
    for (top, right, bottom, left), encoding in zip(face_locations, face_encodings):
        results.append({
            "box": [top, right, bottom, left],
            "vector": encoding.tolist()  # Convert numpy array to list
        })

    return jsonify({ "status":"success", "result": results })

@app.route("/recognize", methods=["POST"])
def recognize_face():
    if "file" not in request.files:
        return jsonify({"status":"error","message":"No file uploaded"})

    known_image = face_recognition.load_image_file("static/default.jpg")
    known_encoding = face_recognition.face_encodings(known_image)[0]
    # print("Stored:",known_encoding)

    file = request.files["file"]
    image = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(image, cv2.IMREAD_COLOR)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    face_encodings = face_recognition.face_encodings(rgb_image)
    # print("Incoming:",face_encodings[0])
    results = face_recognition.compare_faces([known_encoding], face_encodings[0]) if face_encodings else [False]
    print(results)

    return jsonify({"status":"success","message":"Finish"})

@app.route("/compare", methods=["POST"])
def compare_faces():
    vector1 = request.form.get("vector1")
    vector2 = request.form.get("vector2")

    body = request.json()
    vector1 = body.get("vector1") if body else vector1
    vector2 = body.get("vector2") if body else vector2


    if vector1 and vector2:
        try:
            vec1 = np.array([float(x) for x in vector1.split(",")])
            vec2 = np.array([float(x) for x in vector2.split(",")])
        except ValueError:
            return jsonify({"status":"error","message":"Invalid vector format"})
        
        if vec1.shape != (128,) or vec2.shape != (128,):
            return jsonify({"status":"error","message":"Vectors must be of length 128"})

        euclidean_dist = euclidean_distance(vec1, vec2)
        cosine_sim = cosine_similarity(vec1, vec2)

        return jsonify({
            "status":"success",
            "euclidean_distance": euclidean_dist,
            "cosine_similarity": cosine_sim
        })
    else:
        return jsonify({"status":"error","message":"Both vector1 and vector2 are required"})

@app.errorhandler(Exception)
def handle_exception(e):
    return jsonify({
        "status": "error",
        "message": str(e),
        "type": e.__class__.__name__
    }), 500
