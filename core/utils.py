import face_recognition
import cv2
import numpy as np
from django.core.exceptions import ObjectDoesNotExist

def recognize_face(employee):
    # Load known face from employee's photo
    known_image = face_recognition.load_image_file(employee.photo.path)
    known_encoding = face_recognition.face_encodings(known_image)[0]

    # Capture from webcam
    video_capture = cv2.VideoCapture(0)
    ret, frame = video_capture.read()
    if not ret:
        return False

    # Find faces in captured frame
    rgb_frame = np.ascontiguousarray(frame[:, :, ::-1])  # Convert BGR to RGB
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces([known_encoding], face_encoding)
        if matches[0]:
            video_capture.release()
            return True

    video_capture.release()
    return False

def mark_attendance(empcode, is_checkin=True):
    from .models import Employee, Attendance
    from django.utils import timezone

    try:
        employee = Employee.objects.get(empcode=empcode)
        if not recognize_face(employee):
            return "Face not recognized."

        today = timezone.now().date()
        attendance, created = Attendance.objects.get_or_create(employee=employee, date=today)

        current_time = timezone.now().time()
        if is_checkin:
            if attendance.timein:
                return "Already checked in."
            attendance.timein = current_time
        else:
            if not attendance.timein:
                return "Check in first."
            if attendance.timeout:
                return "Already checked out."
            attendance.timeout = current_time

        attendance.save()
        return "Attendance marked successfully."
    except ObjectDoesNotExist:
        return "Employee not found."