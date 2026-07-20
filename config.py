faceAbsenceTime = 3
scaleFactor=1.1
minNeighbors=5
windowOpenTime =5
#audioModule
# Audio
CHUNK = 1024
FORMAT = "paInt16"
CHANNELS = 1
RATE = 44100

# Thresholds
WHISPER_THRESHOLD = 20
SPEECH_THRESHOLD = 50

# Timers (seconds)
WARNING_TIME = 0.5
FLAG_TIME = 2

# States
CLEAR = "CLEAR"
WARNING = "WARNING"
FLAGGED = "FLAGGED"

# Debug
DEBUG = True


#THE FOUR CORNERS OF THE SCREEN
# Gaze detection bounds (defaults until calibration is implemented)
GAZE_MIN_H = 0.30
GAZE_MAX_H = 0.70
GAZE_MIN_V = 0.30
GAZE_MAX_V = 0.70