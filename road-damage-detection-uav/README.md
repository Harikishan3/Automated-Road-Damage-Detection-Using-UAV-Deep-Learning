# Automated Road Damage Detection Using UAV & Deep Learning 🚧

A complete pipeline to **detect road damages** (potholes, cracks, rutting, patches) from **UAV (drone) imagery** using **YOLOv8**.

## ✨ Features
- UAV image **tiling** for large frames/orthomosaics
- Road damage detection using **YOLOv8**
- Merge overlapping detections with **NMS**
- Export detections as **GeoJSON** for GIS / simple web map
- Example **Leaflet web map viewer**

---

## 📂 Dataset
You can use public datasets like:
- RDD2022 – Multi-country road damage dataset: https://github.com/sekilab/RDD2022
- CRACK500 – High-res crack dataset: https://github.com/cuilimeng/CrackForest-dataset

**Directory layout** (put your data like this):
```
data/
  images/train/
  images/val/
  labels/train/
  labels/val/
```

---

## ⚡ Quickstart

```bash
# Clone repo
git clone https://github.com/<your-username>/road-damage-detection-uav.git
cd road-damage-detection-uav

# (Optional) Create a virtual env
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Train
```bash
# Update configs/road.yaml if you changed class names/paths
yolo task=detect mode=train model=yolov8s.pt data=configs/road.yaml epochs=100 imgsz=1280
```

### Inference
```bash
yolo task=detect mode=predict model=runs/detect/train/weights/best.pt source=data/images/val conf=0.25 save=True save_txt=True
```

### (Optional) Tiling for large images
```bash
python scripts/tile_images.py --input data/images/raw --output data/images/tiles --tile_size 1024 --overlap 200
```

### Merge detections from tiles
```bash
python scripts/merge_tiles_nms.py --input runs/detect/predict/labels --output merged_results.txt
```

### Export detections to GeoJSON
```bash
python scripts/to_geojson.py --detections merged_results.txt --geojson webmap/detections.geojson
```

> **Note:** The provided `to_geojson.py` assumes your detections are already in a consistent coordinate space (e.g., pixel coords or normalized). For actual geo-referencing, you will need image/GCP metadata to convert pixels → lat/lon.

---

## 🛠 Scripts
- `tile_images.py` – Split UAV images into tiles
- `merge_tiles_nms.py` – Merge overlapping detections (simple NMS)
- `to_geojson.py` – Export results as GeoJSON

---

## 🌍 Web Map
Open `webmap/index.html` in your browser to visualize `detections.geojson` on a Leaflet map.

---

## 📁 Project Structure
```
road-damage-detection-uav/
 ├─ README.md
 ├─ LICENSE
 ├─ .gitignore
 ├─ requirements.txt
 ├─ train_yolov8.sh
 ├─ configs/
 │   └─ road.yaml
 ├─ data/
 │   ├─ images/train/.gitkeep
 │   ├─ images/val/.gitkeep
 │   └─ labels/train/.gitkeep
 │       labels/val/.gitkeep
 ├─ scripts/
 │   ├─ tile_images.py
 │   ├─ merge_tiles_nms.py
 │   └─ to_geojson.py
 ├─ notebooks/
 │   └─ training.ipynb
 ├─ models/.gitkeep
 └─ webmap/
     ├─ index.html
     └─ detections.geojson (created by script)
```

---

## 📜 License
MIT License (see `LICENSE`)

## 🙌 Acknowledgements
- Ultralytics YOLOv8
- RDD2022 / CRACK500 authors