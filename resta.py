import cv2
import numpy as np
from matplotlib import pyplot as plt

# Cargar las dos imágenes
img1 = cv2.imread('sintraza.png')
img2 = cv2.imread('contraza.png')

# Asegurarse de que las imágenes tengan el mismo tamaño
if img1.shape != img2.shape:
    print("Las imágenes no tienen el mismo tamaño.")
else:
    # Restar las dos imágenes
    img_resta = cv2.absdiff(img1, img2)

    # Mostrar el resultado
    plt.figure(figsize=(10,5))
    
    # Mostrar imagen original 1
    plt.subplot(1, 3, 1)
    plt.title('Sin traza')
    plt.imshow(cv2.cvtColor(img1, cv2.COLOR_BGR2RGB))

    # Mostrar imagen original 2
    plt.subplot(1, 3, 2)
    plt.title('Con traza')
    plt.imshow(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))

    # Mostrar imagen restada
    plt.subplot(1, 3, 3)
    plt.title('Imagen Restada')
    plt.imshow(cv2.cvtColor(img_resta, cv2.COLOR_BGR2RGB))
    
    plt.show()
    cv2.imwrite('resta.jpg', img_resta)
    print("Resta efectuada.")