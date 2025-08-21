"""
Convert YOLO detection results into GeoJSON (for GIS/web mapping).
Assumes detections are in a consistent coordinate frame (e.g., normalized or pixel).

Usage:
    python scripts/to_geojson.py --detections merged_results.txt --geojson webmap/detections.geojson --normalized

Notes:
    - If --normalized is passed, the script expects boxes in normalized [0,1] coords and scales them to a unit extent.
    - For real geo-referencing (lat/lon), you must map pixel coordinates to geospatial coordinates using image metadata/GCPs.
"""

import json
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--detections", required=True, help="Merged detection results txt")
    parser.add_argument("--geojson", required=True, help="Output GeoJSON file")
    parser.add_argument("--normalized", action="store_true", help="Boxes are in normalized [0,1] coords")
    args = parser.parse_args()

    features = []
    with open(args.detections) as f:
        for line in f:
            cls, x1, y1, x2, y2, conf = line.strip().split()
            x1, y1, x2, y2 = map(float, (x1, y1, x2, y2))
            conf = float(conf)

            # If normalized, keep as-is in a unit [0,1] space for the demo
            coords = [[
                [x1, y1],
                [x2, y1],
                [x2, y2],
                [x1, y2],
                [x1, y1]
            ]]

            features.append({
                "type": "Feature",
                "properties": {"class": int(float(cls)), "confidence": conf},
                "geometry": {"type": "Polygon", "coordinates": coords}
            })

    geojson = {"type": "FeatureCollection", "features": features}
    with open(args.geojson, "w") as f:
        json.dump(geojson, f, indent=2)

    print(f"[INFO] Wrote GeoJSON to {args.geojson} with {len(features)} features")

if __name__ == "__main__":
    main()