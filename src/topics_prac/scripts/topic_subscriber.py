#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class TopicSubscriber(Node):
    def __init__(self):
        super().__init__('topic_subscriber')
        self.sub = self.create_subscription(Int32, 'random_number', self.callback,10)

    def callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')

def main():
    rclpy.init()
    node = TopicSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()    
