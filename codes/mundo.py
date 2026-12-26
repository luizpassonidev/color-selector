# Descricao XML do mundo: define a cena que sera carregada pelo MuJoCo.
XML = """
<mujoco>
  <worldbody>
    <!-- Iluminacao da cena e camera usada para observar os objetos. -->
    <light pos="0 0 2"/>
    <camera name="topo" pos="0.3 0 0.8"/>

    <!-- Chao plano cinza que recebe os cubos. -->
    <geom type="plane" size="1 1 0.1" rgba="0.8 0.8 0.8 1"/>

    <!-- Cubo vermelho: posicao inicial, movimento livre e geometria. -->
    <body pos="0.15 0 0.1">
      <freejoint/>
      <geom type="box" size="0.03 0.03 0.03" rgba="1 0 0 1"/>
    </body>

    <!-- Cubo verde com movimento livre. -->
    <body pos="0.30 0 0.1">
      <freejoint/>
      <geom type="box" size="0.03 0.03 0.03" rgba="0 1 0 1"/>
    </body>

    <!-- Cubo azul com movimento livre. -->
    <body pos="0.45 0 0.1">
      <freejoint/>
      <geom type="box" size="0.03 0.03 0.03" rgba="0 0 1 1"/>
    </body>
  </worldbody>
</mujoco>
"""
