import pyaudio
import numpy as np
import time
import config as configaudio


class AudioMonitor:

    def __init__(self):
        self.audio = pyaudio.PyAudio()

        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=configaudio.CHANNELS,
            rate=configaudio.RATE,
            input=True,
            frames_per_buffer=configaudio.CHUNK
        )

        self.voice_start_time = None

        print("🎤 Microphone initialized successfully.")

    def check_audio(self):
        """
        Returns:
        CLEAR    -> No voice
        WARNING  -> Voice detected for WARNING_TIME seconds
        FLAGGED  -> Voice detected for FLAG_TIME seconds
        """

        data = self.stream.read(
            configaudio.CHUNK,
            exception_on_overflow=False
        )

        audio_data = np.frombuffer(data, dtype=np.int16)

        volume = np.abs(audio_data).mean()

        if configaudio.DEBUG:
            print(f"Volume: {volume:.2f}")

        # Voice detected
        if volume >= configaudio.WHISPER_THRESHOLD:

            # Start timer when voice begins
            if self.voice_start_time is None:
                self.voice_start_time = time.time()

            elapsed = time.time() - self.voice_start_time

            if elapsed >= configaudio.FLAG_TIME:
                return configaudio.FLAGGED

            elif elapsed >= configaudio.WARNING_TIME:
                return configaudio.WARNING

            else:
                return configaudio.CLEAR

        # No voice detected
        else:
            self.voice_start_time = None
            return configaudio.CLEAR

    def close(self):
        self.stream.stop_stream()
        self.stream.close()
        self.audio.terminate()


if __name__ == "__main__":

    monitor = AudioMonitor()

    print("Listening... Press Ctrl + C to stop.\n")

    try:
        while True:
            status = monitor.check_audio()
            print(status)
            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\nStopping Audio Monitor...")

    finally:
        monitor.close()
        print("Audio Monitor Closed.")