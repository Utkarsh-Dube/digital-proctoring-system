# ==========================================
# AI Proctoring System Configuration
# ==========================================

# ----------------------------
# Audio Settings
# ----------------------------

# Microphone
CHUNK = 1024                  # Samples per frame
FORMAT = "paInt16"            # PyAudio format
CHANNELS = 1                  # Mono microphone
RATE = 44100                  # Sampling rate (Hz)

# ----------------------------
# Voice Detection Thresholds
# ----------------------------

# Silence: 0–20
# Whisper: 20–80
# Normal Speech: 80–300+
# Loud Speech: 300+

WHISPER_THRESHOLD = 20
SPEECH_THRESHOLD = 50

# ----------------------------
# Time Thresholds (seconds)
# ----------------------------

WARNING_TIME = 0.5
FLAG_TIME = 2

# ----------------------------
# Detection States
# ----------------------------

CLEAR = "CLEAR"
WARNING = "WARNING"
FLAGGED = "FLAGGED"

# ----------------------------
# Debug Mode
# ----------------------------

DEBUG = True