#!/usr/bin/env bash
set -e

# Example training script
yolo task=detect mode=train model=yolov8s.pt data=configs/road.yaml epochs=100 imgsz=1280