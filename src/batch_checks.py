"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Screening rules follow audit_plan.md. Flags select boxes to inspect; they are not verdicts.
"""

import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def heading_gap(box, ctx):
    cars = [other for other in ctx.neighbors(box, 8) if other["label"] == "Car"]
    if not cars:
        return None
    car = min(cars, key=lambda b: math.hypot(b["x"] - box["x"], b["y"] - box["y"]))
    return abs(math.degrees(math.remainder(box["yaw"] - car["yaw"], math.tau)))


def measure_box(box, ctx):
    points = ctx.points_in(box)
    ground = ctx.ground_z(box)
    box["ground_gap"] = None if ground is None else base(box) - ground
    box["point_count"] = len(points)
    box["center_distance"] = None
    if len(points) >= 5:
        centroid = points[:, :3].mean(axis=0, dtype=np.float64)
        box["center_distance"] = math.dist(centroid, (box["x"], box["y"], box["z"]))
    box["yaw_gap"] = heading_gap(box, ctx) if box["label"] == "Cyclist" else None


def rule_heading(box, ctx):
    return ["E1"] if box["yaw_gap"] is not None and box["yaw_gap"] > 135 else []


def rule_center(box, ctx):
    return ["E7"] if box["center_distance"] is not None and box["center_distance"] > 0.30 else []

def rule_base(box, ctx):
    if "ground_gap" in box:
        gap = box["ground_gap"]
    else:
        ground = ctx.ground_z(box)
        gap = None if ground is None else base(box) - ground
    return ["E2"] if gap is not None and abs(gap) > 0.3 else []


def rule_size(box, ctx):
    bounds = SIZES[box["label"]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    n = box["point_count"] if "point_count" in box else len(ctx.points_in(box))
    return ["E6"] if n < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def sample_info(boxes):
    return {"n": len(boxes), "frames": len({b["frame"] for b in boxes})}


def med(values):
    return statistics.median(values) if values else None


def examples(boxes, score):
    """Return one high-scoring candidate per frame, without counting an opening."""
    result, seen = [], set()
    for box in sorted(boxes, key=score, reverse=True):
        if box["frame"] not in seen:
            result.append({"frame": box["frame"], "box_id": box["box_id"], "score": round(score(box), 4)})
            seen.add(box["frame"])
        if len(result) == 3:
            break
    return result


def lot_result(kind, evidence):
    return {"flag": bool(evidence), "type": kind if evidence else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    evidence = {}
    for cls, group in ctx.groups.items():
        if len(group) < 5:
            continue
        ref = REF_BASE[cls]
        median = ctx.stats[cls]["median_base"]
        delta = median - ref
        if abs(delta) > 0.25:
            evidence[f"median_base_{cls.lower()}"] = median
            evidence[cls] = {"reference": ref, "delta": delta,
                             "candidates": examples(group, lambda b: math.copysign(1, delta) * (base(b) - ref))}
    return lot_result("L-Z", evidence)


def batch_rule_size(lot, ctx):
    evidence = {}
    for cls, group in ctx.groups.items():
        if len(group) < 5:
            continue
        for edge, (low, high) in zip("lwh", SIZES[cls]):
            median = ctx.stats[cls]["median_lwh"][edge]
            if low <= median <= high:
                continue
            sign, bound = (-1, low) if median < low else (1, high)
            outside = [b for b in group if sign * (b[edge] - bound) > 0]
            evidence[f"{cls}:{edge}"] = {"median": median, "range": [low, high], "n_outside_side": len(outside),
                                        "n": len(group), "candidates": examples(outside, lambda b: sign * (b[edge] - bound))}
    return lot_result("L-SIZE", evidence)


def batch_rule_yaw(lot, ctx):
    paired = [b for b in ctx.groups["Cyclist"] if b["yaw_gap"] is not None]
    evidence = {}
    reverse = [b for b in paired if b["yaw_gap"] > 135]
    if len(paired) >= 5 and reverse:
        evidence = {"n_reverse": len(reverse), "n_paired": len(paired), "rate": len(reverse) / len(paired),
                    "candidates": examples(reverse, lambda b: b["yaw_gap"])}
    return lot_result("L-YAW", evidence)


def batch_rule_xy(lot, ctx):
    evidence = {}
    for cls, group in ctx.groups.items():
        usable = [b for b in group if b["center_distance"] is not None]
        if len(usable) < 5:
            continue
        median = ctx.stats[cls]["median_center_distance"]
        if median > 0.30:
            evidence[cls] = {**sample_info(usable), "median_distance_3d": median,
                             "candidates": examples(usable, lambda b: b["center_distance"])}
    return lot_result("L-XY", evidence)


def class_stats(group, cls):
    ground = [b for b in group if b["ground_gap"] is not None]
    paired = [b for b in group if b["yaw_gap"] is not None]
    offsets = [b for b in group if b["center_distance"] is not None]
    inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
    counts = Counter(code for b in group for code in b["codes"])
    eligible = {"E1": len(paired), "E2": len(ground), "E3": len(group), "E6": len(group), "E7": len(offsets)}
    return {**sample_info(group), "median_base": med([base(b) for b in group]),
            "ground_sample": sample_info(ground), "median_ground_gap": med([b["ground_gap"] for b in ground]),
            "median_abs_ground_gap": med([abs(b["ground_gap"]) for b in ground]),
            "median_lwh": {k: med([b[k] for b in group]) for k in "lwh"}, "fraction_inside_4_3": inside / len(group),
            "yaw_sample": sample_info(paired), "offset_sample": sample_info(offsets), "median_center_distance": med([b["center_distance"] for b in offsets]),
            "sparse_boxes": len(group) - len(offsets), "empty_boxes": sum(b["point_count"] == 0 for b in group),
            "box_flags": {code: {"count": counts[code], "eligible": n, "rate": counts[code] / n if n else None}
                          for code, n in eligible.items()} | dict.fromkeys(("E4", "E5", "E8"))}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        ctx.groups = defaultdict(list)
        for box in boxes:
            measure_box(box, ctx)
            box["codes"] = set()
            for rule_name, rule in box_rules:
                codes = rule(box, ctx)
                box["codes"].update(codes)
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name) for code in codes)
            ctx.groups[box["label"]].append(box)
        ctx.stats = {cls: class_stats(group, cls) for cls, group in ctx.groups.items()}
        for stats in ctx.stats.values():
            stats["fraction_of_lot"] = stats["n"] / len(boxes)
        table.extend(class_table(name, boxes))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        if not entries:
            entries.append({"lot": name, "flag": False, "type": "L-NONE", "evidence": {}})
        entries[0]["evidence"]["class_stats"] = ctx.stats
        report.extend(entries)
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
