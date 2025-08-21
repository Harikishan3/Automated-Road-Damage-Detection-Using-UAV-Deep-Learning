"""
Tile large UAV images into smaller patches for training/inference.
Usage:
    python scripts/tile_images.py --input data/images/raw --output data/images/tiles --tile_size 1024 --overlap 200
"""

import os
import cv2
import argparse

def tile_image(img_path, out_dir, tile_size=1024, overlap=200):
    img = cv2.imread(img_path)
    if img is None:
        print(f"[WARN] Could not read image: {img_path}")
        return
    h, w = img.shape[:2]
    step = max(1, tile_size - overlap)
    count = 0

    for y in range(0, h - tile_size + 1, step):
        for x in range(0, w - tile_size + 1, step):
            tile = img[y:y+tile_size, x:x+tile_size]
            out_name = f"{os.path.splitext(os.path.basename(img_path))[0]}_{y}_{x}.jpg"
            out_path = os.path.join(out_dir, out_name)
            cv2.imwrite(out_path, tile)
            count += 1

    print(f"[INFO] {img_path}: wrote {count} tiles to {out_dir}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input image folder")
    parser.add_argument("--output", required=True, help="Output tiles folder")
    parser.add_argument("--tile_size", type=int, default=1024)
    parser.add_argument("--overlap", type=int, default=200)
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    for file in os.listdir(args.input):
        if file.lower().endswith((".jpg", ".png", ".jpeg", ".tif", ".tiff")):
            tile_image(os.path.join(args.input, file), args.output, args.tile_size, args.overlap)

if __name__ == "__main__":
    main()