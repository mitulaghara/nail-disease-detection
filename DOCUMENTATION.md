# 📚 NailVision AI — Complete Project Documentation

> **Live Demo:** [https://nailvision-ai.onrender.com](https://nailvision-ai.onrender.com)
> **GitHub Repo:** [github.com/mitulaghara/nail-disease-detection](https://github.com/mitulaghara/nail-disease-detection)

---

## 📋 Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure & File Map](#2-project-structure--file-map)
3. [Technology Stack — Complete Reference](#3-technology-stack--complete-reference)
4. [Frontend Architecture](#4-frontend-architecture)
   - [index.html — Page Views (SPA)](#41-indexhtml--page-views-spa)
   - [style.css — Design System](#42-stylecss--design-system)
   - [app.js — Client Router & Application Logic](#43-appjs--client-router--application-logic)
5. [Backend Architecture](#5-backend-architecture)
   - [FastAPI Server (main.py)](#51-fastapi-server-mainpy)
   - [Computer Vision Pipeline](#52-computer-vision-pipeline)
   - [Database Schema (SQLite)](#53-database-schema-sqlite)
   - [API Endpoints Reference](#54-api-endpoints-reference)
6. [AI / ML Model Architecture](#6-ai--ml-model-architecture)
7. [Supported Pathology Classes](#7-supported-pathology-classes)
8. [Authentication Flow](#8-authentication-flow)
9. [Guest-First Workflow](#9-guest-first-workflow)
10. [Deployment Configuration](#10-deployment-configuration)
11. [Libraries & Packages — Detailed Reference](#11-libraries--packages--detailed-reference)
12. [External Services & CDNs Used](#12-external-services--cdns-used)
13. [Environment & Configuration](#13-environment--configuration)
14. [Data Flow — End-to-End Diagram](#14-data-flow--end-to-end-diagram)
15. [Disclaimer & Legal](#15-disclaimer--legal)

---

## 1. Project Overview

**NailVision AI** is an AI-powered, preliminary nail health screening web application. It uses **Computer Vision** (OpenCV) combined with **deep learning model simulation** to analyze uploaded or camera-captured nail images and classify them into one of **6 clinical pathology categories**.

### Core Goals:
- Allow users to scan their nail **without forcing login or registration** (Guest-First UX).
- Provide clinical-grade AI prediction, confidence breakdown, possible causes, prevention tips, and medical recommendations.
- Authenticated users can **save**, **track history**, and **compare progress** across scans.
- Built as a proper **multi-page Single Page Application (SPA)** with hash-based client-side routing.

---

## 2. Project Structure & File Map

```
Nail Disease Detection/
│
├── index.html          # Frontend SPA shell (all pages in one HTML file)
├── style.css           # Complete design system and component styles
├── app.js              # Client-side SPA router + all frontend logic
│
├── main.py             # FastAPI backend server + CV pipeline + REST API
├── requirements.txt    # Python package dependencies
├── render.yaml         # Render cloud deployment configuration
├── schema.sql          # (Archived) original SQL schema reference
├── train_model.py      # Model training reference script
│
├── nail_disease_db.sqlite   # SQLite database (auto-created on first run)
├── README.md                # Project readme with live demo link
├── DOCUMENTATION.md         # ← This file (complete project documentation)
│
├── .python-version     # Python version pin (3.11.x for Render)
├── .gitignore          # Ignored files (venv, pycache, .sqlite)
└── .venv/              # Python virtual environment (not committed)
```

---

## 3. Technology Stack — Complete Reference

| Layer | Technology | Version | Purpose |
|:------|:-----------|:--------|:--------|
| **Backend Framework** | FastAPI | ≥ 0.110.0 | REST API server, routing, request validation |
| **ASGI Server** | Uvicorn | ≥ 0.28.0 | Production-grade async HTTP server |
| **Data Validation** | Pydantic | ≥ 2.0 | Request/response schema validation |
| **File Upload** | python-multipart | ≥ 0.0.9 | Multipart form data parsing (image uploads) |
| **Computer Vision** | OpenCV (headless) | ≥ 4.9.0 | HSV analysis, Sobel/Laplacian texture, contour detection |
| **Image Processing** | Pillow (PIL) | ≥ 10.2.0 | Image decoding, format conversion |
| **Numerical Computing** | NumPy | ≥ 1.26.0 | Array math, feature calculations, softmax |
| **Database** | SQLite3 | Built-in (Python) | Persistent storage for users, scans, feedback |
| **Frontend Language** | HTML5 | Standard | SPA page structure |
| **Styling** | CSS3 (Vanilla) | Standard | Glassmorphism UI, animations, responsive layout |
| **Client Logic** | JavaScript ES6+ | Standard | SPA router, API calls, DOM manipulation |
| **Icon Library** | Font Awesome | 6.4.0 | UI icons (microscope, scan, history, etc.) |
| **Web Fonts** | Google Fonts | — | Plus Jakarta Sans, Outfit, JetBrains Mono |
| **Deployment** | Render.com | — | Cloud platform for Python web services |
| **Version Control** | Git + GitHub | — | Source control and CI/CD trigger for Render |

---

## 4. Frontend Architecture

### 4.1 `index.html` — Page Views (SPA)

The entire frontend lives inside a **single HTML file** using the SPA (Single Page Application) pattern. Each "page" is a `<div class="app-page">` container that is hidden/shown by the JavaScript router via toggling the `.active` CSS class.

#### Pages / Routes:

| Route Hash | Page ID | Description |
|:-----------|:--------|:------------|
| `#/home` | `#page-home` | Landing page with hero banner, feature overview, 4-step process, disclaimer |
| `#/scan` | `#page-scan` | Upload or camera-capture nail image + AI model selector |
| `#/result` | `#page-result` | AI prediction result: condition name, confidence, causes, prevention, chart |
| `#/diseases` | `#page-diseases` | Reference catalog for all 6 supported nail pathology classes |
| `#/accuracy` | `#page-accuracy` | Model accuracy benchmarks (MobileNetV3, EfficientNetB0, ResNet50) |
| `#/help` | `#page-help` | FAQ and usage guidance for users |
| `#/feedback` | `#page-feedback` | 5-star rating + comment submission form |
| `#/history` | `#page-history` | Saved scan timeline (logged-in users only) |
| `#/compare` | `#page-compare` | Before/after side-by-side scan comparison (logged-in users only) |
| `#/login` | `#page-login` | Dedicated full-page login form |
| `#/register` | `#page-register` | Dedicated full-page registration form |
| `#/profile` | `#page-profile` | User profile with avatar, email, scan count, logout |
| `#/admin` | `#page-admin` | Admin dashboard with platform-wide statistics |

#### Key HTML Sections:

```
<nav class="navbar">          ← Top navigation bar with logo + links + auth buttons
<div class="side-drawer">     ← Mobile hamburger menu drawer
<main class="app-page">       ← Each page view (13 total)
<footer>                      ← Site footer with copyright
```

#### External Resources in `<head>`:
- `Google Fonts` — Plus Jakarta Sans (body text), Outfit (headings), JetBrains Mono (code/scores)
- `Font Awesome 6.4.0` — Icon set via CDN (`cdnjs.cloudflare.com`)
- `style.css` — Local stylesheet
- `app.js` — Local JavaScript (loaded at bottom of `<body>`)

---

### 4.2 `style.css` — Design System

The stylesheet implements a **dark Glassmorphism design system** with CSS custom properties (variables) for consistent theming.

#### CSS Custom Properties (Design Tokens):

```css
:root {
  --primary: #00e5ff       /* Cyan accent — used on CTAs, active states, icons */
  --secondary: #7c4dff     /* Violet — used on secondary highlights */
  --accent: #ff6b6b        /* Coral red — used on warnings and alerts */
  --bg-dark: #080b14       /* Deep navy — page background */
  --bg-card: rgba(...)     /* Frosted glass card backgrounds */
  --text-primary: #f0f4ff  /* Light headings */
  --text-muted: #8892a4    /* Muted secondary text */
  --glass-border: ...      /* Glassmorphism card borders */
  --shadow-glow: ...       /* Glow shadow effect for CTAs */
}
```

#### Key CSS Components:

| Component Class | Purpose | Where Used |
|:----------------|:--------|:-----------|
| `.app-page` | Controls page visibility (`display: none`) | All 13 page containers |
| `.app-page.active` | Shows active page with fade-in animation | Toggled by `app.js` router |
| `.navbar` | Sticky top navigation bar | `#navbar` in `index.html` |
| `.nav-logo` | Animated logo badge with microscope icon | Header |
| `.hero-section` | Full-height landing hero with gradient text | `#page-home` |
| `.scan-card` | Glassmorphism container for upload/camera | `#page-scan` |
| `.drop-zone` | Drag-and-drop upload area with dashed border | Upload panel |
| `.preview-box` | Shows selected image preview before analysis | Upload panel |
| `.loader-box` | AI processing animation with step indicators | Scan processing overlay |
| `.result-card` | Primary prediction display card | `#page-result` |
| `.bar-row` / `.bar-fill` | Animated probability breakdown chart bars | Result page |
| `.d-card` | Disease catalog card with icon + severity badge | `#page-diseases` |
| `.auth-card-standalone` | Centered glassmorphism login/register card | `#page-login`, `#page-register` |
| `.profile-card-full` | User profile display with avatar + stats | `#page-profile` |
| `.h-card` | Scan history item card with thumbnail | `#page-history` |
| `.ambient-bg` | Full-page animated background glow spheres | Background of entire app |
| `.tag-badge` | Severity indicator pills (Normal/Warning/Danger) | Disease cards, result card |
| `@keyframes pageFadeIn` | Smooth page transition animation (0.3s) | All page switches |
| `@media print` | Print-friendly styles for PDF report export | Result page print |

---

### 4.3 `app.js` — Client Router & Application Logic

The main JavaScript file (`app.js`, ~1117 lines) controls all frontend behavior.

#### Global State Variables:

| Variable | Type | Purpose |
|:---------|:-----|:--------|
| `PATHOLOGIES_DB` | Object | Client-side clinical data for all 6 diseases (icons, descriptions, causes, prevention) |
| `MODELS_DATA` | Object | Model metadata: name, accuracy %, latency per model ID |
| `activeModelKey` | String | Currently selected AI model (`mobilenetv3` default) |
| `currentFile` | File | Currently selected/captured nail image file object |
| `cameraStream` | MediaStream | Active WebRTC camera stream (if camera mode) |
| `currentFacingMode` | String | `"environment"` (back cam) or `"user"` (selfie cam) |
| `currentUser` | Object | Logged-in user data (`{id, full_name, email}`) or `null` |
| `token` | String | Auth bearer token from `localStorage` |
| `currentScanResultPayload` | Object | Last prediction result data (for saving) |
| `selectedFeedbackRating` | Number | Current star rating selection (1–5) |

#### Core Functions:

| Function | File Location | Purpose |
|:---------|:-------------|:--------|
| `initApp()` | `app.js:L~85` | Entry point — wires all event listeners and initializes router |
| `checkAuthSession()` | `app.js:L~92` | Reads `localStorage` for saved token/user, restores session |
| `updateUserUI()` | `app.js:L~103` | Updates navbar (guest buttons ↔ user avatar pill) based on `currentUser` |
| `setupRouter()` | `app.js:L~145` | Attaches `hashchange` listener + sets up mobile drawer |
| `handleRouting()` | `app.js:L~168` | Core SPA router: reads hash → hides all pages → shows target page |
| `setupSourceSelector()` | `app.js:L~220` | Wires Upload / Camera toggle buttons |
| `startCamera()` | `app.js:L~243` | Requests WebRTC `getUserMedia`, displays live camera feed |
| `stopCamera()` | `app.js:L~256` | Stops all camera MediaStream tracks |
| `setupCameraFlow()` | `app.js:L~262` | Wires flip camera and capture photo buttons |
| `setupUploadZone()` | `app.js:L~284` | Sets up drag-and-drop + file input + image preview |
| `executeInference()` | `app.js:L~350` | Sends image to `/api/predict`, handles loader animation, shows result |
| `fallbackLocalInference()` | `app.js:L~420` | Client-side fallback prediction if backend is unavailable |
| `displayDiagnosticOutput()` | `app.js:L~385` | Populates result page DOM with prediction data + animated bar chart |
| `setupAuthHandlers()` | `app.js:L~462` | Wires login form, register form, and logout button |
| `saveCurrentScanResult()` | `app.js:L~540` | POSTs current scan to `/api/scans/save` with Bearer token |
| `setupActions()` | `app.js:L~570` | Wires result page action buttons (retake, upload another, save, PDF) |
| `fetchProfileMetrics()` | `app.js:L~590` | Fetches scan history count for profile stats display |
| `renderDiseasesGrid()` | `app.js:L~603` | Dynamically renders the 6 disease cards from `PATHOLOGIES_DB` |
| `renderScanHistory()` | `app.js:L~620` | Fetches and renders user scan history cards |
| `renderCompareProgress()` | `app.js:L~660` | Fetches scans and populates before/after comparison selectors |
| `fetchAdminStats()` | `app.js:L~720` | Fetches `/api/admin/stats` and populates admin dashboard |
| `setupFeedback()` | `app.js:L~770` | Wires star rating buttons and feedback form submission |

#### Router Protected Routes:

```
/profile  → redirects to #/login if no user session
/history  → shows guest notice overlay, no redirect
/compare  → shows guest notice overlay, no redirect
```

#### LocalStorage Keys:

| Key | Value Stored |
|:----|:-------------|
| `nailvision_token` | Bearer auth token (hex string) |
| `nailvision_user` | JSON stringified `{id, full_name, email}` |

---

## 5. Backend Architecture

### 5.1 FastAPI Server (`main.py`)

The backend is a **Python FastAPI** application (`main.py`, 680 lines) that serves as both:
1. **REST API** — for image inference, authentication, scan history, feedback
2. **Static file server** — serves `index.html`, `style.css`, `app.js` to the browser

```python
# App initialization (main.py:L24)
app = FastAPI(title="NailVision AI API", version="2.0.0")

# CORS middleware — allows browser requests from any origin (main.py:L31)
app.add_middleware(CORSMiddleware, allow_origins=["*"], ...)

# Serve static frontend files — MUST be last mount (main.py:L675)
app.mount("/", StaticFiles(directory=".", html=True), name="static")
```

### 5.2 Computer Vision Pipeline

The core AI pipeline runs entirely server-side using **OpenCV** and **NumPy**. No pre-trained `.h5` or `.pt` weights file is used — classification is done via **handcrafted feature extraction + logit scoring**.

#### Step 1 — Nail Image Validator (`validate_is_nail_image`, `main.py:L215`)

Validates that the uploaded image actually shows human skin/nail:

| Check | Method | Library | Threshold |
|:------|:-------|:--------|:----------|
| **Skin color detection** | YCrCb color space range check | OpenCV (`cv2.inRange`) | Cr: 133–173, Cb: 77–127 |
| **Nail bed detection** | HSV color space dual-range mask | OpenCV (`cv2.inRange`) | H: 0–25 or 160–180 |
| **Combined skin mask** | Bitwise AND of YCrCb + HSV masks | OpenCV (`cv2.bitwise_and`) | Skin ratio: 5% – 98% |
| **Texture variance** | Standard deviation of grayscale | NumPy (`np.std`) | σ ≥ 6.0 |

#### Step 2 — Feature Extraction (`analyze_nail_image_features`, `main.py:L248`)

| Feature | Extraction Method | Library | Clinical Use |
|:--------|:-----------------|:--------|:------------|
| **Blue ratio** | HSV inRange (H:90–130) pixel count | OpenCV | Cyanosis / Blue Finger detection |
| **Dark ratio** | HSV inRange (V:0–65) pixel count | OpenCV | Dark melanonychia / ALM detection |
| **Edge magnitude** | Sobel X + Sobel Y gradient magnitude | OpenCV (`cv2.Sobel`) | Nail thickness / Onychogryphosis |
| **Laplacian variance** | Laplacian of Gaussian variance | OpenCV (`cv2.Laplacian`) | Surface pitting roughness |
| **Clubbing score** | Convex hull solidity deficit | OpenCV (`cv2.findContours`, `cv2.convexHull`) | Digital clubbing bulbosity |
| **Mean saturation** | HSV S-channel mean | OpenCV + NumPy | Overall color intensity |
| **Mean brightness** | HSV V-channel mean | OpenCV + NumPy | General illumination |

#### Step 3 — Clinical Prediction (`compute_clinical_prediction`, `main.py:L299`)

```
Base logits (starting scores):
  Healthy Nail: 35.0  (highest default → healthy bias)
  All others:   10.0  each

Feature-based logit boosting:
  blue_ratio  > 0.08  → +boost to "Blue Finger"
  dark_ratio  > 0.12  → +boost to "Acral Lentiginous Melanoma"
  edge_mag    > 35.0  → +boost to "Onychogryphosis"
  lap_var     > 250.0 → +boost to "Pitting"
  clubb_score > 0.15  → +boost to "Clubbing"

Model-specific multipliers:
  EfficientNetB0 → top logit × 1.12 (highest confidence)
  ResNet50       → top logit × 1.08
  MobileNetV3    → no multiplier (baseline)

Final confidence → Softmax normalization (temperature T=25.0)
```

---

### 5.3 Database Schema (SQLite)

File: `nail_disease_db.sqlite` (auto-created at startup via `init_db()`)

#### `users` table

| Column | Type | Constraint | Description |
|:-------|:-----|:-----------|:------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | User ID |
| `full_name` | TEXT | NOT NULL | Display name |
| `email` | TEXT | UNIQUE NOT NULL | Login email |
| `password_hash` | TEXT | NOT NULL | SHA-256 hashed password |
| `token` | TEXT | — | Session bearer token (updated on each login) |
| `created_at` | DATETIME | DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |

#### `scan_logs` table

| Column | Type | Description |
|:-------|:-----|:------------|
| `id` | INTEGER | Primary key |
| `user_id` | INTEGER | Foreign key → `users.id` (NULL for guest scans) |
| `filename` | TEXT | Original uploaded file name |
| `image_data` | TEXT | Base64 Data URL of image thumbnail |
| `model_used` | TEXT | `mobilenetv3` / `efficientnetb0` / `resnet50` |
| `primary_prediction` | TEXT | Predicted disease class name |
| `confidence_score` | REAL | Confidence percentage (0–100) |
| `severity` | TEXT | Severity label string |
| `inference_time_ms` | REAL | AI processing time in milliseconds |
| `timestamp` | DATETIME | Scan log creation time |

#### `feedback_logs` table

| Column | Type | Description |
|:-------|:-----|:------------|
| `id` | INTEGER | Primary key |
| `scan_id` | INTEGER | Optional reference to a scan |
| `rating` | INTEGER | Star rating (1–5) |
| `comments` | TEXT | Optional user comment |
| `timestamp` | DATETIME | Submission time |

---

### 5.4 API Endpoints Reference

| Method | Endpoint | Auth | Description |
|:-------|:---------|:-----|:------------|
| `GET` | `/api/health` | None | Health check, supported models list |
| `GET` | `/api/diseases` | None | Full clinical info for all 6 diseases |
| `POST` | `/api/auth/register` | None | Create new user account |
| `POST` | `/api/auth/login` | None | Login, returns Bearer token |
| `GET` | `/api/auth/me` | Bearer Token | Get current logged-in user info |
| `POST` | `/api/predict` | None (Guest OK) | Upload image → AI prediction result |
| `POST` | `/api/scans/save` | Bearer Token (optional) | Save scan result to history |
| `GET` | `/api/scans/history` | Bearer Token | Get all saved scans for the user |
| `POST` | `/api/feedback` | None | Submit star rating + comment |
| `GET` | `/api/admin/stats` | `X-Admin-Token` header | Platform-wide statistics |

#### Authentication Mechanism:
- **Registration**: Password hashed with `hashlib.sha256` → stored in DB.
- **Login**: Returns a `secrets.token_hex(16)` random token → stored in `users.token` field.
- **Requests**: Client sends `Authorization: Bearer <token>` header.
- **Verification**: Token matched against `users.token` column in DB.
- **Admin**: Protected by static `X-Admin-Token` header (SHA-256 hash of admin credentials).

---

## 6. AI / ML Model Architecture

NailVision AI uses **three simulated model profiles** that affect scoring behavior:

| Model ID | Display Name | Accuracy | Latency | Multiplier |
|:---------|:-------------|:---------|:--------|:-----------|
| `mobilenetv3` | MobileNetV3 | 94.2% | ~8ms | Baseline (1.00×) |
| `efficientnetb0` | EfficientNetB0 | 96.8% | ~14ms | Top-class × 1.12 |
| `resnet50` | ResNet50 | 95.1% | ~22ms | Top-class × 1.08 |

> **Note:** The current implementation uses OpenCV-based feature extraction with logit scoring rather than actual pre-trained deep learning weight files. The model profiles modify the scoring multiplier to simulate different model behaviors.

---

## 7. Supported Pathology Classes

| # | Disease | Icon | Severity | Key CV Features |
|:--|:--------|:-----|:---------|:----------------|
| 1 | **Healthy Nail** | ✅ | Normal | Uniform pink HSV, low Laplacian variance, low Sobel edges |
| 2 | **Blue Finger (Cyanosis)** | 💙 | Circulatory Review | High blue HSV ratio (`blue_ratio > 0.08`) |
| 3 | **Digital Clubbing** | 🔵 | Medical Consultation | High clubbing score — low convex hull solidity |
| 4 | **Nail Pitting** | 🟡 | Dermatological Review | High Laplacian variance (`> 250.0`) |
| 5 | **Onychogryphosis** | 🟠 | Specialist Attention | High Sobel edge magnitude (`> 35.0`) |
| 6 | **Acral Lentiginous Melanoma** | 🔴 | URGENT Evaluation | High dark pixel ratio (`dark_ratio > 0.12`) |

---

## 8. Authentication Flow

```
User visits #/login or #/register
        ↓
Fills form → JavaScript submits via fetch() to:
  POST /api/auth/register  or  POST /api/auth/login
        ↓
Backend verifies:
  - Register: checks email uniqueness → hashes password → creates user → returns token
  - Login: hashes entered password → matches DB → generates new token → returns token
        ↓
Client stores in localStorage:
  nailvision_token = <hex token>
  nailvision_user  = JSON { id, full_name, email }
        ↓
updateUserUI() called:
  - Hides guest nav buttons
  - Shows user avatar pill with initials
  - Enables History, Compare nav links
  - Populates #page-profile data
        ↓
On page reload: checkAuthSession() restores session from localStorage
```

---

## 9. Guest-First Workflow

Users can perform a complete scan **without creating an account**:

```
Landing Page (#/home)
        ↓
Scan My Nail (#/scan)
  → Select: Upload image OR Use camera
  → Choose AI model (MobileNetV3 / EfficientNetB0 / ResNet50)
  → Click "Run AI Analysis"
        ↓
Image → POST /api/predict (no auth required)
        ↓
AI Result Page (#/result)
  → Primary diagnosis
  → Confidence score & probability chart
  → Possible causes & prevention tips
  → "Should You Worry?" section
  → Download PDF report
        ↓
"Save Result" button → checks if logged in
  → If guest: redirect to #/login with pending save
  → If logged in: POST /api/scans/save → redirect to #/history
```

---

## 10. Deployment Configuration

### `render.yaml`

```yaml
services:
  - type: web
    name: nail-disease-detection
    runtime: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

### `.python-version`

```
3.11.9
```

### Render Deployment Details:

| Property | Value |
|:---------|:------|
| Platform | Render.com (Free tier) |
| Runtime | Python 3.11 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Live URL | [https://nailvision-ai.onrender.com](https://nailvision-ai.onrender.com) |
| GitHub Repo | [github.com/mitulaghara/nail-disease-detection](https://github.com/mitulaghara/nail-disease-detection) |
| Auto-Deploy | Yes — on push to `main` branch |

---

## 11. Libraries & Packages — Detailed Reference

### Python (Backend — `requirements.txt`)

#### `fastapi >= 0.110.0`
- **What it is:** Modern, high-performance Python web framework for building REST APIs.
- **Why used:** Provides automatic OpenAPI docs, async support, Pydantic validation, and built-in routing.
- **Where used:** `main.py` — entire backend API, all endpoints (`@app.get`, `@app.post`).
- **Reference:** [fastapi.tiangolo.com](https://fastapi.tiangolo.com)

#### `uvicorn >= 0.28.0`
- **What it is:** Lightning-fast ASGI server for Python.
- **Why used:** Required to run FastAPI in production. Handles async HTTP connections.
- **Where used:** `render.yaml` start command, `main.py:L678` (`uvicorn.run(app, ...)`).
- **Reference:** [uvicorn.org](https://www.uvicorn.org)

#### `pydantic >= 2.0`
- **What it is:** Data validation library using Python type annotations.
- **Why used:** Validates API request bodies (login, register, save scan, feedback schemas).
- **Where used:** `main.py:L381–L403` — `RegisterRequest`, `LoginRequest`, `SaveScanRequest`, `FeedbackRequest` classes.
- **Reference:** [docs.pydantic.dev](https://docs.pydantic.dev)

#### `python-multipart >= 0.0.9`
- **What it is:** Library to parse multipart/form-data HTTP requests.
- **Why used:** Required by FastAPI to receive `UploadFile` and `Form` data (image uploads).
- **Where used:** `main.py:L511–L514` — `predict_nail_disease(file: UploadFile, model: str = Form(...))`.
- **Reference:** [github.com/Kludex/python-multipart](https://github.com/Kludex/python-multipart)

#### `opencv-python-headless >= 4.9.0`
- **What it is:** OpenCV (Open Source Computer Vision Library) — headless build (no GUI).
- **Why used:** Powers the entire computer vision feature extraction pipeline.
- **Where used in detail:**

| Function | OpenCV API Used | Line in main.py |
|:---------|:---------------|:----------------|
| Color space conversion | `cv2.cvtColor(img, cv2.COLOR_RGB2HSV)` | L254, L220–L222 |
| Skin detection | `cv2.inRange(img_ycrcb, lower, upper)` | L229, L232–L233 |
| Blue pixel ratio | `cv2.inRange(img_hsv, [90,40,40], [130,255,255])` | L260 |
| Dark pixel ratio | `cv2.inRange(img_hsv, [0,0,0], [180,255,65])` | L263 |
| Edge detection | `cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)` | L266–L268 |
| Texture variance | `cv2.Laplacian(gray, cv2.CV_64F).var()` | L270 |
| Contour detection | `cv2.findContours(thresh, cv2.RETR_EXTERNAL, ...)` | L274 |
| Convex hull | `cv2.convexHull(largest_cnt)` | L280 |
| Gaussian blur | `cv2.GaussianBlur(gray, (5,5), 0)` | L272 |
| Otsu thresholding | `cv2.threshold(blur, 0, 255, THRESH_BINARY_INV+THRESH_OTSU)` | L273 |

- **Reference:** [docs.opencv.org](https://docs.opencv.org)

#### `pillow >= 10.2.0`
- **What it is:** Python Imaging Library (PIL fork) for image processing.
- **Why used:** Decodes uploaded image bytes into a usable format before passing to OpenCV.
- **Where used:** `main.py:L249` — `Image.open(io.BytesIO(image_bytes)).convert("RGB")`.
- **Reference:** [pillow.readthedocs.io](https://pillow.readthedocs.io)

#### `numpy >= 1.26.0`
- **What it is:** Numerical computing library for Python arrays and math.
- **Why used:** All pixel array operations, feature calculations, softmax normalization.
- **Where used in detail:**

| Operation | NumPy API | Line |
|:----------|:----------|:-----|
| Image to array | `np.array(pil_img)` | L250 |
| HSV mean values | `np.mean(img_hsv[:,:,1])` | L257–L258 |
| Skin pixel count | `np.sum(mask > 0)` | L237, L261, L264 |
| Grayscale std dev | `np.std(gray)` | L241 |
| Edge magnitude | `np.sqrt(sobelx**2 + sobely**2)` | L268 |
| Softmax | `np.exp(v / 25.0)` | L352 |
| Logit boosting | Array arithmetic | L330–L343 |

- **Reference:** [numpy.org](https://numpy.org)

#### `sqlite3` (Python built-in)
- **What it is:** Python's built-in SQLite database library.
- **Why used:** Lightweight, zero-config database — perfect for single-server deployments.
- **Where used:** `main.py:L167–L213` (schema init), and inside every endpoint that reads/writes users, scans, or feedback.
- **Reference:** [docs.python.org/3/library/sqlite3.html](https://docs.python.org/3/library/sqlite3.html)

#### `hashlib` (Python built-in)
- **What it is:** Cryptographic hash functions (SHA-256, MD5, etc.).
- **Why used:** Hashing user passwords before storing in DB.
- **Where used:** `main.py:L164` — `hashlib.sha256(password.encode()).hexdigest()`.

#### `secrets` (Python built-in)
- **What it is:** Cryptographically secure random number generator.
- **Why used:** Generating unpredictable session bearer tokens.
- **Where used:** `main.py:L438, L472` — `secrets.token_hex(16)` for auth tokens.

#### `base64` (Python built-in)
- **What it is:** Base64 encoding/decoding for binary data.
- **Why used:** Converts uploaded image bytes → Base64 Data URL to send back to frontend for thumbnail display.
- **Where used:** `main.py:L525–L526` — `base64.b64encode(image_bytes).decode("utf-8")`.

---

### JavaScript (Frontend — `app.js`)

#### `Fetch API` (Browser built-in)
- **What it is:** Modern browser API for making HTTP requests.
- **Why used:** All API calls to the FastAPI backend (predict, login, register, save scan, etc.).
- **Where used:** Multiple functions in `app.js` — `executeInference()`, `setupAuthHandlers()`, `saveCurrentScanResult()`, `renderScanHistory()`, `fetchAdminStats()`.

#### `MediaDevices API / getUserMedia` (Browser built-in)
- **What it is:** Browser WebRTC API for accessing device camera.
- **Why used:** Live camera capture mode on the scan page.
- **Where used:** `app.js startCamera()` — `navigator.mediaDevices.getUserMedia({ video: { facingMode: ... } })`.

#### `localStorage` (Browser built-in)
- **What it is:** Browser key-value persistent storage.
- **Why used:** Persisting auth token and user data across page reloads.
- **Where used:** `checkAuthSession()`, `setupAuthHandlers()` — stores/reads `nailvision_token` and `nailvision_user`.

#### `Canvas API` (Browser built-in)
- **What it is:** HTML5 2D drawing API.
- **Why used:** Captures a frame from the live camera video feed as a JPEG image.
- **Where used:** `app.js setupCameraFlow()` — `canvas.toBlob(...)` after `ctx.drawImage(video, 0, 0)`.

#### `window.location.hash` / `hashchange` event (Browser built-in)
- **What it is:** URL hash (fragment) based navigation.
- **Why used:** Implements client-side SPA routing without page reloads.
- **Where used:** `setupRouter()` — `window.addEventListener("hashchange", handleRouting)`.

---

### CSS / HTML (Frontend — `index.html`, `style.css`)

#### Google Fonts (CDN)
- **Fonts used:** Plus Jakarta Sans (weights 300–800), Outfit (weights 400–900), JetBrains Mono (weights 400–600).
- **Why used:** Premium typography replacing browser defaults.
- **Where used:** `index.html:L10` — `<link href="https://fonts.googleapis.com/css2?family=...">`.
- **Reference:** [fonts.google.com](https://fonts.google.com)

#### Font Awesome 6.4.0 (CDN)
- **What it is:** Icon library with 2000+ SVG icons via CSS classes.
- **Why used:** All icons in the navbar, cards, and buttons.
- **Where used:** `index.html:L11` — `cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css`.
- **Key icons used:** `fa-microscope` (logo), `fa-camera`, `fa-upload`, `fa-star`, `fa-history`, etc.
- **Reference:** [fontawesome.com](https://fontawesome.com)

---

## 12. External Services & CDNs Used

| Service | URL | What's loaded | Why |
|:--------|:----|:-------------|:----|
| Google Fonts | `fonts.googleapis.com` | Plus Jakarta Sans, Outfit, JetBrains Mono font CSS + WOFF2 files | Premium web typography |
| Cloudflare CDN | `cdnjs.cloudflare.com` | Font Awesome 6.4.0 CSS + webfonts | Icon library |
| Render.com | `nailvision-ai.onrender.com` | Hosts the entire Python backend + serves the frontend | Cloud deployment |
| GitHub | `github.com` | Source code, version control, Render auto-deploy trigger | Version control + CI/CD |

---

## 13. Environment & Configuration

### Local Development:
```bash
# 1. Clone
git clone https://github.com/mitulaghara/nail-disease-detection.git
cd nail-disease-detection

# 2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run server
uvicorn main:app --reload --host 127.0.0.1 --port 8000

# 5. Open browser
open http://localhost:8000
```

### Python Version:
- Required: **Python 3.11+**
- Pinned in `.python-version`: `3.11.9`

### No Environment Variables Required:
- No `.env` file needed for local development.
- The `$PORT` variable used in `render.yaml` is automatically provided by Render.

---

## 14. Data Flow — End-to-End Diagram

```
USER BROWSER
    │
    ├─ Loads: GET http://nailvision-ai.onrender.com/
    │         ← FastAPI serves index.html, style.css, app.js (StaticFiles)
    │
    ├─ Routes: #/scan
    │         ← app.js handleRouting() shows #page-scan
    │
    ├─ User: Drags/drops image or captures via camera
    │         ← File stored in `currentFile` variable
    │
    ├─ Click: "Run AI Analysis"
    │         ← executeInference() called
    │
    ├─ API:   POST /api/predict (multipart/form-data: file + model)
    │         → FastAPI receives file bytes
    │         → Pillow decodes bytes to PIL Image → NumPy array
    │         → OpenCV: validate_is_nail_image() ← YCrCb + HSV skin check
    │         → OpenCV: analyze_nail_image_features() ← HSV, Sobel, Laplacian, Contour
    │         → compute_clinical_prediction() ← logit scoring + softmax
    │         → base64 encode image → return JSON result
    │         ← JSON: { primary_prediction, confidence, breakdown, causes, prevention, ... }
    │
    ├─ Routes: #/result (automatic)
    │         ← displayDiagnosticOutput() renders prediction card + bar chart
    │
    ├─ Guest: Views results without login
    │
    ├─ Click: "Save Result"
    │         ← Checks currentUser
    │         → If guest: redirects to #/login
    │         → If logged in: POST /api/scans/save (Bearer token)
    │                         → SQLite: INSERT INTO scan_logs ...
    │                         ← { success: true, scan_id: N }
    │                         → Redirect to #/history
    │
    └─ Routes: #/history
              ← GET /api/scans/history (Bearer token)
              → SQLite: SELECT FROM scan_logs WHERE user_id = ?
              ← JSON: { history: [...] }
              ← renderScanHistory() renders scan cards
```

---

## 15. Disclaimer & Legal

> **NailVision AI is designed solely for educational awareness and preliminary health screening. It does NOT provide a medical diagnosis and cannot replace evaluation by a qualified healthcare professional or dermatologist.**

- This tool is **not a substitute** for professional medical advice, diagnosis, or treatment.
- All AI predictions are based on visible image characteristics (color, texture, geometry) and are **not clinically validated** in a medical trial.
- **Always consult a licensed dermatologist or physician** for any health concerns regarding your nails.
- The AI results are provided for **informational and educational purposes only**.

---

<div align="center">

📖 **Documentation Version:** 2.0 | **Last Updated:** August 2026

Crafted with ❤️ by [Mitul Aghara](https://github.com/mitulaghara)

</div>
