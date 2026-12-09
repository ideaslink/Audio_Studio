"""
text to speech by Google Cloud

__author__ = "vci"
__copyright__ = "Copyright 2026, vci"
__license__ = "MIT"
__version__ = "1.0.0.10"
__maintainer__ = "vci"
__email__ = "modernui.app@gmail.com"
__status__ = "development"
__reference__ = "vci"
"""

from pathlib import Path

from google.cloud import texttospeech

from audiohub.shared.i_tts_proc import AbcTTSProc


class TTSProc(AbcTTSProc):
    """
    text to speech
    AbcTTSProc implementation
    """

    def __init__(self, tts_proc_lib: AbcTTSProc | None = None):
        self.ttslib = tts_proc_lib

    def text_to_speech(self, text: str, file_out: str, **kvargs) -> None:
        """
        text to speech using Google Cloud Text-to-Speech
        :param text: text input
        :param file_out: file to save speech result
        :param kvargs: optional language_code, voice, speaking_rate, pitch,
                       audio_encoding, volume_gain_db
        :return: None
        """
        language_code = str(kvargs.get("language_code", "en-US"))
        voice_name = str(kvargs.get("voice", "en-US-Neural2-A"))
        speaking_rate = float(kvargs.get("speaking_rate", 1.0))
        pitch = float(kvargs.get("pitch", 0.0))
        volume_gain_db = float(kvargs.get("volume_gain_db", 0.0))

        encoding_name = str(kvargs.get("audio_encoding", "MP3")).upper()
        audio_encoding = getattr(texttospeech.AudioEncoding, encoding_name, texttospeech.AudioEncoding.MP3)

        client = texttospeech.TextToSpeechClient()

        synthesis_input = texttospeech.SynthesisInput(text=text)
        voice = texttospeech.VoiceSelectionParams(
            language_code=language_code,
            name=voice_name,
        )
        audio_config = texttospeech.AudioConfig(
            audio_encoding=audio_encoding,
            speaking_rate=speaking_rate,
            pitch=pitch,
            volume_gain_db=volume_gain_db,
        )

        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice,
            audio_config=audio_config,
        )

        output_path = Path(file_out)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(response.audio_content)

    def tts_voice_list(self, gender: str, language: str = "en", age: str = "adult", **kvargs) -> list:
        """
        returns a list of available voices for TTS using Google Cloud Text-to-Speech
        :param gender: gender of voice, e.g. male, female
        :param language: language of voice, e.g. en, es, fr
        :param age: age of voice, e.g. adult, child
        :param **kvargs: additional parameters for filtering voices
        :return: list of voices
        """
        client = texttospeech.TextToSpeechClient()
        voices = client.list_voices(language_code=language).voices

        filtered_voices = []
        for voice in voices:
            if gender and voice.ssml_gender.name.lower() != gender.lower():
                continue
            if age and voice.age.name.lower() != age.lower():
                continue
            filtered_voices.append(voice)

        return filtered_voices