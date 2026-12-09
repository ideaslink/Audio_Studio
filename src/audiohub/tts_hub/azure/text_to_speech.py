"""
text to speech by azure

__author__ = "vci"
__copyright__ = "Copyright 2026, vci
__license__ = "MIT
__version__ = "1.0.0.10"
__maintainer__ = "vci"
__email__ = "modernui.app@gmail.com"
__status__ = "development"
__reference__ = "vci"

"""
    
from audiohub.shared.i_tts_proc import AbcTTSProc
import azure.cognitiveservices.speech as speechsdk

from audiohub.shared.vars import AZURE_SPEECH_VARS
import os


class TTSProc(AbcTTSProc):
    """
    text to speech
    AbcTTSProc implementation
    """

    def __init__(self, tts_proc_lib: AbcTTSProc | None = None):
        self.ttslib = tts_proc_lib

    def text_to_speech(self, text: str, file_out: str, **kvargs) -> None:
        """
        text to speech using azure tts
        :param text: text input
        :param file_out: file to save speech result
        :param kvargs: optional
        :return: None
        """
        api_key = os.getenv(AZURE_SPEECH_VARS.get("API_KEY", ""))
        # region = "eastus"
        # voice = 'en-US-AriaNeural'
        # wpm = 60
        # print(f"azure api key: {api_key}, keyname: {AZURE_SPEECH_VARS.get('API_KEY', '')}")
        
        # apply attributes
        region = str(kvargs.get("region", "eastus"))
        wpm = int(kvargs.get("wpm", 60))
        voice = str(kvargs.get("voice", "en-US-AriaNeural"))

        # if "region" in kvargs:
        #     region = kvargs['region']
        # if "wpm" in kvargs:
        #     wpm = kvargs['wpm']
        # if "voice" in kvargs:
        #     voice = kvargs['voice']

        speech_config = speechsdk.SpeechConfig(subscription=api_key, region=region)
        speech_config.speech_synthesis_voice_name = voice
        speech_config.wpm = wpm
        audio_config = speechsdk.audio.AudioOutputConfig(filename=str(file_out))

        # use the default speaker as audio output.
        speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)
        

        result = speech_synthesizer.speak_text_async(text).get()

        # # retrieve voice information
        # voice_result = speech_synthesizer.get_voices_async("zh-CN").get()
        # for v in voice_result.voices:
        #     print(f"Voice: {v.short_name}, gender: {v.gender}, locale: {v.locale}")

        # Check result
        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            print(f"Speech synthesized for text {text}")
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            print(f"Speech synthesis canceled: {cancellation_details.reason}")

def tts_voice_list(self, gender: str, language: str = "en", age: str = "adult", **kvargs) -> list:
        """
        returns a list of available voices for TTS using azure tts
        :param gender: gender of voice, e.g. male, female
        :param language: language of voice, e.g. en, es, fr
        :param age: age of voice, e.g. adult, child
        :param **kvargs: additional parameters for filtering voices
        :return: list of voices
        """
        api_key = os.getenv(AZURE_SPEECH_VARS.get("API_KEY", ""))
        region = str(kvargs.get("region", "eastus"))

        speech_config = speechsdk.SpeechConfig(subscription=api_key, region=region)
        speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)

        # retrieve voice information
        voice_result = speech_synthesizer.get_voices_async(language).get()
        voices = []
        for v in voice_result.voices:
            if (gender and v.gender != gender) or (age and v.age != age):
                continue
            voices.append(v.short_name)
        
        return voices