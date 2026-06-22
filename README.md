# AttendAI Smart Face Recognition System

## Project Overview

AttendAI is a Streamlit-based attendance application that identifies a student from a live webcam feed and records attendance automatically.
It uses DeepFace for face embedding comparison, OpenCV for camera capture, and a CSV file for storing daily attendance records.
The app is designed to be simple to use: switch on the camera, detect a known face, and log the result with time and date.

## How The System Works

1. The app opens in Streamlit and waits for the camera toggle.
2. The webcam frame is scanned against the known face embedding data.
3. When a match is found, the student's details are shown and attendance is written into the CSV file.

## File Guide

### `main.py`

This is the Streamlit entry point and the main user interface.
It builds the sidebar, page layout, and camera toggle control.
It also makes sure the attendance file exists before scanning starts.

### `camera.py`

This file controls the webcam loop and live video display.
It captures frames, sends them to the recognition function, and updates the UI with results.
It also shows student details and attendance status while the camera is running.

### `face_recognition.py`

This file handles face matching logic using DeepFace embeddings.
It loads known face images, creates embeddings, and compares them with the live frame.
If a match passes the threshold, it returns the student name and profile data.

### `attendance.py`

This file manages the attendance CSV file.
It creates the file when it does not exist and appends new entries with date and time.
It also prevents duplicate attendance for the same student on the same day.

### `students.py`

This file stores the student database used by the app.
Each student record includes ID, branch, year, and email.
The recognition module uses this data to show details after a successful match.

### `attendance_record.csv`

This is the output file where attendance is saved.
Each row contains the student name, date, and time of marking.
The file is updated automatically by the app and does not need manual editing.

### `Known_Faces/`

This folder contains the reference images used for recognition.
Each image should match a student in the recognition mapping inside `face_recognition.py`.
The clearer the image, the more reliable the face matching will be.

## Execution Process

### 1) Open the project folder

Open a terminal in the root project directory where `main.py` is located.

### 2) Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3) Install the required packages

```powershell
pip install -r requirements.txt
```

Once the virtual environment is activated (you will see `(.venv)` in your terminal prompt), simply use `pip` and `python` commands directly without any path prefix.

### 4) Check the face images

Make sure the matching face image exists inside `Known_Faces/`.
The image name used in `face_recognition.py` must point to the correct file.
Use a clear front-facing photo for the best recognition quality.

### 5) Start the app

```powershell
streamlit run main.py
```

This command starts the Streamlit app directly from the project root.
Make sure the virtual environment is still activated before running this command.

### 6) Use the app

Open the browser link shown by Streamlit.
Turn on the camera toggle from the sidebar to start recognition.
When a known face is detected, attendance is saved automatically in `attendance_record.csv`.

## Quick Notes

Allow webcam permission in your browser and make sure the camera is not being used by another app.
If recognition feels unstable, use a better-lit image and keep the face centered in the camera view.
If a package install fails on your system, install the missing dependency and rerun the same start command.

### Troubleshooting

**Issue: Path with `/d:/Python` does not work**

This happens when you run a command with Unix-style path separators in Windows PowerShell.
If your venv is activated (indicated by `(.venv)` in the prompt), just use `pip` or `python` directly instead of the full path.
Never run `/d:/...` in PowerShell; use `d:\...` with backslashes or just use `python` if the environment is active.
