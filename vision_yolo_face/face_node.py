#!/usr/bin/env python3
import json
import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2


class FaceNode(Node):
    def __init__(self):
        super().__init__('face_node')
        self.declare_parameter('image_topic', '/image_raw')
        self.declare_parameter('scaleFactor', 1.1)
        self.declare_parameter('minNeighbors', 5)

        image_topic = self.get_parameter('image_topic').value
        self.scaleFactor = float(self.get_parameter('scaleFactor').value)
        self.minNeighbors = int(self.get_parameter('minNeighbors').value)

        self.bridge = CvBridge()
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

        self.sub = self.create_subscription(Image, image_topic, self.cb, 10)
        self.pub_debug = self.create_publisher(Image, '/vision/faces_debug', 10)
        self.pub_json = self.create_publisher(String, '/vision/faces_json', 10)

        self.get_logger().info(f'Face detector (Haar) | topic: {image_topic}')

    def cb(self, msg: Image):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=self.scaleFactor,
            minNeighbors=self.minNeighbors,
            minSize=(60, 60)
        )

        dets = []
        for (x, y, w, h) in faces:
            dets.append({"bbox_xywh": [int(x), int(y), int(w), int(h)]})
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        out = String()
        out.data = json.dumps({"faces": dets})
        self.pub_json.publish(out)

        dbg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
        dbg.header = msg.header
        self.pub_debug.publish(dbg)


def main():
    rclpy.init()
    node = FaceNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
