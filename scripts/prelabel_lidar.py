"""Tạo đề xuất cuboid Car bằng PointPillars nuScenes của lab Day 14.

Chạy bằng Python trong môi trường Day 14 đã cài PyTorch CPU. Ví dụ từ gốc Day 27:
    <python-day14> scripts/prelabel_lidar.py --pointpillars <repo-day14> --seq data/sequence_01

Đề xuất theo frame được ghi ở local/prelabel/sequence_01/proposals.json. Mã ID
chỉ nhận diện từng đề xuất. Kiểm tra track, cuboid và ảnh trên CVAT trước khi sử dụng.
"""

import argparse
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np

from day27_geometry import read_pcd_xyz


ROOT = Path(__file__).resolve().parents[1]
PRACTICE_SEQUENCES = {f"sequence_{i:02d}" for i in range(1, 5)}


def to_vf_points(points):
    """Rotate Day 27 forward/left/up into the detector's VF axes and supply zero intensity."""
    cloud = np.zeros((len(points), 4), dtype=np.float32)
    cloud[:, 0] = points[:, 1]
    cloud[:, 1] = -points[:, 0]
    cloud[:, 2] = points[:, 2]
    return cloud


def to_day27_car(box, frame):
    yaw = (box["yaw"] + math.pi / 2 + math.pi) % math.tau - math.pi
    return {
        "track_id": f"f{frame:06d}-p{box['pp_id']:03d}",
        "cls": "Car",
        "x": -box["y"],
        "y": box["x"],
        "z": box["z"],
        "l": box["length"],
        "w": box["width"],
        "h": box["height"],
        "yaw": yaw,
        "score": box["score"],
        "points_in_box": box["npts"],
    }


def predict_frames(detector, files, car_id):
    frames = []
    for path in files:
        frame = int(path.stem)
        points = read_pcd_xyz(path)
        predictions = detector.detect(to_vf_points(points)) if len(points) else []
        objects = [to_day27_car(box, frame) for box in predictions if box["label"] == car_id]
        frames.append({"frame": frame, "objects": objects})
        print(f"{frame:06d}: {len(objects)} cuboid Car", flush=True)
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pointpillars", required=True, type=Path, help="thư mục repo Day 14")
    parser.add_argument("--seq", required=True, type=Path, help="thư mục sequence thực hành 01–04")
    parser.add_argument("--score-thr", type=float, default=0.1, help="điểm tin cậy tối thiểu của mô hình")
    parser.add_argument("--min-points", type=int, default=0, help="số điểm hỗ trợ tối thiểu")
    args = parser.parse_args()
    seq = args.seq.resolve()
    if seq.name not in PRACTICE_SEQUENCES:
        parser.error("--seq phải là một sequence thực hành từ sequence_01 đến sequence_04")
    if not 0 <= args.score_thr <= 1 or args.min_points < 0:
        parser.error("--score-thr phải trong [0, 1] và --min-points phải không âm")
    files = sorted((seq / "lidar").glob("[0-9][0-9][0-9][0-9][0-9][0-9].pcd"))
    if not files:
        parser.error(f"không tìm thấy PCD dạng lidar/NNNNNN.pcd trong {seq}")

    pointpillars = args.pointpillars.resolve()
    if not (pointpillars / "vf_pp/nuscenes.py").is_file():
        parser.error("không tìm thấy vf_pp/nuscenes.py trong repo Day 14")
    sys.path.insert(0, str(pointpillars))
    from vf_pp.core import VF_NAMES
    from vf_pp.nuscenes import Detector, MODEL, WEIGHTS_SHA256

    car_id = next(class_id for class_id, name in VF_NAMES.items() if name == "Car")
    detector = Detector(args.score_thr, args.min_points)
    frames = predict_frames(detector, files, car_id)

    out = ROOT / "local" / "prelabel" / seq.name / "proposals.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "sequence": seq.name,
        "model": MODEL,
        "weights_sha256": WEIGHTS_SHA256,
        "score_thr": args.score_thr,
        "min_points": args.min_points,
        "frames": frames,
    }
    with TemporaryDirectory(dir=out.parent) as directory:
        temporary = Path(directory) / out.name
        with temporary.open("w", encoding="utf-8") as handle:
            json.dump(record, handle, indent=2, allow_nan=False)
            handle.write("\n")
        temporary.replace(out)
    print(f"{sum(len(frame['objects']) for frame in frames)} đề xuất -> {out}")


if __name__ == "__main__":
    main()
