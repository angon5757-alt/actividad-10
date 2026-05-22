import speech_recognition as sr

filename = "audio.wav"
output_file = "transcripcion_audio.txt"

r = sr.Recognizer()

try: 
    with sr.AudioFile(filename) as source:
        duration = int(source.DURATION)
        full_transcription = ""
        print("Procesando el audio")
        for i in range(0, duration, 10):
            try:
                audio_data = r.record(source, duration=10)
                text = r.recognize_google(audio_data, language="es-ES")
                full_transcription += text + "\n"
                print (f"framgento {i // 10 + 1}: {text}")
            except sr.UnknownValueError:
                print (f"framgento {i // 10 + 1}: No se entendio")
                full_transcription += "[No se entendio]\n"
            except sr.RequestError as e:
                print (f"Error al comunicarse con los servicios de google: {e}")
                break
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_transcription)
        print(f"Transcripcion completa y guardada en {output_file}")

except FileNotFoundError:
    print(f"El archivo {filename} nno se encontro. Asegurate que el archivo exista")
except ValueError as e:
    print(f"Ocurrio un error inesperado: {e}")



