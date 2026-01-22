1. Project Structure

node_ws/
├── src/
│   ├── topics_prac/
│   ├── services_prac/
│   ├── actions_prac/
│   └── test/
└── README.md

2. ⚙️ Requirements

Ubuntu 20.04 / 22.04
ROS2 (Foxy / Humble / Iron)
Python 3
colcon

3. BUilD WS

cd ~/node_ws
colcon build
source install/setup.bash

4. RUN THE NODES
   
a. TOPIC
ros2 run topics_prac publisher_node
ros2 run topics_prac subscriber_node

b. SERVICE
ros2 run services_prac service_server
ros2 run services_prac service_client

c. ACTION
ros2 run actions_prac action_server
ros2 run actions_prac action_client

