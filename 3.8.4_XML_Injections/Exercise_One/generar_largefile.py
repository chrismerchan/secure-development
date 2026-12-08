# Genera un XML malformado con muchas etiquetas de inicio sin cerrar.
# Equivalente a genLargeFile.c del repositorio, pero con tamaño configurable.
# Uso: python generar_largefile.py [numero_de_etiquetas]   (por defecto: 10000000)
import sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
with open("largeFile.xml", "w") as f:
    for i in range(n):
        f.write("<A%d>\n" % i)
print("Generadas %d etiquetas en largeFile.xml" % n)
