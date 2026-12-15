# Reference timings (best of 5, ms) for tests/bench_pixels.tg. Needs numpy, Pillow, opencv-python.
import time, numpy as np, cv2
from PIL import Image
rng = np.random.default_rng(1)
rgba = rng.integers(0, 256, (1080, 1920, 4), dtype=np.uint8)
rgb = np.ascontiguousarray(rgba[:, :, :3])
gray = np.ascontiguousarray(rgba[:, :, 0])
bg = rng.integers(0, 256, (1080, 1920, 4), dtype=np.uint8)
def best(f, n=5):
    r = 1e9
    for _ in range(n):
        t = time.perf_counter(); f(); r = min(r, time.perf_counter() - t)
    return round(r * 1000, 1)
pil = Image.fromarray(rgba, "RGBA"); pil_rgb = Image.fromarray(rgb); pil_g = Image.fromarray(gray)
M = np.array([[.3, .59, .11]] * 3, np.float32)
def over():
    a = rgba[..., 3:4].astype(np.float32) / 255
    return (rgba[..., :3] * a + bg[..., :3] * (1 - a)).astype(np.uint8)
rows = {
 "matrix_swizzle_lut": lambda: rgba[:, :, [2, 1, 0, 3]].copy(),
 "matrix_gray_mix": lambda: cv2.transform(rgb, M),
 "gray8_filter3": lambda: cv2.filter2D(gray, -1, np.ones((3, 3), np.float32) / 9, borderType=cv2.BORDER_REPLICATE),
 "swap_rb": lambda: cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA),
 "over_in_place": over, "over_at": over,
 "crop_1000x800": lambda: rgba[100:900, 100:1100].copy(),
 "resize_rgba_half": lambda: cv2.resize(rgba, (960, 540), interpolation=cv2.INTER_AREA),
 "resize_rgba_third": lambda: cv2.resize(rgba, (640, 360), interpolation=cv2.INTER_AREA),
 "resize_rgba_x1.5": lambda: cv2.resize(rgba, (1280, 720), interpolation=cv2.INTER_AREA),
 "resize_gray_third": lambda: cv2.resize(gray, (640, 360), interpolation=cv2.INTER_AREA),
 "resize_rgb_third": lambda: cv2.resize(rgb, (640, 360), interpolation=cv2.INTER_AREA),
 "pil_resize_rgba_third_box": lambda: pil.resize((640, 360), Image.BOX),
}
for k, f in rows.items():
    print("REF", k, best(f))
