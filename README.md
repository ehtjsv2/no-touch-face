# no-touch-face
개발할 때, 얼굴에 손 대지말자. 트러블 난다. 얼굴과 손 인식을 통한 얼굴보호

## 프로젝트 설명

**no-touch-face**는 웹캠을 통해 실시간으로 **손가락이 얼굴에 닿는지 감지**하고, 일정 시간 이상 접촉 시 경고창을 띄워 얼굴 위생 및 트러블 예방을 돕는 Python 프로젝트입니다.  
MediaPipe Hands와 MediaPipe Face Detection을 활용해 정확하고 빠른 얼굴/손 인식을 제공합니다.

---

## ⚡ 주요 기능

- MediaPipe Face Detection으로 얼굴 영역 실시간 탐지
- MediaPipe Hands로 손가락 끝 좌표 추적
- 손가락 끝이 얼굴 영역 안에 일정 시간(기본 1초) 이상 접촉 시 경고
- 얼굴 영역과 손가락 위치를 OpenCV 창에 시각화
- Windows OS에서 경고창 팝업 제공
