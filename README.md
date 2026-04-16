# 🕶️ Smart Glass Visual Assistance System

An AI-powered **Smart Glass System** designed to assist visually impaired individuals by providing **real-time object detection, face recognition, and audio feedback**.

---

## 🚀 Features

* 🎯 **Object Detection** using YOLO (v8 / v11)
* 👤 **Face Recognition** using LBPH algorithm
* 📏 **Distance Estimation**
* 🔊 **Text-to-Speech Output**
* 📷 **Real-time Camera Processing**
* 🧭 **Navigation Assistance (basic)**

---

## 🛠️ Tech Stack

* **Python**
* **OpenCV**
* **YOLO (Ultralytics)**
* **LBPH Face Recognizer**
* **NumPy**
* **pyttsx3 / TTS**

---

## 📂 Project Structure

```
smart_glass/
│
├── src/
│   ├── camera.py
│   ├── detector.py
│   ├── distance.py
│   ├── navigator.py
│   ├── speaker.py
│   └── depth.py
│
├── model/
│   ├── lbph_face_model.yml
│   └── labels.txt
│
├── dataset/                # (ignored in repo)
├── main.py
├── train_lbph.py
├── test_dataset_faces.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```
git clone https://github.com/ArchitDwivedi/SmartGlassVisual.git
cd SmartGlassVisual
```

### 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```
python main.py
```

---

## 🧠 Model Details

* **YOLOv8 / YOLOv11** → Object detection
* **LBPH** → Face recognition
* **Haarcascade** → Face detection

---

## 📊 Dataset

Dataset is not included in the repository due to size limitations.

👉 Download from: *(Add your Google Drive link here)*

---

## 🎥 Demo

*(Add demo video or GIF here — highly recommended)*

---

## ⚠️ Limitations

* Requires good lighting for face recognition
* Distance estimation is approximate
* Performance depends on hardware (CPU/GPU)

---

## 🔮 Future Improvements

* GPS-based navigation
* Mobile app integration
* Edge device deployment (Raspberry Pi)
* Better depth estimation using stereo vision

---

## 👨‍💻 Author

**Archit Dwivedi**

* GitHub: https://github.com/ArchitDwivedi

---

## ⭐ Contribute

Feel free to fork this repo and contribute!

---

## 📜 License

This project is open-source and available under the MIT License.
