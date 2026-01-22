#!/usr/bin/env python3

import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from actions_prac.action import Move

class ActionServerNode(Node):
    def __init__(self):
        super().__init__('action_server')
        self.server = ActionServer(self, Move, 'move_robot', self.execute)

    def execute(self, goal_handle):
        self.get_logger().info(f"Moving robot for {goal_handle.request.distance} meters")

        feedback = Move.Feedback()

        for i in range(1, 11):
            feedback.percent_done = i * 10.0
            goal_handle.publish_feedback(feedback)
            time.sleep(1)

        goal_handle.succeed()

        result = Move.Result()
        result.success = True
        return result


def main():
    rclpy.init()
    node = ActionServerNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
