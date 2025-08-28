import cv2, os, time, glob

OUT_DIR = r"ds\images"
os.makedirs(OUT_DIR, exist_ok=True)

def count_images():
    exts = (".jpg", ".jpeg", ".png")
    return sum(1 for p in glob.glob(os.path.join(OUT_DIR, "*")) if p.lower().endswith(exts))

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

saved = count_images()
timelapse_on = False
tl_interval = 1.0   # seconds between frames when timelapse is ON
last_tl = 0.0
BURST_N = 6         # images per burst
BURST_GAP = 0.35    # seconds between burst frames

print("Controls: c=single  b=burst  t=toggle timelapse  q=quit")

while True:
    ok, frame = cap.read()
    if not ok:
        print("Camera read failed.")
        break

    now = time.time()
    # HUD
    hud1 = f"Saved: {saved}   [c: single] [b: burst x{BURST_N}] [t: timelapse {'ON' if timelapse_on else 'OFF'} {tl_interval:.1f}s] [q: quit]"
    cv2.putText(frame, hud1, (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)
    h, w = frame.shape[:2]
    gx, gy, gw, gh = int(w*0.15), int(h*0.35), int(w*0.7), int(h*0.3)
    cv2.rectangle(frame, (gx, gy), (gx+gw, gy+gh), (255,255,255), 2)
    cv2.putText(frame, "Keep plate roughly inside box", (gx, gy-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    # Timelapse capture
    if timelapse_on and (now - last_tl) >= tl_interval:
        fname = f"img_{int(now)}_{saved:04d}.jpg"
        cv2.imwrite(os.path.join(OUT_DIR, fname), frame)
        saved += 1
        last_tl = now

    cv2.imshow("Capture", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):  # single
        fname = f"img_{int(time.time())}_{saved:04d}.jpg"
        cv2.imwrite(os.path.join(OUT_DIR, fname), frame)
        saved += 1
        print("Saved:", fname)

    elif key == ord('b'):  # burst
        for i in range(BURST_N):
            ok2, fr2 = cap.read()
            if not ok2: break
            fname = f"img_{int(time.time())}_{saved:04d}.jpg"
            cv2.imwrite(os.path.join(OUT_DIR, fname), fr2)
            saved += 1
            print("Saved (burst):", fname)
            cv2.waitKey(int(BURST_GAP * 1000))

    elif key == ord('t'):  # toggle timelapse
        timelapse_on = not timelapse_on
        last_tl = 0.0

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
