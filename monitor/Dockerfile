FROM ros:humble-ros-base

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-colcon-common-extensions \
    ros-humble-rmw-cyclonedds-cpp \
    ros-humble-ros2topic \
    ros-humble-rosidl-default-generators \
    ros-humble-rosidl-default-runtime \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ws

COPY interfaces /ws/src/dds_demo_msgs

COPY unitree/unitree_api /ws/src/unitree_api
COPY unitree/unitree_go  /ws/src/unitree_go
COPY unitree/unitree_hg  /ws/src/unitree_hg

RUN bash -lc "source /opt/ros/humble/setup.bash && colcon build"

COPY monitor/temperature_monitor.py /app/temperature_monitor.py

RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc
RUN echo "source /ws/install/setup.bash" >> /root/.bashrc

CMD ["bash", "-lc", "source /opt/ros/humble/setup.bash && source /ws/install/setup.bash && python3 /app/temperature_monitor.py"]