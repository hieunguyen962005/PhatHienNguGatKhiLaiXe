import cv2
import mediapipe as mp
import pygame

# === Âm thanh cảnh báo ===
pygame.mixer.init()
warning_sound = pygame.mixer.Sound("D:/ChuyenDoiSo/warning.mp3")
is_playing = False

def play_sound():
    global is_playing
    if not is_playing:
        warning_sound.play(-1)
        is_playing = True

def stop_sound():
    global is_playing
    if is_playing:
        warning_sound.stop()
        is_playing = False

# === Khởi tạo MediaPipe ===
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=5,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)

# === Hàm tính toán EAR (Eye Aspect Ratio) ===
def eye_aspect_ratio(landmarks, eye_indices):
    def euclidean_dist(a, b):
        return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5
    p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in eye_indices]
    vertical1 = euclidean_dist(p2, p6)
    vertical2 = euclidean_dist(p3, p5)
    horizontal = euclidean_dist(p1, p4)
    return (vertical1 + vertical2) / (2.0 * horizontal)

# === Hàm tính toán MAR (Mouth Aspect Ratio) ===
def mouth_aspect_ratio(landmarks, mouth_indices):
    def euclidean_dist(a, b):
        return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5
    p1, p2, p3, p4, p5, p6 = [landmarks[i] for i in mouth_indices]
    vertical1 = euclidean_dist(p2, p6)
    vertical2 = euclidean_dist(p3, p5)
    horizontal = euclidean_dist(p1, p4)
    return (vertical1 + vertical2) / (2.0 * horizontal)

# === Camera
cap = cv2.VideoCapture(0)

# === Ngưỡng
EAR_THRESHOLD = 0.25        # Ngưỡng nhắm mắt
EAR_CONSEC_FRAMES = 40      # Số frame liên tiếp để coi là buồn ngủ
MAR_THRESHOLD = 0.6         # Ngưỡng ngáp
MAR_CONSEC_FRAMES = 15      # Số frame liên tiếp để coi là ngáp

# === Theo dõi
counters = {}

# === Landmark của mắt và miệng ===
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [263, 387, 385, 362, 380, 373]
MOUTH = [61, 81, 13, 311, 308, 402]

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    detections = face_detection.process(rgb_frame)
    results = face_mesh.process(rgb_frame)

    sleepy_faces = 0

    if results.multi_face_landmarks and detections.detections:
        for idx, (face_landmarks, detection) in enumerate(zip(results.multi_face_landmarks, detections.detections)):
            landmarks = face_landmarks.landmark

            # Tính EAR và MAR
            left_ear = eye_aspect_ratio(landmarks, LEFT_EYE)
            right_ear = eye_aspect_ratio(landmarks, RIGHT_EYE)
            ear = (left_ear + right_ear) / 2.0

            mar = mouth_aspect_ratio(landmarks, MOUTH)

            if idx not in counters:
                counters[idx] = {"ear": 0, "mar": 0}

            # Buồn ngủ (mắt nhắm)
            if ear < EAR_THRESHOLD:
                counters[idx]["ear"] += 1
            else:
                counters[idx]["ear"] = 0

            # Ngáp (miệng mở)
            if mar > MAR_THRESHOLD:
                counters[idx]["mar"] += 1
            else:
                counters[idx]["mar"] = 0

            # ==== Tổng hợp trạng thái ====
            status = []
            if counters[idx]["ear"] >= EAR_CONSEC_FRAMES:
                sleepy_faces += 1
                status.append("SLEEPY")
            if counters[idx]["mar"] >= MAR_CONSEC_FRAMES:
                sleepy_faces += 1
                status.append("YAWNING")

            # Vẽ bounding box và trạng thái
            bboxC = detection.location_data.relative_bounding_box
            ih, iw, _ = frame.shape
            x, y, w, h = int(bboxC.xmin * iw), int(bboxC.ymin * ih), int(bboxC.width * iw), int(bboxC.height * ih)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"Face {idx+1} EAR:{ear:.2f} MAR:{mar:.2f}",
                        (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            cv2.putText(frame, f"Status: {' | '.join(status)}",
                        (x, y - 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    # === Âm thanh: chỉ phát khi có buồn ngủ/ngáp ===
    if sleepy_faces > 0:
        play_sound()
    else:
        stop_sound()

    cv2.imshow("Eye & Mouth Detection", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
