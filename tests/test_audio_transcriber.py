
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))

from audio.audio_transcriber import AudioTranscriber


class TestAudioTranscriber(unittest.TestCase):

    def setUp(self):
        self.client = Mock()
        self.transcriber = AudioTranscriber(
            client=self.client
        )

    def test_transcribes_audio_file(self):
        with tempfile.TemporaryDirectory() as directory:
            audio_path = Path(directory) / "answer.wav"
            audio_path.write_bytes(b"fake audio data")

            self.client.audio.transcriptions.create.return_value = (
                Mock(text="  I led a frontend migration.  ")
            )

            result = self.transcriber.transcribe(
                str(audio_path)
            )

        self.assertEqual(
            result,
            "I led a frontend migration.",
        )
        self.client.audio.transcriptions.create.assert_called_once()

    def test_raises_error_when_file_does_not_exist(self):
        with self.assertRaises(FileNotFoundError):
            self.transcriber.transcribe(
                "missing_recording.wav"
            )

    def test_rejects_unsupported_format(self):
        with tempfile.TemporaryDirectory() as directory:
            audio_path = Path(directory) / "answer.txt"
            audio_path.write_text("not audio")

            with self.assertRaises(ValueError):
                self.transcriber.transcribe(
                    str(audio_path)
                )

    def test_rejects_empty_transcription(self):
        with tempfile.TemporaryDirectory() as directory:
            audio_path = Path(directory) / "answer.wav"
            audio_path.write_bytes(b"fake audio data")

            self.client.audio.transcriptions.create.return_value = (
                Mock(text="   ")
            )

            with self.assertRaisesRegex(
                RuntimeError,
                "No speech",
            ):
                self.transcriber.transcribe(
                    str(audio_path)
                )


if __name__ == "__main__":
    unittest.main()
