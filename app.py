import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
from googletrans import Translator
import time
#Configuracion
sample_rate = 44100
duration = 4

#Variable de control
score = 0
errors = 0
max_errors = 3

#Palabras por nivel
words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

#Dificultad
print("Bienvenido!!!")
print("Elige tu nivel de dificultad: facil / medio / dificil")
level = input("-> ").strip().lower()
while level not in words_by_level:
    print("Nivel no encontrado :(, intenta de nuevo")
    level = input("->").strip().lower()

word_list = words_by_level[level]

random.shuffle(word_list)
print("Veras una palabra en español, try pronounce its translate in eanglish")

#Inilización de las herraminetas
recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print(f"Palabra: {word}")

    print("Habla ahora")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("Grabacion completa")
    

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            recognised = recognizer.recognize_google(audio, language="en").lower()

            print("Dijistee...")

            time.sleep(2)
            print(recognised)

            #Traduccion
            translation = translator.translate(word, src="es", dest="en").text.lower()
            print("🔤 Traducción:", translation)

            if recognised == translation:
                score += 1
                print("Correcto")
            else:
                errors += 1
                print(f"Incorrecto, {errors}/{max_errors}")
            if errors >= max_errors:
                print("El juego a Terminado: Cometiste 3 errores")
                
                break

    except sr.UnknownValueError:
        errors += 1
        print(f"😕 No se pudo reconocer el habla. Errores: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Juego terminado. Cometiste 3 errores.")
            break
    except sr.RequestError as e:
        print(f"❗ Error del servicio: {e}")
        break


