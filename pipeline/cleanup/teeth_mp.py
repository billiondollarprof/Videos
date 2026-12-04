# Teeth finding with MediaPipe's Face Landmarker (an open-source model from Google, 478 face points). The inner-lip points give the exact opening of the
# mouth; the teeth are the bright, not-red pixels inside it. Steadier and more exact than guessing from colour alone.
import cv2, numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision as mpv

INNER = [78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 324, 318, 402, 317, 14, 87, 178, 88, 95]      # the inner edge of the lips
_lm = None
def landmarker(video=True):
    global _lm
    if _lm is None:
        opts = mpv.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path="work/face_landmarker.task"),
                                         running_mode=mpv.RunningMode.VIDEO if video else mpv.RunningMode.IMAGE, num_faces=1,
                                         min_face_detection_confidence=0.4, min_face_presence_confidence=0.4, min_tracking_confidence=0.4)
        _lm = mpv.FaceLandmarker.create_from_options(opts)
    return _lm

def mouth_polygon(frame_bgr, t_ms=None):
    lm = landmarker(t_ms is not None)
    img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB))
    r = lm.detect_for_video(img, int(t_ms)) if t_ms is not None else lm.detect(img)
    if not r.face_landmarks: return None
    h, w = frame_bgr.shape[:2]
    return np.array([[r.face_landmarks[0][i].x * w, r.face_landmarks[0][i].y * h] for i in INNER], np.float32)

def teeth_mask_from_polygon(frame_bgr, poly):
    h, w = frame_bgr.shape[:2]
    x0, y0 = max(int(poly[:, 0].min()) - 6, 0), max(int(poly[:, 1].min()) - 6, 0)
    x1, y1 = min(int(poly[:, 0].max()) + 7, w), min(int(poly[:, 1].max()) + 7, h)
    if x1 - x0 < 20 or y1 - y0 < 6: return None
    S = 4
    big = np.zeros(((y1 - y0) * S, (x1 - x0) * S), np.uint8)
    cv2.fillPoly(big, [np.round((poly - [x0, y0]) * S).astype(np.int32)], 255)
    inside = cv2.resize(big, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    inside = cv2.erode(inside, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))        # two pixels in from the lips, so no lip colour is touched
    roi = frame_bgr[y0:y1, x0:x1]
    lab = cv2.cvtColor(cv2.GaussianBlur(roi, (0, 0), 0.6), cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    ins = inside > 0.5
    if ins.sum() < 40: return None
    Lthr = max(105.0, float(np.percentile(L[ins], 40)))
    m = ((L > Lthr) & (a < 143) & ins).astype(np.float32)                      # bright and not red (the gums and tongue are red)
    # the LOWER teeth sit in the shadow of the lower lip: darker and yellower. In the lower part of the opening a looser rule is used (his note,
    # 2026-12-04: the bottom of the teeth is still not clean), but still not red, so the tongue and gums are never touched.
    yy = np.arange(y1 - y0, dtype=np.float32)[:, None] * np.ones((1, x1 - x0), np.float32)
    ys_in = yy[ins]; ycut = float(np.percentile(ys_in, 48))
    lowzone = (yy > ycut) & ins
    Llow = max(82.0, float(np.percentile(L[ins], 22)))
    m_low = (lowzone & (L > Llow) & (a < 146) & ((b - 128) > 3)).astype(np.uint8)
    # the loose rule counts only where it GROWS OUT OF teeth already found by the strict rule (at most 9 pixels): a bright patch on the lower lip is not
    # connected to any tooth, so it is never whitened (the blob he saw in the first seconds, 2026-12-04)
    grown = (m > 0).astype(np.uint8)
    for _ in range(9):
        grown = cv2.dilate(grown, np.ones((3, 3), np.uint8)) & np.maximum(m_low, (m > 0).astype(np.uint8))
    m = np.maximum(m, grown.astype(np.float32))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    full = np.zeros((h, w), np.float32); full[y0:y1, x0:x1] = m * inside
    return full
