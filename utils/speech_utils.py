import os
import urllib.request
import tempfile
import numpy as np
import sounddevice as sd
import soundfile as sf
import onnxruntime as ort

# Offline ONNX Whisper tiny English model (works on Python 3.13)
MODEL_URL = "https://huggingface.co/csm123/Tiny-Whisper-ONNX/resolve/main/whisper-tiny.en.onnx"
MODEL_PATH = "offline_models/stt/whisper-tiny.en.onnx"

def download_whisper_model():
    """Download the ONNX Whisper tiny model if not present."""
    if not os.path.exists(MODEL_PATH):
        print("🔽 Downloading offline Whisper STT model (tiny)…")
        os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("✔ Model downloaded:", MODEL_PATH)

def record_audio(duration=5, samplerate=16000):
    """Record user speech into a temporary WAV file."""
    print("\n🎤 Speak now… recording for", duration, "seconds.")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()

    wav_path = tempfile.NamedTemporaryFile(delete=False, suffix=".wav").name
    sf.write(wav_path, audio, samplerate)
    return wav_path

def transcribe_audio():
    """Run offline Whisper ONNX model for speech-to-text."""
    download_whisper_model()

    wav_path = record_audio()

    data, sr = sf.read(wav_path)
    data = data.astype(np.float32)

    # Whisper model expects shape (1, samples)
    data = np.expand_dims(data, axis=0)

    print("⏳ Transcribing offline using Whisper ONNX…")

    session = ort.InferenceSession(MODEL_PATH, providers=["CPUExecutionProvider"])

    input_name = session.get_inputs()[0].name
    outputs = session.run(None, {input_name: data})

    # Model returns a string output
    transcript = outputs[0][0]

    transcript = transcript.strip()
    print("📝 You said:", transcript)

    return transcript
