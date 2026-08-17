# Emotion-Adaptive Maze Game 🎮🧠

An AI-powered maze game that uses **real-time facial emotion detection** to dynamically determine the difficulty of the maze.

The project combines **Computer Vision, Deep Learning, and Game Development** using Python. The player's facial expression is detected through a webcam, and the detected emotion is mapped to an appropriate maze difficulty.

## 🚀 Features

* Real-time facial emotion detection using webcam
* AI-based emotion recognition using DeepFace
* Automatic maze difficulty selection based on emotion
* Five levels of maze difficulty
* Interactive maze gameplay using keyboard controls
* Random maze generation
* Visual game interface using Pygame
* Emotion smoothing to reduce sudden changes in detected emotions

## 🧠 How It Works

The system follows this workflow:

```text
Webcam
   ↓
Capture Player's Face
   ↓
OpenCV
   ↓
DeepFace Emotion Detection
   ↓
Detected Emotion
   ↓
Emotion → Difficulty Mapping
   ↓
Maze Generation
   ↓
Player Solves Maze
```

## 🎭 Emotion-Based Difficulty

The detected emotion is mapped to maze difficulty as follows:

| Emotion  | Difficulty  |
| -------- | ----------- |
| Sad      | Easy        |
| Fear     | Easy        |
| Disgust  | Medium-Easy |
| Angry    | Medium-Easy |
| Neutral  | Medium      |
| Happy    | Hard        |
| Surprise | Very Hard   |

The difficulty controls the maze size:

| Difficulty | Maze Size |
| ---------- | --------- |
| 1          | 15 × 15   |
| 2          | 19 × 19   |
| 3          | 23 × 23   |
| 4          | 27 × 27   |
| 5          | 31 × 31   |

## 🛠️ Technologies Used

* **Python**
* **OpenCV** – Webcam and computer vision
* **DeepFace** – Facial emotion recognition
* **TensorFlow** – Deep learning backend
* **NumPy** – Numerical operations
* **Pygame** – Game development and graphics
* **Collections** – Emotion history and smoothing

## 📁 Project Structure

```text
Emotion-Adaptive-Maze/
│
├── main.py
├── emotion_detector.py
├── game.py
├── maze_generator.py
├── requirements.txt
├── README.md
│
└── venv/
    └── ...
```

> The `venv` folder should not be uploaded to GitHub. Add it to `.gitignore`.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/emotion-adaptive-maze.git
cd emotion-adaptive-maze
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell execution policy prevents activation, you can directly use:

```powershell
.\venv\Scripts\python.exe
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Project

Run the main program:

```bash
python main.py
```

If you are using the virtual environment without activating it:

```powershell
.\venv\Scripts\python.exe main.py
```

Make sure your computer has a working webcam.

## 🎮 Controls

| Key | Action     |
| --- | ---------- |
| ↑   | Move Up    |
| ↓   | Move Down  |
| ←   | Move Left  |
| →   | Move Right |
| ESC | Exit Game  |

## 🔍 Emotion Detection

The project uses **DeepFace** to analyze the player's facial expression through the webcam.

The system can detect emotions such as:

* Angry
* Disgust
* Fear
* Happy
* Sad
* Surprise
* Neutral

A short history of detected emotions is maintained to reduce unstable frame-to-frame changes.

## 🧩 Maze Generation

The maze is generated programmatically using a maze-generation algorithm.

Each difficulty level increases the maze dimensions, resulting in a more challenging path for the player.

The maze is generated when the game starts and remains fixed while the player solves it.

## 💡 What Makes This Project Different?

Traditional maze games generally use fixed difficulty levels selected manually by the player.

This project introduces an **emotion-adaptive mechanism**, where the player's detected facial emotion influences the initial maze difficulty.

For example:

```text
Player feels Sad/Fear
        ↓
Easy Maze

Player is Neutral
        ↓
Medium Maze

Player is Happy/Surprised
        ↓
Harder Maze
```

This creates an interaction between **human emotional state and game difficulty**.

## 🔮 Future Enhancements

Possible improvements include:

* Continuously adapting difficulty based on real-time emotions
* More accurate emotion recognition
* Player stress estimation
* Eye-tracking integration
* Voice emotion detection
* Difficulty adjustment based on gameplay performance
* Player score and statistics
* Database for storing game sessions
* Web-based dashboard for emotion and gameplay analysis
* Machine-learning-based personalized difficulty prediction

## ⚠️ Notes

* A webcam is required for emotion detection.
* Good lighting improves facial emotion recognition.
* The first DeepFace execution may take longer because required models may need to be downloaded.
* Do not upload the virtual environment or large model files to GitHub.

## 👨‍💻 Author

**Vinit Trivedi**

Computer Science Engineer
Java Full Stack Developer | Python Developer | Machine Learning Enthusiast

GitHub: `https://github.com/vinittrivedi24`

LinkedIn: `https://www.linkedin.com/in/vinittrivedi46`

## 📄 License

This project is created for educational and academic purposes.