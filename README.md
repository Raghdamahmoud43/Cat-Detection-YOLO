# Cat Detection using YOLOv8n

A Computer Vision project that uses **YOLOv8n** to detect cats in images using deep learning and object detection techniques.

## Project Overview
The model was fine-tuned using the Ultralytics YOLOv8n architecture for 30 epochs to detect a single object class: **Cat**.

## Model Performance

Validation results at Epoch 30:

| Metric | Score |
|---|---:|
| Precision | 95.11% |
| Recall | 85.78% |
| mAP50 | 94.53% |
| mAP50-95 | 77.36% |

*These metrics are validation results, not independent test-set results.*

## Training Results

### Training Metrics
![Training Results](results/results.png)

### Confusion Matrix
![Confusion Matrix](results/confusion_matrix.png)

### Precision-Recall Curve
![PR Curve](results/PR_curve.png)

### F1 Curve
![F1 Curve](results/F1_curve.png)

## Project Structure

```text
Cat-Detection-YOLO/
├── train.py
├── prepare_dataset.py
├── check_labels.py
├── data.yaml
├── requirements.txt
├── README.md
└── results/
    ├── results.png
    ├── confusion_matrix.png
    ├── PR_curve.png
    └── F1_curve.png
```

## Technologies Used
- Python
- YOLOv8n
- Ultralytics
- PyTorch
- Computer Vision
- Object Detection

## Dataset
The dataset used for training is not included in this repository. Users must provide their own dataset and configure the paths in `data.yaml`.

## Installation

```bash
pip install -r requirements.txt
```

## Notes
- The trained model weights are not included in this repository.
- The dataset is not publicly provided here.
- The reported performance metrics are based on the validation split.

## Author
AI & Computer Vision Project
