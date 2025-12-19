# vision_yolo_face

## Visão Computacional para Robôs Móveis em ROS 2  
**Detecção de Rostos e Objetos com Webcam e YOLO**

---

## 1. Introdução

Este pacote implementa um **sistema de visão computacional** para robôs móveis utilizando **ROS 2 (Humble)**, com foco em **interação humano–robô** e **percepção de objetos** em ambientes internos.

O sistema combina:
- **Detecção de rostos** baseada em OpenCV (Haar Cascades)
- **Detecção de objetos** utilizando **YOLOv8 (Ultralytics)**
- Aquisição de imagens a partir de **webcam USB**
- Visualização e depuração via **rqt_image_view**

O pacote foi desenvolvido com foco em **modularidade**, **baixo custo computacional** e **integração direta com sistemas robóticos reais**, como bases móveis e manipuladores.

---

## 2. Objetivos

- Implementar um pipeline de visão computacional em ROS 2
- Detectar rostos humanos para interação HRI
- Detectar objetos do cotidiano (ex.: garrafa, pessoa, celular)
- Publicar resultados em tópicos ROS padronizados
- Permitir fácil integração com módulos de navegação e controle

---

## 3. Arquitetura do Sistema
Webcam
↓
v4l2_camera
↓
/image_raw
↓
+-----------------------+
| vision_yolo_face |
| |
| face_node → /vision/faces_debug
| → /vision/faces_json
| |
| object_yolo_node → /vision/objects_debug
| → /vision/objects_json
+-----------------------+
↓
rqt_image_view / outros nós do robô



---

## 4. Tecnologias Utilizadas

- **ROS 2 Humble Hawksbill**
- **Python 3.10**
- **OpenCV**
- **cv_bridge**
- **YOLOv8 (Ultralytics)**
- **NumPy (< 2.0)**  
- **Ubuntu 22.04**

---

## 5. Estrutura do Pacote

vision_yolo_face/
├── package.xml
├── setup.py
├── setup.cfg
├── resource/
├── test/
└── vision_yolo_face/
├── init.py
├── face_node.py
└── object_yolo_node.py


---

## 6. Tópicos ROS

### Entrada
- `/image_raw`  
  Imagem RGB proveniente da webcam

### Saída – Detecção de Rostos
- `/vision/faces_debug` (`sensor_msgs/Image`)  
  Imagem com retângulos sobre os rostos detectados
- `/vision/faces_json` (`std_msgs/String`)  
  Informações dos rostos detectados em formato JSON

### Saída – Detecção de Objetos
- `/vision/objects_debug` (`sensor_msgs/Image`)  
  Imagem com bounding boxes e rótulos YOLO
- `/vision/objects_json` (`std_msgs/String`)  
  Lista de objetos detectados com classe, confiança e bounding box

---

## 7. Instalação

### Dependências ROS
```bash
sudo apt update
sudo apt install ros-humble-v4l2-camera \
                 ros-humble-cv-bridge \
                 ros-humble-rqt-image-view
Dependências Python
pip install "numpy<2"
pip install opencv-python


⚠️ O YOLO deve ser instalado em ambiente virtual (venv) para evitar conflitos com o ROS.

8. Compilação do Pacote
cd ~/ros2_ws
colcon build --packages-select vision_yolo_face
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash

9. Execução
Terminal 1 – Webcam
ros2 run v4l2_camera v4l2_camera_node --ros-args \
  -p video_device:=/dev/video0 \
  -p image_size:="[640,480]" \
  -p time_per_frame:="[1,30]" \
  -p pixel_format:=YUYV

Terminal 2 – Visualização
ros2 run rqt_image_view rqt_image_view

Terminal 3 – Detecção de Rostos
ros2 run vision_yolo_face face_node --ros-args \
  -p image_topic:=/image_raw

Terminal 4 – Detecção de Objetos (YOLO)
ros2 run vision_yolo_face object_yolo_node --ros-args \
  -p image_topic:=/image_raw \
  -p conf:=0.35

10. Aplicações

Interação humano–robô (detecção de pessoas)

Busca e reconhecimento de objetos

Projetos acadêmicos em robótica e IA

Competições como RoboCup

Integração com navegação (Nav2) e manipulação robótica

11. Trabalhos Futuros

Reconhecimento facial por identidade

Integração com câmeras RGB-D (Intel RealSense)

Publicação de poses 3D dos objetos

Comando de voz (ex.: “buscar a garrafa azul”)

Integração com Behavior Trees e Nav2

12. Autoria

Valéria Kiohara
Projeto acadêmico em Robótica e Visão Computacional
Universidade Paulista (UNIP)



