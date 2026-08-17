import cv2
import pygame
import time

from emotion_detector import EmotionDetector
from game import MazeGame


def emotion_to_difficulty(emotion):

    emotion = emotion.lower()

    mapping = {
        "sad": 1,
        "fear": 1,
        "disgust": 2,
        "angry": 2,
        "neutral": 3,
        "happy": 4,
        "surprise": 5
    }

    return mapping.get(emotion, 3)


def main():

    print("=" * 55)
    print("          EMOTION ADAPTIVE MAZE GAME")
    print("=" * 55)

    detector = None
    game = None

    try:

        # --------------------------------
        # START EMOTION DETECTOR
        # --------------------------------

        detector = EmotionDetector()

        print("\nCamera started.")
        print("Look at the camera...")
        print("Detecting your emotion...")

        # --------------------------------
        # GET INITIAL EMOTION
        # --------------------------------

        emotion = "neutral"

        # Wait until emotion is detected
        detection_start = time.time()

        while time.time() - detection_start < 5:

            detected_emotion, frame = detector.detect()

            if frame is not None:

                cv2.imshow(
                    "Emotion Detection",
                    frame
                )

            emotion = detected_emotion

            # Allow camera window to update
            if cv2.waitKey(1) & 0xFF == ord("q"):
                return

        # --------------------------------
        # GENERATE FIRST MAZE
        # --------------------------------

        difficulty = emotion_to_difficulty(
            emotion
        )

        print()
        print("======================================")
        print("INITIAL EMOTION :", emotion.upper())
        print("DIFFICULTY      :", difficulty)
        print("GENERATING MAZE...")
        print("======================================")

        game = MazeGame(
            difficulty,
            emotion
        )

        # --------------------------------
        # PLAY MAZE
        # --------------------------------

        while True:

            # --------------------------------
            # DETECT EMOTION IN BACKGROUND
            # --------------------------------

            detected_emotion, frame = (
                detector.detect()
            )

            if frame is not None:

                cv2.imshow(
                    "Emotion Detection",
                    frame
                )

            # IMPORTANT:
            # We DO NOT change the maze here.
            # Emotion is only being monitored.

            # --------------------------------
            # RUN CURRENT MAZE
            # --------------------------------

            result = game.update()

            if result == "quit":

                break

            # --------------------------------
            # MAZE COMPLETED
            # --------------------------------

            if game.completed:

                print()
                print("=" * 50)
                print("MAZE COMPLETED!")
                print("=" * 50)

                print(
                    "Current emotion:",
                    detected_emotion.upper()
                )

                # Wait a little
                time.sleep(1)

                # --------------------------------
                # GET NEW EMOTION
                # FOR NEXT MAZE
                # --------------------------------

                print(
                    "\nDetecting emotion for next maze..."
                )

                emotion_start = time.time()

                while (
                    time.time() - emotion_start
                    < 2
                ):

                    new_emotion, frame = (
                        detector.detect()
                    )

                    if frame is not None:

                        cv2.imshow(
                            "Emotion Detection",
                            frame
                        )

                    detected_emotion = (
                        new_emotion
                    )

                    cv2.waitKey(1)

                # --------------------------------
                # NEW DIFFICULTY
                # --------------------------------

                new_difficulty = (
                    emotion_to_difficulty(
                        detected_emotion
                    )
                )

                print()
                print(
                    "======================================"
                )

                print(
                    "NEXT EMOTION :",
                    detected_emotion.upper()
                )

                print(
                    "NEXT DIFFICULTY :",
                    new_difficulty
                )

                print(
                    "GENERATING NEW MAZE..."
                )

                print(
                    "======================================"
                )

                # Close old Pygame
                pygame.quit()

                # Generate new maze
                game = MazeGame(
                    new_difficulty,
                    detected_emotion
                )

            # --------------------------------
            # EXIT CAMERA
            # --------------------------------

            if cv2.waitKey(1) & 0xFF == ord("q"):

                break

    except Exception as e:

        print()
        print("ERROR:")
        print(e)

    finally:

        print("\nClosing game...")

        if detector is not None:

            detector.release()

        pygame.quit()

        cv2.destroyAllWindows()


if __name__ == "__main__":

    main()