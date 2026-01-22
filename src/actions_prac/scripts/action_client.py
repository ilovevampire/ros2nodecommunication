#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from actions_prac.action import Move

class ActionClientNode(Node):
    def __init__(self):
        super().__init__('action_client')
        self.client = ActionClient(self, Move, 'move_robot')

        self.client.wait_for_server()

        goal = Move.Goal()
        goal.distance = 5.0

        self.send_goal(goal)

    def send_goal(self, goal):
        self.get_logger().info("Sending goal...")
        self.future = self.client.send_goal_async(goal, feedback_callback=self.feedback_callback)
        self.future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            return

        self.get_logger().info("Goal accepted")
        self.result_future = goal_handle.get_result_async()
        self.result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f"Progress: {feedback.percent_done}%")

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f"Result: success = {result.success}")
        rclpy.shutdown()


def main():
    rclpy.init()
    node = ActionClientNode()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
