from flask import Flask, render_template, Response
import cv2
import csv
import os

app = Flask(__name__)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Campus Information Page
@app.route("/campus")
def campus():
    return render_template("campus.html")


# Attendance Page
@app.route("/attendance")
def attendance():
    records = []

    if os.path.exists("attendance.csv"):
        with open("attendance.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                records.append(row)

    return render_template("attendance.html", records=records)


# Face Detection Camera
def generate_frames():
    camera = cv2.VideoCapture(0)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    while True:
        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray, 1.3, 5
        )

        for (x, y, w, h) in faces:
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        ret, buffer = cv2.imencode(".jpg", frame)

        if not ret:
            continue

        frame = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame +
            b"\r\n"
        )

    camera.release()


# Camera Page
@app.route("/camera")
def camera():
    return render_template("camera.html")


# Camera Video Feed
@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    app.run(
        debug=False,
        host="127.0.0.1",
        port=5001,
        threaded=True
    )