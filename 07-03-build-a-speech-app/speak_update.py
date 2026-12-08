import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
import azure.cognitiveservices.speech as speechsdk

load_dotenv()  # reads the resource's address from the .env file
speech_config = speechsdk.SpeechConfig(
    endpoint=os.environ["RESOURCE_ENDPOINT"],
    token_credential=DefaultAzureCredential(),  # the sign-in from az login
)
speech_config.speech_synthesis_voice_name = "en-US-Ava:DragonHDLatestNeural"
audio_config = speechsdk.audio.AudioOutputConfig(filename="update-dale.wav")
synthesizer = speechsdk.SpeechSynthesizer(
    speech_config=speech_config,
    audio_config=audio_config,
)

update = (
    "Hello Dale, this is the Juniper Air baggage desk, about your golf bag "
    "with tag JA 2340. We have your voicemail, and a person on our team is "
    "finding out where your bag is right now. We will call you back today."
)
result = synthesizer.speak_text_async(update).get()
if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
    seconds = result.audio_duration.total_seconds()
    print(f"Saved update-dale.wav ({seconds:.1f} seconds of speech)")
else:
    print("Error:", result.cancellation_details.error_details)
