# Importacoes para salvar a imagem e montar a simulacao do arquivo mundo.py.
import cv2
import mujoco
from mundo import XML

# Cria o modelo MuJoCo e seus dados de estado inicial.
model = mujoco.MjModel.from_xml_string(XML)
data = mujoco.MjData(model)

# Avanca a simulacao 500 passos para os cubos cairem antes da captura.
for _ in range(500):
    mujoco.mj_step(model, data)

# Prepara uma imagem 640x480 e atualiza a cena pela camera chamada "topo".
renderer = mujoco.Renderer(model, height=480, width=640)
renderer.update_scene(data, camera="topo")

# Renderiza a cena e mostra informacoes sobre a imagem e seu pixel central.
imagem = renderer.render()
print("Formato da imagem:", imagem.shape)
print("Pixel do centro (R, G, B):", imagem[240, 320])

# Converte RGB para BGR, formato esperado pelo OpenCV, e salva o arquivo.
cv2.imwrite("camera.png", cv2.cvtColor(imagem, cv2.COLOR_RGB2BGR))
