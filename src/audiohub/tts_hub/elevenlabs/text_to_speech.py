"""
text to speech by ElevenLabs

__author__ = "vci"
__copyright__ = "Copyright 2026, vci"
__license__ = "MIT"
__version__ = "1.0.0.10"
__maintainer__ = "vci"
__email__ = "modernui.app@gmail.com"
__status__ = "development"
__reference__ = "vci"
"""

import os
from pathlib import Path

from elevenlabs.client import ElevenLabs

from audiohub.shared.i_tts_proc import AbcTTSProc
from audiohub.shared.vars import ELEVEN_LABS__VARS


class TTSProc(AbcTTSProc):
    """
    text to speech
    AbcTTSProc implementation
    """

    def __init__(self, tts_proc_lib: AbcTTSProc | None = None):
        self.ttslib = tts_proc_lib

    def text_to_speech(self, text: str, file_out: str, **kvargs) -> None:
        """
        text to speech using ElevenLabs TTS
        :param text: text input
        :param file_out: file to save speech result
        :param kvargs: optional voice, model_id, output_format, wpm
        :return: None
        """
        api_key = os.getenv(ELEVEN_LABS__VARS.get("API_KEY", ""))
        if not api_key:
            raise ValueError(
                "ElevenLabs API key is not set; set ELEVENLABS_API_KEY in the environment"
            )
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
        voice_id = str(kvargs.get("voice", "FGr8QGkaG37Ub1YI8tEG"))
        model_id = str(kvargs.get("model_id", "eleven_multilingual_v2"))
        output_format = str(kvargs.get("output_format", "mp3_44100_128"))
        wpm = int(kvargs.get("wpm", 160))  # words per minute, optional
        speed = float(wpm/160)

        client = ElevenLabs(api_key=api_key)
        audio = client.text_to_speech.convert(
            text=text,
            voice_id=voice_id,
            model_id=model_id,
            voice_settings={"speed": speed},
            output_format=output_format,
        )

        output_path = Path(file_out)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("wb") as audio_file:
            if isinstance(audio, bytes):
                audio_file.write(audio)
            else:
                for chunk in audio:
                    if chunk:
                        audio_file.write(chunk)


    def tts_voice_list(self, gender: str, language: str = "en", age: str = "adult", **kvargs) -> list:
        """
        returns a list of available voices for TTS using ElevenLabs
        :param gender: gender of voice, e.g. male, female
        :param language: language of voice, e.g. en, es, fr
        :param age: age of voice, e.g. adult, child
        :param **kvargs: additional parameters for filtering voices
        :return: list of voices
        """
        api_key = os.getenv(ELEVEN_LABS__VARS.get("API_KEY", ""))
        if not api_key:
            raise ValueError(
                "ElevenLabs API key is not set; set ELEVENLABS_API_KEY in the environment"
            )

        client = ElevenLabs(api_key=api_key)
        voices = client.voices.list()

        filtered_voices = [
            voice for voice in voices
            if (gender.lower() in voice.gender.lower()) and
               (language.lower() in voice.language.lower()) and
               (age.lower() in voice.age.lower())
        ]

        return filtered_voices