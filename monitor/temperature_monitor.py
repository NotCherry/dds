import os
from collections import deque

import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from dds_demo_msgs.msg import Temperature


class TemperatureMonitor(Node):
    def __init__(self):
        super().__init__("temperature_monitor")

        self.warn_limit = float(os.getenv("TEMP_WARN_LIMIT", "28.0"))
        self.alarm_limit = float(os.getenv("TEMP_ALARM_LIMIT", "32.0"))

        self.samples = deque(maxlen=100)

        self.subscription = self.create_subscription(
            Temperature,
            "/factory/temperature",
            self.on_temperature,
            10,
        )

        self.alert_publisher = self.create_publisher(
            String,
            "/factory/temperature_alert",
            10,
        )

        self.status_timer = self.create_timer(5.0, self.print_status)

        self.get_logger().info("Temperature monitor started")
        self.get_logger().info(f"Warning limit: {self.warn_limit} C")
        self.get_logger().info(f"Alarm limit: {self.alarm_limit} C")
        self.get_logger().info("Listening on /factory/temperature")
        self.get_logger().info("Publishing alerts to /factory/temperature_alert")

    def on_temperature(self, msg: Temperature):
        temperature = float(msg.temperature_c)
        self.samples.append(temperature)

        level = "OK"

        if temperature >= self.alarm_limit:
            level = "ALARM"
        elif temperature >= self.warn_limit:
            level = "WARN"

        self.get_logger().info(
            f"temperature={temperature:.2f} C level={level}"
        )

        if level != "OK":
            alert = String()
            alert.data = (
                f"{level}: temperature={temperature:.2f} C, "
                f"warn_limit={self.warn_limit:.2f} C, "
                f"alarm_limit={self.alarm_limit:.2f} C"
            )
            self.alert_publisher.publish(alert)

    def print_status(self):
        if not self.samples:
            self.get_logger().info("No temperature samples received yet")
            return

        count = len(self.samples)
        current = self.samples[-1]
        average = sum(self.samples) / count
        minimum = min(self.samples)
        maximum = max(self.samples)

        self.get_logger().info(
            "stats: "
            f"count={count}, "
            f"current={current:.2f} C, "
            f"avg={average:.2f} C, "
            f"min={minimum:.2f} C, "
            f"max={maximum:.2f} C"
        )


def main():
    rclpy.init()

    node = TemperatureMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()