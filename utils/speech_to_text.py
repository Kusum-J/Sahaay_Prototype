import os
import urllib.request
import tempfile
import numpy as np
import sounddevice as sd
import soundfile as sf
import onnxruntime as ort

# Offline Whisper-Tiny model (English only)
MODEL_URL = "https://huggingface.co/csm123/Tiny-Whisper-ONNX/resolve/main/whisper-tiny.en.onnx"
MODEL_PATH = "offline_models/stt/whisper-tiny.en.onnx"


def download_model():
    """Download the Whisper Tiny ONNX model if not already present."""
    folder = os.path.dirname(MODEL_PATH)
    os.makedirs(folder, exist_ok=True)

    if not os.path.exists(MODEL_PATH):
        print("🔽 Downloading Whisper Tiny STT model…")
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("✔ Model downloaded.")


def record_audio(duration=5, samplerate=16000):
    """Record user's voice into a temporary WAV file."""
    print("\n🎤 Speak now… recording", duration, "seconds.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()

    wav_path = tempfile.NamedTemporaryFile(delete=False, suffix=".wav").name
    sf.write(wav_path, audio, samplerate)
    return wav_path


def transcribe_audio():
    """Convert recorded speech → text using Whisper ONNX."""
    download_model()

    wav_path = record_audio()

    audio_data, sr = sf.read(wav_path)
    audio_data = audio_data.astype(np.float32)
    audio_data = np.expand_dims(audio_data, axis=0)  # (1, samples)

    print("⏳ Running offline speech recognition…")

    session = ort.InferenceSession(MODEL_PATH, providers=["CPUExecutionProvider"])
    input_name = session.get_inputs()[0].name

    output = session.run(None, {input_name: audio_data})
    text = output[0][0].strip()

    print("📝 You said:", text)
    return text
