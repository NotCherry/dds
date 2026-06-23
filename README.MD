# Emulation of Unitree G1 robot env for Ros 2 development

```
podman compose up --build

source /ws/install/setup.bash
source /opt/ros/humble/setup.bash

ros2 topic echo /factory/temperature
## and now data is printing
```