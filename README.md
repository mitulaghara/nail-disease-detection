# 🩺 NailVision AI — AI-Powered Preliminary Nail Health Screening

<div align="center">

[![Live Demo](https://img.shields.io/badge/Live%20Demo-nailvision--ai.onrender.com-00E5FF?style=for-the-badge&logo=render&logoColor=white)](https://nailvision-ai.onrender.com)
[![Python Version](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br />

**[🌐 Experience Live Demo](https://nailvision-ai.onrender.com)** • **[📖 API Documentation](#-api-reference)** • **[🚀 Quick Start](#-getting-started)**

</div>

---

## 📌 Overview

**NailVision AI** is an advanced medical computer vision and deep learning diagnostic web platform designed to analyze, classify, and triage nail pathologies and dermatological anomalies in real-time.

Built with **FastAPI**, **OpenCV**, and a responsive **Glassmorphism UI**, the system extracts anatomical, chromatic, and textural features from uploaded high-resolution photographs to deliver clinical-grade risk assessments — all without requiring any login or registration to get started.

---

## 🌟 Key Features

- 🔬 **Real Computer Vision Pipeline**:
  - **HSV Color Space Analysis**: Detects digital cyanosis (*Blue Finger*) and subungual hyperpigmentation.
  - **Sobel & Laplacian Texture Engine**: Quantifies surface pitting variance and hyperkeratotic roughness.
  - **Convexity & Geometric Curvature Analysis**: Computes bulbous digital clubbing deformation.
- 🛡️ **Anatomical Non-Nail Image Filtering**: Automatically validates skin tone ratio and structural texture before inference to reject non-body or irrelevant photos.
- ⚡ **Multi-Model Neural Architectures**: Supports configurable deep learning model profiles (MobileNetV3, EfficientNetB0, ResNet50).
- 📊 **Softmax Confidence Breakdown**: Provides full probability distribution across all 6 targeted clinical pathology categories.
- 🔐 **Guest-First Workflow**: Scan and view AI results without any login. Create an account to save & track scan history.
- 📱 **Multi-Page SPA**: Dedicated pages for Scan, Results, Diseases, History, Compare Progress, Login, Register, and Profile.
- 📜 **Scan History Logging**: Saves inference logs to an SQLite database for diagnostic auditing.

---

## 🩺 Supported Pathology Classes

| Pathology Name | Severity Level | Key Vision Biomarkers |
| :--- | :--- | :--- |
| **Healthy Nail** | `Normal` | Uniform pinkish hue, smooth surface texture, intact nail folds |
| **Blue Finger (Cyanosis)** | `Circulatory Review` | High blue HSV spectrum ratio indicating peripheral hypoxia |
| **Digital Clubbing** | `Medical Consultation` | Bulbous fingertip enlargement, reduced contour solidity (<180° Lovibond angle) |
| **Nail Pitting** | `Dermatological Review` | High localized Laplacian variance, punctate depressions (Psoriasis / Alopecia) |
| **Onychogryphosis** | `Specialist Attention` | Extreme Sobel edge magnitude, severe plate thickening & yellow-brown clawing |
| **Acral Lentiginous Melanoma** | `URGENT Evaluation` | Low brightness subungual longitudinal bands / melanonychia streaks |

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, Vanilla CSS3 (Custom Glassmorphism & Micro-animations), Modern ES6+ JavaScript (Hash-based SPA Router)
- **Backend API**: FastAPI, Uvicorn, Python 3.11
- **Computer Vision & Analysis**: OpenCV (`opencv-python-headless`), NumPy, Pillow
- **Database**: SQLite3 (Users, Scan History, Feedback)
- **Deployment**: Render Web Services

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+** installed on your system.

### 1. Clone Repository

```bash
git clone https://github.com/mitulaghara/nail-disease-detection.git
cd nail-disease-detection
```

### 2. Set Up Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Locally

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open your browser and navigate to: **`http://localhost:8000`**

---

## 📡 API Reference

### Health Check
```http
GET /api/health
```
**Response:**
```json
{
  "status": "online",
  "service": "NailVision AI Computer Vision & Deep Learning Backend",
  "num_classes": 6
}
```

### Run Image Inference
```http
POST /api/predict
```
**Form Data:**
- `file`: Image file (JPEG/PNG/WEBP)
- `model`: `mobilenetv3` | `efficientnetb0` | `resnet50`

### Authentication
```http
POST /api/auth/register    # Create account
POST /api/auth/login       # Login & get token
GET  /api/auth/me          # Get current user
```

### Scan History (Auth Required)
```http
GET  /api/scans/history    # Get user's saved scans
POST /api/scans/save       # Save a scan result
```

### Feedback
```http
POST /api/feedback         # Submit rating & comments
```

---

## ☁️ Deployment on Render

This project includes pre-configured deployment manifests:

- `render.yaml`: Automatically configures Render Web Service with Python 3.11 environment.
- `.python-version`: Locks runtime to Python 3.11.9.

**Live URL:** [https://nailvision-ai.onrender.com](https://nailvision-ai.onrender.com)

---

## ⚠️ Disclaimer

*NailVision AI is intended strictly for educational and preliminary screening research purposes. It is not a substitute for professional medical advice, diagnosis, or clinical consultation by a certified dermatologist.*

---

<div align="center">

Crafted with ❤️ by [Mitul Aghara](https://github.com/mitulaghara)

</div>
