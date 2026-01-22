#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool

class ServiceClient(Node):
    def __init__(self):
        super().__init__('service_client')
        self.client = self.create_client(SetBool, 'virtual_switch')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

        request = SetBool.Request()
        request.data = True   # change to False for OFF

        self.future = self.client.call_async(request)


def main():
    rclpy.init()
    node = ServiceClient()

    rclpy.spin_until_future_complete(node, node.future)

    response = node.future.result()
    node.get_logger().info(f"Response: {response.message}")

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
