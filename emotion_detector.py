import cv2
from deepface import DeepFace
from collections import Counter, deque
import time


class EmotionDetector:

    def __init__(self):

        print("Initializing emotion detector...")

        # Open webcam
        self.camera = cv2.VideoCapture(0)

        if not self.camera.isOpened():
            raise RuntimeError(
                "Could not open webcam. "
                "Try changing VideoCapture(0) to VideoCapture(1)."
            )

        # Camera settings
        self.camera.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            640
        )

        self.camera.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            480
        )

        # Emotion history
        self.emotion_history = deque(
            maxlen=5
        )

        # Current stable emotion
        self.current_emotion = "neutral"

        # Last confidence
        self.confidence = 0

        # Analyze every 0.7 seconds
        self.analysis_interval = 0.7

        self.last_analysis_time = 0

        print("Emotion detector ready.")
        print("Webcam ready.")

    def detect(self):

        # Read webcam frame
        success, frame = self.camera.read()

        if not success:

            print("Could not read webcam frame.")

            return (
                self.current_emotion,
                None
            )

        # Mirror webcam
        frame = cv2.flip(
            frame,
            1
        )

        current_time = time.time()

        # ---------------------------------------
        # ANALYZE EMOTION
        # ---------------------------------------

        if (
            current_time -
            self.last_analysis_time
            >= self.analysis_interval
        ):

            self.last_analysis_time = current_time

            try:

                result = DeepFace.analyze(
                    img_path=frame,
                    actions=["emotion"],
                    detector_backend="opencv",
                    enforce_detection=False,
                    silent=True
                )

                # DeepFace sometimes returns list
                if isinstance(result, list):

                    if len(result) == 0:
                        return (
                            self.current_emotion,
                            frame
                        )

                    result = result[0]

                # --------------------------------
                # GET EMOTIONS
                # --------------------------------

                emotions = result.get(
                    "emotion",
                    {}
                )

                if len(emotions) > 0:

                    detected_emotion = max(
                        emotions,
                        key=emotions.get
                    ).lower()

                    confidence = float(
                        emotions[
                            detected_emotion
                        ]
                    )

                    self.confidence = confidence

                    print(
                        "Detected:",
                        detected_emotion.upper(),
                        "| Confidence:",
                        round(
                            confidence,
                            2
                        )
                    )

                    # --------------------------------
                    # CONFIDENCE FILTER
                    # --------------------------------

                    if confidence >= 20:

                        self.emotion_history.append(
                            detected_emotion
                        )

                        # --------------------------------
                        # STABILIZE EMOTION
                        # --------------------------------

                        if len(
                            self.emotion_history
                        ) >= 3:

                            emotion_count = Counter(
                                self.emotion_history
                            )

                            stable_emotion, count = (
                                emotion_count.most_common(1)[0]
                            )

                            # At least 2 matching readings
                            if count >= 2:

                                self.current_emotion = (
                                    stable_emotion
                                )

            except Exception as e:

                print(
                    "Emotion detection error:",
                    str(e)
                )

        # ---------------------------------------
        # DRAW INFORMATION ON CAMERA
        # ---------------------------------------

        self.draw_information(
            frame
        )

        return (
            self.current_emotion,
            frame
        )

    def draw_information(self, frame):

        # Emotion text
        emotion_text = (
            "Emotion: "
            + self.current_emotion.upper()
        )

        cv2.putText(
            frame,
            emotion_text,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        # Confidence
        confidence_text = (
            "Confidence: "
            + str(
                round(
                    self.confidence,
                    1
                )
            )
            + "%"
        )

        cv2.putText(
            frame,
            confidence_text,
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        # Instructions
        cv2.putText(
            frame,
            "Press Q to exit",
            (20, 110),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

    def release(self):

        if self.camera is not None:

            self.camera.release()

            self.camera = None

        cv2.destroyAllWindows()