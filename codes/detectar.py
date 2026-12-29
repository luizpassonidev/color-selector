import cv2
import numpy as np

imagem = cv2.imread("camera.png")
hsv = cv2.cvtColor(imagem, cv2.COLOR_BGR2HSV)

# (mínimo, máximo) de H, S e V para cada cor
cores = {
    "vermelho": [((0, 100, 50), (10, 255, 255)), ((170, 100, 50), (179, 255, 255))],
    "verde":    [((35, 100, 50), (85, 255, 255))],
    "azul":     [((100, 100, 50), (130, 255, 255))],
}

for nome, faixas in cores.items():
    mascara = np.zeros(hsv.shape[:2], np.uint8)
    for minimo, maximo in faixas:
        mascara |= cv2.inRange(hsv, np.array(minimo), np.array(maximo))

    m = cv2.moments(mascara, binaryImage=True)
    if m["m00"] == 0:
        print(nome, "não encontrado")
        continue

    x = int(m["m10"] / m["m00"])      # centro na horizontal
    y = int(m["m01"] / m["m00"])      # centro na vertical
    print(f"{nome}: pixel ({x}, {y})")
    cv2.circle(imagem, (x, y), 5, (255, 255, 255), -1)

cv2.imwrite("detectado.png", imagem)