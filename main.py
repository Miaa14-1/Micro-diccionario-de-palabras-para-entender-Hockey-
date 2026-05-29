
Hockey_dict = {
            "SLAPSHOT": "Disparo muy fuerte realizado con impulso del stick",
            "STICK": "Palo con el que se realiza el movimiento del disco durante el juego",
            "FACEOFF": "Saque inicial donde el árbitro deja care el disco para el juego",
            "FORECHECK": "Presión ofensiva para recuperar el disco en campo rival",
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in Hockey_dict.keys():
    print(word, Hockey_dict[word])
else:
    print('Palabra no registrada')
