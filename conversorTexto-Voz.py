    from gtts import gTTS

    def main():
        text = input("Ingrese el texto que desea convertir a voz: ")
        tts = gTTS(text, lang='es')
        tts.save('output.mp3')
        print('Archivo de voz guardado como output')
        
    if __name__ == '__main__':
        main()