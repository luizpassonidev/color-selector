# Importacoes usadas para controlar o tempo e executar/visualizar a simulacao.
import time
import mujoco
import mujoco.viewer

# Descricao XML de uma cena simples com chao e um cubo vermelho suspenso.
XML = """
<mujoco>
  <worldbody>
    <light pos="0 0 2"/>
    <geom type="plane" size="1 1 0.1" rgba="0.8 0.8 0.8 1"/>
    <body pos="0.3 0 0.5">
      <freejoint/>
      <geom type="box" size="0.03 0.03 0.03" rgba="1 0 0 1"/>
    </body>
  </worldbody>
</mujoco>
"""

# Converte a descricao XML em modelo e cria os dados do estado inicial.
model = mujoco.MjModel.from_xml_string(XML)
data = mujoco.MjData(model)

# Abre o visualizador e simula enquanto a janela permanecer aberta.
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)  # Avanca a fisica em um passo de tempo.
        viewer.sync()                # Atualiza a imagem exibida na janela.
        time.sleep(model.opt.timestep)  # Mantem a execucao proxima do tempo real.
