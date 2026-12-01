print(
    "=========================================\n   Generador de marcas de tacos 1.0 \n=========================================\n"
)
print("Responde estas dos preguntas con UNA sola palabra para bautizar tu taquería:\n")

palabra_1 = input("¿Cuál es tu ingrediente o sabor favorito?: ")
palabra_2 = input(
    "Escribe un adjetivo divertido o intenso (ej. Bravo, Loco, Supremo): "
)

print(
    '¡Listo para abrir! El nombre oficial de tu taquería es:\n"Tacos '
    + palabra_1
    + " "
    + palabra_2
    + '"'
)
