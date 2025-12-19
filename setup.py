from setuptools import setup
import os
from glob import glob

package_name = 'vision_yolo_face'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        # Necessário para o ROS 2 encontrar o pacote
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # (opcional) se depois quiser adicionar launch files
        # (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Valeria',
    maintainer_email='valeria@example.com',
    description='Pacote de visão com detecção de rosto (OpenCV) e objetos (YOLO) usando webcam',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Detecção de rosto
            'face_node = vision_yolo_face.face_node:main',
            # Detecção de objetos com YOLO
            'object_yolo_node = vision_yolo_face.object_yolo_node:main',
        ],
    },
)

