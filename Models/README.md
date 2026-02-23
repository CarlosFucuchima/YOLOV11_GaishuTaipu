# Models

This directory contains the model configuration and label files.

## Model Weights

The trained model weights (`.pt` files) are **not included** in this repository due to their large size.

### How to obtain the model:

1. Train your own YOLOv11 classification model using [Ultralytics](https://docs.ultralytics.com/)
2. Place the trained `.pt` file in the appropriate model folder (e.g., `Models/GaishuModel/`)
3. Update the `.ini` configuration file with the correct model filename

### Configuration

Each model folder contains:
- `*.ini` - Configuration file (server port, send port, thresholds, model path, etc.)
- `LabelMap.txt` - Class label mapping
