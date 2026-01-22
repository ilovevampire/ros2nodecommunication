#!/usr/bin/env python3


import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
import random

class TopicPublisher(Node):
    def __init__(self):
        super().__init__('topic_publisher')
        self.pub = self.create_publisher(Int32, 'random_number', 10)
        self.timer = self.create_timer(2.0, self.publish_number)

    def publish_number(self):
        msg = Int32()
        msg.data = random.randint(0, 100)
        self.pub.publish(msg)
        self.get_logger().info(f'Punlished: {msg.data}')


def main():
    rclpy.init()
    node = TopicPublisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()    