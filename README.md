# Gaishu Tape Classification Server

![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)

Object classification service using YOLOv11 (Ultralytics). Communicates via TCP socket for integration with external systems.

## License

This project is distributed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.
See the [LICENSE](LICENSE) file for details.

This project uses [Ultralytics](https://github.com/ultralytics/ultralytics) which is licensed under AGPL-3.0.

## Architecture

```
External App ──TCP Socket──> Classification Server (this app)
                                 └── Model (port A) ──> Results via TCP (port B)
```

The classification server receives images via TCP socket, runs inference using a YOLOv11 classification model, and sends back the results to the configured port.

## Requirements

- Python 3.8+
- (Optional) NVIDIA GPU with CUDA for accelerated inference

## Installation

```bash
git clone https://github.com/CarlosFucuchima/YOLOV11_GaishuTaipu.git
cd YOLOV11_GaishuTaipu
pip install -r requirements.txt
```

## Model Setup

1. Train a YOLOv11 classification model or obtain a pre-trained `.pt` file.
2. Place the model file in the corresponding folder under `Models/` (e.g., `Models/GaishuModel/`).
3. Edit the `.ini` configuration file with the correct model filename and settings.

See [Models/README.md](Models/README.md) for more details.

## Configuration

Edit the `.ini` file in the model folder (e.g., `Models/GaishuModel/Gaishu_Model.ini`):

| Parameter | Description | Example |
|-----------|-------------|---------|
| ServerPort | TCP port to receive images | 65304 |
| SendPort | TCP port to send results | 65305 |
| MinThrehVal | Minimum confidence threshold | 0.4 |
| ModelPath | Path to model folder | Models/GaishuModel |
| ModelName | Model file name | model.pt |
| Mode | cpu or 0 (GPU) | cpu |
| ColorMode | Color conversion (0 or BGR2RGB) | 0 |

## Usage

```bash
python main.py
```

The server starts minimized and listens for incoming images on the configured port.

## Socket Protocol

**Input:** JPEG/PNG image as raw bytes via TCP on the server port.

**Output:** Results sent to the configured send port in the format:
```
b<x1>,<y1>,<x2>,<y2>|*<label>|s<score>|<transfer_ms>|<total_ms>
```

## Credits

- [Ultralytics](https://github.com/ultralytics/ultralytics) - YOLOv11 inference framework
