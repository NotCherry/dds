#!/usr/bin/env bash
set -e

source /opt/ros/humble/setup.bash
source /ws/install/setup.bash

echo "ROS 2 observer container started"
echo "Message package dds_demo_msgs has been built"
echo ""
echo "Useful commands:"
echo "  ros2 interface show dds_demo_msgs/msg/Temperature"
echo "  ros2 topic list -t"
echo "  ros2 topic echo /factory/temperature dds_demo_msgs/msg/Temperature"
echo ""

sleep infinity