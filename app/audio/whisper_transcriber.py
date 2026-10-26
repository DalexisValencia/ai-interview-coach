# python -m pip install faster-whisper 
# python -m pip install "av<19"

from faster_whisper import WhisperModel
from pathlib import Path

class WhisperTranscriber:
    def __init__(self):
        # self.transcriber: WhisperModel | None = None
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
    
    def _get_transcriber(self) -> WhisperModel:
        if self.transcribe is None:
            self.transcriber = WhisperModel(
                "tiny.en",
                device="cpu",
                compute_type="int8",
                cpu_threads=2,
            )
        
        return self.transcriber
        
    def transcribe(self, audio_path:str | Path) -> str:
        path = Path(audio_path)
        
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
            # transcribre = self._get_transcriber()
            transcribre = self.transcriber
            
            segments, info = transcribre.transcribe(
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
            
            if not transcript:
                raise RuntimeError(
                    "No speech could be transcribed from the audio."
                )
            
            return transcript
            
        except Exception as error:
            print(error)
            raise

        except Exception as error:
            raise RuntimeError(
                "Transcription failed. Please try recording again."
            ) from error
        
        