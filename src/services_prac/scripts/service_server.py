#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool

class ServiceServer(Node):
    def __init__(self):
        super().__init__('service_server')
        self.srv = self.create_service(SetBool, 'virtual_switch', self.callback)
    
    def callback(self, request, response):
        if request.data:
            response.message = "Witch is ON"
        else:
            response.message = "Swith is OFF"
        response.success =True

        self.get_logger().info(response.message)

        return response

def main():
    rclpy.init()
    node = ServiceServer()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()    