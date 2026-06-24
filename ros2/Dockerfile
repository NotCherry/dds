FROM ros:humble-ros-base

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-colcon-common-extensions \
    ros-humble-rmw-cyclonedds-cpp \
    ros-humble-ros2topic \
    ros-humble-rosidl-default-generators \
    ros-humble-rosidl-default-runtime \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ws

# Your demo message package
COPY interfaces /ws/src/dds_demo_msgs

# Unitree ROS2 message packages copied from unitree_ros2/cyclonedds_ws/src
COPY unitree/unitree_api /ws/src/unitree_api
COPY unitree/unitree_go  /ws/src/unitree_go
COPY unitree/unitree_hg  /ws/src/unitree_hg

RUN bash -lc "source /opt/ros/humble/setup.bash && colcon build"

COPY ros2/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc
RUN echo "source /ws/install/setup.bash" >> /root/.bashrc

CMD ["bash", "/entrypoint.sh"]