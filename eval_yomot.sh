#!/bin/bash
source ~/anaconda3/etc/profile.d/conda.sh
conda  activate obtracking
cd path/to/YONTD-MOT
cp -r path/to/YONTD-MOT/oxts path/to/YONTD-MOT/data/KITTI/training
python kitti_main.py
#python sys.py