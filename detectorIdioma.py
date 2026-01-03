from langdetect import detect

def detectar_idioma(texto):
    idioma = detect(texto)
    print(f'El idioma detectado es: {idioma}')
    
if __name__ == "__main__":
    texto= input('Ingresa el texto para detectar el idioma: ')
    detectar_idioma(texto)