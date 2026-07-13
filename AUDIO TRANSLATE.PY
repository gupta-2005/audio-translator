import googletrans
import speech_recognition as sr
import gtts
import playsound

# takelangyages from user
input_lang = input("enter the input language:")
output_lang = input("enter the output language:")


recognizer = sr.Recognizer()
with sr.Microphone() as source:
    print("speak something...")
    recognizer.adjust_for_ambient_noise(source, duration=2)
    audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language = input_lang)
        print("original text :", text)

    except sr.UnknownValueError:
        print("Could not understand the speech.")
        exit()

    # translate 
    translator = googletrans.Translator()
    translation = translator.translate(text, dest =output_lang)
    print( "Translated text :", translation.text)

    # covernt in audio
    convert_audio = gtts.gTTS(text = translation.text,lang =output_lang)
    convert_audio.save("output.mp3")
    playsound.playsound("output.mp3")

    