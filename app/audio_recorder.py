from pathlib import Path
from tempfile import NamedTemporaryFile
from threading import Event, Lock

import sounddevice as sd
import soundfile as sf

class AudioRecorder:
    def __init__(
        self, 
        sample_rate: int = 16_000,
        channels: int = 1
    ) -> None:
        self.sample_rate = sample_rate
        self.channels = channels
    
    def record(self) -> Path:
        print("\nRecording... Press Enter to stop.")
        
        chunks = []
        recording_finished = Event()
        lock = Lock()
        
        def capture_audio(indata, frames, time_info, status):
            if status:
                print(f"\nAudio warning: {status}")
            with lock:
                chunks.append(indata.copy())
        
        try:
            with sd.InputStream(
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype="float32",
                callback=capture_audio
            ):
                input()
        
        except Exception as error:
            raise RuntimeError(
                "Could not record audio. Check your microphone "
                "and system permissions."
            ) from error
            
        recording_finished.set()
        
        with lock:
            if not chunks:
                raise RuntimeError("No audio was recorded.")
            
            audio_data = __import__("numpy").concatenate(
                chunks,
                axis=0
            )
            
            temp_file = NamedTemporaryFile(
                suffix=".wav",
                delete=False,
            )
            
            temp_path = Path(temp_file.name)
            temp_file.close()
            
        try:
            sf.write(
                str(temp_path),
                audio_data,
                self.sample_rate,
            )
            print(f"Audio file: {temp_path}")
            print(f"File size: {temp_path.stat().st_size} bytes")
            print(f"File exists: {temp_path.is_file()}")
        except Exception:
            temp_path.unlink(missing_ok=True)
            raise
        
        print("Recording saved temporarily.")
        return temp_path