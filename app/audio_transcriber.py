from pathlib import Path
from openai import APIError, OpenAI

class AudioTranscriber:
    def __init__(self, client=None):
        self.client = client or OpenAI()
        
    def transcribe(self, audio_path: str) -> str:
        path = Path(audio_path)
        
        if not path.is_file():
            raise FileNotFoundError(
                f"Audio file not found: {audio_path}"
            )
            
        supported_formats = {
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
        
        if path.suffix.lower() not in supported_formats:
            raise ValueError(
                f"Unsupported audio format: {path.suffix}"
            )
        
        try:
            with path.open("rb") as audio_file:
                result = self.client.audio.transcriptions.create(
                    model="gpt-transcribe",
                    file=audio_file,
                )
            
            transcript = result.text.strip()
            
            if not transcript:
                raise RuntimeError(
                    "No speech could be transcribed from the audio."
                )
                
            return transcript

        except APIError as error:
            raise RuntimeError(
                "Audio transcription failed. "
                "Please try again later."
            ) from error
            