
# 🎨 Virtual Painter – Hand Gesture Controlled Drawing Application

## 📌 Overview

Virtual Painter is a real-time, gesture-controlled drawing application that allows users to draw on a virtual canvas using their hands instead of a traditional mouse, keyboard, or touchscreen.

The application uses **Computer Vision and Hand Tracking** to detect hand movements through a webcam. By recognizing specific finger gestures, users can select different brush colors, draw on the screen, and erase their drawings without physically touching the computer.

## ✨ Features

- **Real-Time Hand Tracking:** Detects and tracks hand landmarks using MediaPipe.
- **Gesture-Based Drawing:** Uses finger movements to draw on a virtual canvas.
- **Color Selection:** Switch between different brush colors using hand gestures.
- **Eraser Functionality:** Erase drawings using a dedicated eraser option.
- **Selection Mode:** Select colors and tools by moving your index finger over the header menu.
- **Virtual Canvas:** Drawings are maintained on a separate canvas and combined with the webcam feed.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access, image processing and drawing |
| MediaPipe | Hand landmark detection and tracking |
| NumPy | Creating and manipulating the virtual canvas |

## ⚙️ How It Works

The application works through the following steps:

1. **Webcam Initialization:** OpenCV captures live video from the webcam.
2. **Hand Detection:** MediaPipe identifies the hand and detects 21 landmarks on it.
3. **Finger Recognition:** The application checks the positions of specific finger landmarks to identify which fingers are raised.
4. **Gesture Recognition:**
   - Index and middle fingers raised: Selection Mode.
   - Only index finger raised: Drawing Mode.
5. **Color Selection:** In Selection Mode, moving the index finger over the header menu selects the desired color or eraser.
6. **Drawing:** In Drawing Mode, the application tracks the index fingertip and draws continuous lines on the virtual canvas.
7. **Canvas Processing:** OpenCV combines the drawing canvas with the webcam image to display the final output.

## 📁 Project Structure

```text
Virtual-Painter/
│
├── Header/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   ├── 5.png
│   └── 6.png
│
├── Painter/
│   └── Virtual_painter.py
│
├── handtracking/
│   └── HandtrackModule.py
│
├── README.md
└── requirements.txt
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sanchida26-ux/Virtual-Painter.git
```

### 2. Navigate to the Project Directory

```bash
cd Virtual-Painter
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install opencv-python mediapipe numpy
```

### 6. Run the Application

From the project root directory:

```bash
python -m Painter.Virtual_painter
```

**Note:** Ensure that your webcam is connected and the Header folder contains all the required image files.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Real-time computer vision applications.
- Hand landmark detection using MediaPipe.
- Image processing and color space conversion using OpenCV.
- Gesture recognition through landmark coordinate comparisons.
- Creating and manipulating virtual drawing canvases using NumPy.
- Python modular programming and virtual environment management.

## 🔮 Future Improvements

- Add more brush styles and thickness options.
- Implement undo and redo functionality.
- Add an option to save drawings as image files.
- Support multiple hand gestures for additional controls.
- Improve gesture recognition and drawing accuracy.

## 👩‍💻 Author

**Sanchida M**

GitHub: [sanchida26-ux](https://github.com/sanchida26-ux)

---

*Virtual Painter demonstrates how computer vision can transform natural hand movements into an interactive digital drawing experience.*
