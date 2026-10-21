# python -m pip install faster-whisper 
# python -m pip show faster-whisper av

from faster_whisper import WhisperModel
from pathlib import Path

class WhisperTranscriber:
    def __init__(self):
        self.transcriber = WhisperModel(
            "tiny.en",
            device="cpu",
            compute_type="int8",
            cpu_threads=2
        )
        
        self.supported_formats = {
            ".flac",
            ".mp3",
            ".mp4",
            ".mpeg",
            ".mpga",
            ".m4a",
            ".ogg",
            ".wav",
            ".webm",
        }
        
    def transcribe(self, audio_path) -> str:
        path = Path(audio_path)
        print(path)
       
        
        if not path.is_file():
            raise FileNotFoundError(
                f"Audio file not found: {audio_path}"
            )
        
        if path.suffix.lower() not in self.supported_formats:
            raise ValueError(
                f"Unsupported audio format: {path.suffix}"
            )
        
        print("Transcribing audio...")
        
        try:
            segments, info = self.transcriber.transcribe(
                str(audio_path),
                language="en",
                beam_size=1,
                vad_filter=True,
            )
        
            transcript = " ".join(
                segment.text.strip()
                for segment in segments
            )
        
            print(f"\nDetected language: {info.language}")
            print(f"Transcript {transcript or '[No speech detected]'}")  
            
            return transcript
        except Exception as error:
            print(error)
        
        
        