import cv2
import mediapipe as mp
import ctypes
import numpy as np
import time

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)
mp_draw = mp.solutions.drawing_utils

# MediaPipe Face Detection
mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.5)

# 손가락 끝 landmark 인덱스
fingertips = [4, 8, 12, 16, 20]

# 웹캠
cap = cv2.VideoCapture(0)

# 시간 체크 변수
contact_start_time = None
last_alert_time = 0
alert_delay = 2  # 경고 최소 간격(초)
contact_threshold = 1  # 얼굴 접촉 지속 시간(초)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    height, width, _ = frame.shape
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # 얼굴 탐지
    face_results = face_detection.process(frame_rgb)
    face_boxes = []

    if face_results.detections:
        for detection in face_results.detections:
            bboxC = detection.location_data.relative_bounding_box
            x = int(bboxC.xmin * width)
            y = int(bboxC.ymin * height)
            w = int(bboxC.width * width)
            h = int(bboxC.height * height)
            face_boxes.append((x, y, w, h))
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # 손 탐지
    hands_results = hands.process(frame_rgb)
    hand_touching_face = False  # 이번 프레임에서 얼굴 접촉 여부

    if hands_results.multi_hand_landmarks:
        for hand_landmarks in hands_results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # 손가락 끝 좌표
            tip_coords = np.array([[int(hand_landmarks.landmark[i].x * width),
                                    int(hand_landmarks.landmark[i].y * height)] for i in fingertips])

            # 얼굴 영역과 겹치는지 체크
            for (x, y, w, h) in face_boxes:
                if np.any((tip_coords[:,0] >= x) & (tip_coords[:,0] <= x+w) &
                          (tip_coords[:,1] >= y) & (tip_coords[:,1] <= y+h)):
                    hand_touching_face = True
                    break  # 하나라도 겹치면 이번 프레임 접촉으로 판단

    # 얼굴 접촉 지속 시간 체크
    current_time = time.time()
    if hand_touching_face:
        if contact_start_time is None:
            contact_start_time = current_time  # 접촉 시작 시간 기록
        elif current_time - contact_start_time >= contact_threshold:
            # 경고 최소 간격 체크
            if current_time - last_alert_time >= alert_delay:
                cv2.putText(frame, "Hand near face!", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                ctypes.windll.user32.MessageBoxW(0, "손가락이 얼굴에 닿았어요!", "경고", 0x30)
                last_alert_time = current_time
    else:
        contact_start_time = None  # 접촉 없으면 초기화

    cv2.imshow("Face & Hands", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC 종료
        break

cap.release()
cv2.destroyAllWindows()
