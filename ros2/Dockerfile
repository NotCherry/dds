FROM ros:humble-ros-base

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-colcon-common-extensions \
    ros-humble-rmw-cyclonedds-cpp \
    ros-humble-ros2topic \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ws

COPY interfaces /ws/src/dds_demo_msgs

RUN bash -lc "source /opt/ros/humble/setup.bash && colcon build --packages-select dds_demo_msgs"

COPY ros2/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

CMD ["bash", "/entrypoint.sh"]