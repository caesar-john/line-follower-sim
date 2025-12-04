import cv2
import numpy as np
from pathlib import Path


TRACK_PATH = Path("track.png")
ROBOT_RADIUS = 8
FORWARD_STEP = 2
KP = 0.005  # simple proportional gain
ROI_WIDTH = 120
ROI_HEIGHT = 40
ROI_OFFSET = 15  # distance below the robot center


def clamp(value: float, min_value: float, max_value: float) -> float:
    return max(min_value, min(max_value, value))


def load_track() -> np.ndarray:
    if not TRACK_PATH.exists():
        raise FileNotFoundError(f"Track image not found at {TRACK_PATH.resolve()}")
    image = cv2.imread(str(TRACK_PATH))
    if image is None:
        raise RuntimeError("Failed to load track image.")
    return image


def compute_centroid(binary_roi: np.ndarray, roi_origin: tuple[int, int]) -> tuple[int, int] | None:
    moments = cv2.moments(binary_roi)
    if moments["m00"] == 0:
        return None
    cx = int(moments["m10"] / moments["m00"])
    cy = int(moments["m01"] / moments["m00"])
    return roi_origin[0] + cx, roi_origin[1] + cy


def main() -> None:
    track = load_track()
    height, width = track.shape[:2]
    robot_pos = np.array([width // 2, height - 30], dtype=np.float32)

    while True:
        frame = track.copy()
        roi_top = int(robot_pos[1] + ROI_OFFSET)
        roi_bottom = roi_top + ROI_HEIGHT
        roi_left = int(robot_pos[0] - ROI_WIDTH // 2)
        roi_right = roi_left + ROI_WIDTH

        # Ensure ROI stays within bounds
        roi_top = clamp(roi_top, 0, height - ROI_HEIGHT)
        roi_bottom = clamp(roi_bottom, ROI_HEIGHT, height)
        roi_left = clamp(roi_left, 0, width - ROI_WIDTH)
        roi_right = clamp(roi_right, ROI_WIDTH, width)

        roi_top = int(roi_top)
        roi_bottom = int(roi_bottom)
        roi_left = int(roi_left)
        roi_right = int(roi_right)

        roi = frame[roi_top:roi_bottom, roi_left:roi_right]
        gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        _, thresh_roi = cv2.threshold(gray_roi, 60, 255, cv2.THRESH_BINARY_INV)

        centroid = compute_centroid(thresh_roi, (roi_left, roi_top))

        image_center = width // 2
        if centroid is not None:
            error = centroid[0] - image_center
            robot_pos[0] += KP * error
            cv2.circle(frame, centroid, 5, (0, 255, 0), -1)
        else:
            error = 0.0

        robot_pos[0] = clamp(robot_pos[0], ROBOT_RADIUS, width - ROBOT_RADIUS)
        robot_pos[1] -= FORWARD_STEP
        if robot_pos[1] < ROBOT_RADIUS:
            robot_pos[1] = ROBOT_RADIUS

        cv2.rectangle(frame, (roi_left, roi_top), (roi_right, roi_bottom), (255, 0, 0), 1)
        cv2.circle(frame, (int(robot_pos[0]), int(robot_pos[1])), ROBOT_RADIUS, (0, 0, 255), -1)

        cv2.imshow("Line Follower Simulation", frame)
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

