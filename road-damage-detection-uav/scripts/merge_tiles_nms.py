"""
Merge YOLO detection results from tiled images using Non-Maximum Suppression (NMS).
Usage:
    python scripts/merge_tiles_nms.py --input runs/detect/predict/labels --output merged_results.txt
Notes:
    - This simple merger assumes all boxes are in the *same* coordinate frame (e.g., normalized).
    - If you tiled images with offsets, you should add (x_offset, y_offset) back before merging.
"""

import os
import argparse
import numpy as np

def nms(boxes, scores, iou_thresh=0.5):
    if len(boxes) == 0:
        return []
    idxs = scores.argsort()[::-1]
    keep = []
    while len(idxs) > 0:
        i = idxs[0]
        keep.append(i)
        if len(idxs) == 1:
            break
        xx1 = np.maximum(boxes[i, 0], boxes[idxs[1:], 0])
        yy1 = np.maximum(boxes[i, 1], boxes[idxs[1:], 1])
        xx2 = np.minimum(boxes[i, 2], boxes[idxs[1:], 2])
        yy2 = np.minimum(boxes[i, 3], boxes[idxs[1:], 3])

        inter = np.maximum(0, xx2 - xx1) * np.maximum(0, yy2 - yy1)
        area_i = (boxes[i, 2]-boxes[i, 0]) * (boxes[i, 3]-boxes[i, 1])
        area_rest = (boxes[idxs[1:], 2]-boxes[idxs[1:], 0]) * (boxes[idxs[1:], 3]-boxes[idxs[1:], 1])
        denom = (area_i + area_rest - inter)
        iou = np.divide(inter, denom, out=np.zeros_like(inter), where=denom>0)

        idxs = idxs[1:][iou <= iou_thresh]
    return keep

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Folder with YOLO txt results")
    parser.add_argument("--output", required=True, help="Merged output file")
    parser.add_argument("--iou", type=float, default=0.5, help="IoU threshold for NMS")
    args = parser.parse_args()

    all_boxes, all_scores, all_classes = [], [], []

    for file in os.listdir(args.input):
        if file.endswith(".txt"):
            with open(os.path.join(args.input, file)) as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) < 6:
                        # YOLO txt sometimes: class x y w h (no conf)
                        if len(parts) == 5:
                            c, x, y, w, h = map(float, parts)
                            conf = 1.0
                        else:
                            continue
                    else:
                        c, x, y, w, h, conf = map(float, parts[:6])

                    # convert cx,cy,w,h (normalized [0,1]) -> x1,y1,x2,y2
                    x1, y1 = x - w/2, y - h/2
                    x2, y2 = x + w/2, y + h/2
                    all_boxes.append([x1, y1, x2, y2])
                    all_scores.append(conf)
                    all_classes.append(int(c))

    boxes = np.array(all_boxes, dtype=float)
    scores = np.array(all_scores, dtype=float)
    classes = np.array(all_classes, dtype=int)

    keep = nms(boxes, scores, iou_thresh=args.iou)

    with open(args.output, "w") as f:
        for i in keep:
            f.write(f"{classes[i]} {boxes[i][0]} {boxes[i][1]} {boxes[i][2]} {boxes[i][3]} {scores[i]}\n")

    print(f"[INFO] Wrote merged results to {args.output} (kept {len(keep)} boxes)")

if __name__ == "__main__":
    main()