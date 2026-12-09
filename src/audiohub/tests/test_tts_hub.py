"""
tests for text-to-speech processing

__author__ = "vci"
__copyright__ = "Copyright 2026, vci"
__license__ = "MIT"
__version__ = "1.0.0.10"
__maintainer__ = "vci"
__email__ = "modernui.app@gmail.com"
__status__ = "development"
__reference__ = "vci"

notes:

- use pytest: pytest
- use unittest: indiviual or all tests: python -m unittest src/audiohub/tests/test_tts_hub.py

"""

from audiohub.shared.i_tts_proc import AbcTTSProc # shared.i_tts_proc import AbcTTSProc
# from tts_hub.espeak import text_to_speech
# import audiohub.tts_hub.espeak
# import audiohub.tts_hub.breeze_blue

from audiohub.tts_hub.breeze_blue import text_to_speech as tts_breeze_blue
from audiohub.tts_hub.espeak import text_to_speech as tts_espeak
from audiohub.tts_hub.azure import text_to_speech as tts_azure
from audiohub.tts_hub.elevenlabs import text_to_speech as tts_elevenlabs
from audiohub.tts_hub.google import text_to_speech as tts_google
import audiohub.tts_hub.text_to_speech


import unittest
import pytest
import os
import sys
from pathlib import Path


class TTSUtilTest(unittest.TestCase):
    """
    unit test for TTS
    """

    def __init__(self, *args, **kvargs):
        super().__init__(*args, **kvargs)
        self.filepath = Path("assets/result-tts.wav")

    def setUp(self):
        pass

    @pytest.mark.skip(reason="skip this test for now")
    # @unittest.skip("skip this test for now")
    def test_text_to_speech_espeak(self):
        """
        test text to speech
        """
        # test tts with espeak-ng
        ttslib: AbcTTSProc = tts_espeak.TTSProc()  # audiohub.tts_hub.espeak.text_to_speech.TTSProc()
        # text = 'ni3 hao3, shi4 jie4!'
        # 'welcome 你好，欢迎来到上海！'
        text = "welcome to Miami, Florida, the sunshine state. Enjoy the beach and the sun!"
        data = {"region": "eastus", "wpm": 160}
        # ttslib.text_to_speech(text, file_out=self.filepath, **data)
        audiohub.tts_hub.text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(text, file_out=self.filepath, **data)
        # text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(text, file_out=self.filepath, **data)
        self.assertTrue(Path(self.filepath).exists())

    @pytest.mark.skip(reason="skip this test for now")
    def test_text_to_speech_breeze_blue(self):
        """
        test text to speech using breeze blue
        """

        self.filepath = Path("assets/result-tts-breeze.mp3")

        # test tts with espeak-ng
        ttslib: AbcTTSProc = tts_breeze_blue.TTSProc()
        # text = 'ni3 hao3, shi4 jie4!'
        # 'welcome 你好，欢迎来到上海！'
        text = "welcome to Miami of Florida, the sunshine state. Enjoy the beach and the sun!"
        data = {"model_id": "breeze-tts-2", "wpm": 170, "voice": "voc_xeh3w54cqvnp"}
        audiohub.tts_hub.text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(text, file_out=self.filepath, **data)
        self.assertTrue(Path(self.filepath).exists())

    @pytest.mark.skip(reason="skip this test for now")
    def test_text_to_speech_azure(self):
        """
        test text to speech using Azure
        """

        self.filepath = Path("assets/result-tts-azure.mp3")

        # test tts with espeak-ng
        ttslib: AbcTTSProc = tts_azure.TTSProc()
        text = "Our Miami gateway: 3 days in Miami... Sun, Sea, and Us."
        # text = "Seagulls overhead, sand under our feet. and nowhere else we'd like to be."
        # text = "welcome to Miami, Florida, the sunshine state. Enjoy the beach and the sun!"
        voice = "en-US-Jenny:DragonHDLatestNeural" #  "en-US-Andrew:DragonHDLatestNeural" # "en-US-JennyNeural"
        data = {"region": "eastus", "wpm": 140, "voice": voice}
        audiohub.tts_hub.text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(text, file_out=self.filepath, **data)
        self.assertTrue(Path(self.filepath).exists())

    # @pytest.mark.skipif(
    #     reason="skip this test for now"
    # )
    def test_text_to_speech_elevenlabs(self):
        """
        test text to speech using ElevenLabs
        """

        self.filepath = Path("assets/result-tts-elevenlabs.mp3")
        voice = "EXAVITQu4vr4xnSDxMaL" # 
        # prefessional - female = en - US
        # voice = "21m00Tcm4TlvDq8ikWAM"
        # narration - female - Laura - en - US
        # voice = "GZ4PpFJV8ikEGUtBrjK7"
        # conversation - male - Make Mills - en - US
        # voice = "sEvGe9OwdHzYMnAxOHZM"
        # warm, soft, and sultry- jenna - female - en - US
        # voice = "qFjcP4hHD9WIdODvuJOJ"
        # narrator - immersive, gripping - Lauren = female - en - US
        # voice = "wcxHjmDxxWpJJnP7rNHh"
        # elearning & training -  mail = mike mills - en - US
        # voice = "FGr8QGkaG37Ub1YI8tEG" # paid
        # paid plan: "21m00Tcm4TlvDq8ikWAM"  "pNInz6obpgDQGcFmaJgB"  # "EXAVITQu4vr4xnSDxMaL"  # "ErXwobaYiN019PkySvjV"  # "pNInz6obpgDQGcFmaJgB"  

        ttslib: AbcTTSProc = tts_elevenlabs.TTSProc()
        text = "Our Miami gateway: 3 days in Miami... Sun, Sea, and Us."
        # text = "Seagulls overhead, sand under our feet. and nowhere else we'd like to be."
        # text = "welcome to Miami of Florida, the sunshine state. Enjoy the beach and the sun!"
        data = {
            "voice": voice,
            "model_id": "eleven_flash_v2_5",
            "wpm": 150,
            "output_format": "mp3_44100_128",
        }
        # data = {
        #     "voice": "21m00Tcm4TlvDq8ikWAM",
        #     "model_id": "eleven_multilingual_v2",
        #     "output_format": "mp3_44100_128",
        # }
        audiohub.tts_hub.text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(
            text, file_out=self.filepath, **data
        )
        self.assertTrue(Path(self.filepath).exists())

    @pytest.mark.skipif(
        reason="skip this test for now"
    )
    def test_text_to_speech_google(self):
        """
        test text to speech using Google Cloud
        """

        self.filepath = Path("assets/result-tts-google.mp3")

        ttslib: AbcTTSProc = tts_google.TTSProc()
        text = "welcome to Miami of Florida, the sunshine state. Enjoy the beach and the sun!"
        data = {
            "language_code": "en-US",
            "voice": "en-US-Neural2-A",
            "speaking_rate": 1.0,
            "pitch": 0.0,
            "audio_encoding": "MP3",
            "volume_gain_db": 0.0,
        }
        audiohub.tts_hub.text_to_speech.TTSProcessingTextToSpeech(ttslib).text_to_speech(
            text, file_out=self.filepath, **data
        )
        self.assertTrue(Path(self.filepath).exists())

    def tearDown(self) -> None:
        pass


if __name__ == '__main__':
    unittest.main()
