#!/usr/bin/env python3
import json
import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge

import cv2
from ultralytics import YOLO


class ObjectYoloNode(Node):
    def __init__(self):
        super().__init__('object_yolo_node')
        self.declare_parameter('image_topic', '/image_raw')
        self.declare_parameter('model', 'yolov8n.pt')
        self.declare_parameter('conf', 0.35)

        image_topic = self.get_parameter('image_topic').value
        model_path = self.get_parameter('model').value
        self.conf = float(self.get_parameter('conf').value)

        self.bridge = CvBridge()
        self.model = YOLO(model_path)

        self.sub = self.create_subscription(Image, image_topic, self.cb, 10)
        self.pub_debug = self.create_publisher(Image, '/vision/objects_debug', 10)
        self.pub_json = self.create_publisher(String, '/vision/objects_json', 10)

        self.get_logger().info(f'YOLO | model: {model_path} | topic: {image_topic} | conf: {self.conf}')

    def cb(self, msg: Image):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model.predict(source=frame, conf=self.conf, verbose=False)[0]

        detections = []
        if results.boxes is not None:
            names = results.names
            for b in results.boxes:
                x1, y1, x2, y2 = b.xyxy[0].tolist()
                cls = int(b.cls[0].item())
                conf = float(b.conf[0].item())
                label = names.get(cls, str(cls))

                detections.append({"label": label, "conf": conf, "bbox_xyxy": [x1, y1, x2, y2]})

                cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                cv2.putText(frame, f'{label} {conf:.2f}', (int(x1), max(0, int(y1)-10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        out = String()
        out.data = json.dumps({"detections": detections})
        self.pub_json.publish(out)

        dbg = self.bridge.cv2_to_imgmsg(frame, 'bgr8')
        dbg.header = msg.header
        self.pub_debug.publish(dbg)


def main():
    rclpy.init()
    node = ObjectYoloNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
