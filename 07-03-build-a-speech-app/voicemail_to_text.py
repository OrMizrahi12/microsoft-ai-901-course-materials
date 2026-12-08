import os
import sys
import textwrap
import threading
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
import azure.cognitiveservices.speech as speechsdk

load_dotenv()  # reads the resource's address from the .env file
speech_config = speechsdk.SpeechConfig(
    endpoint=os.environ["RESOURCE_ENDPOINT"],
    token_credential=DefaultAzureCredential(),  # the sign-in from az login
)
speech_config.speech_recognition_language = "en-US"
audio_config = speechsdk.audio.AudioConfig(filename=sys.argv[1])
recognizer = speechsdk.SpeechRecognizer(
    speech_config=speech_config,
    audio_config=audio_config,
)

phrases = speechsdk.PhraseListGrammar.from_recognizer(recognizer)
phrases.addPhrase("JA 2340")  # a tag the desk expects to hear
phrases.setWeight(2.0)  # weigh the hint strongly for noisy audio

finished = threading.Event()  # a flag the program waits for


def heard(event):  # runs for each sentence Azure Speech writes down
    print(textwrap.fill(event.result.text, 72))


def stopped(event):  # runs at the end of the file, or on an error
    details = event.cancellation_details
    if details.reason == speechsdk.CancellationReason.Error:
        print("Error:", details.error_details)
    finished.set()


recognizer.recognized.connect(heard)
recognizer.canceled.connect(stopped)
print("Listening to", sys.argv[1])
recognizer.start_continuous_recognition()
finished.wait()  # waits until the whole file has been heard
recognizer.stop_continuous_recognition()
