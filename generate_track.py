import cv2
import numpy as np


def create_s_curve_points(width: int, height: int, segments: int = 200) -> np.ndarray:
    """Generate an 'S' shaped curve within the image bounds."""
    y = np.linspace(0.1 * height, 0.9 * height, segments)
    x = (0.5 * width) + 0.35 * width * np.sin(2 * np.pi * (y - y.min()) / (y.max() - y.min()))
    points = np.vstack((x, y)).T.astype(np.int32)
    return points.reshape((-1, 1, 2))


def generate_track_image(
    width: int = 600,
    height: int = 600,
    line_thickness: int = 20,
    background_color: int = 255,
) -> np.ndarray:
    """Create a white canvas and draw a thick S-shaped black line."""
    canvas = np.full((height, width, 3), background_color, dtype=np.uint8)
    curve_points = create_s_curve_points(width, height)
    cv2.polylines(canvas, [curve_points], isClosed=False, color=(0, 0, 0), thickness=line_thickness)
    return canvas


def main() -> None:
    track = generate_track_image()
    cv2.imwrite("track.png", track)


if __name__ == "__main__":
    main()

