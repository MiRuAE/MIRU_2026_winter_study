import rclpy
from rclpy.node import Node
import numpy as np

from sensor_msgs.msg import LaserScan
from ackermann_msgs.msg import AckermannDriveStamped


class WallFollow(Node):
    def __init__(self):
        super().__init__('wall_follow_node')

        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.drive_pub = self.create_publisher(
            AckermannDriveStamped,
            '/drive',
            10
        )

        # PID gains (start conservative)
        self.kp = 1.0
        self.kd = 0.1
        self.ki = 0.0

        self.integral = 0.0
        self.prev_error = 0.0
        self.prev_time = self.get_clock().now()

        self.desired_distance = 1.0
        self.lookahead = 0.8
        self.theta = np.deg2rad(45.0)

        self.get_logger().info("Wall Follow Node Initialized")

    def get_range(self, scan, angle):
        idx = int((angle - scan.angle_min) / scan.angle_increment)
        idx = np.clip(idx, 0, len(scan.ranges) - 1)

        r = scan.ranges[idx]
        if np.isinf(r) or np.isnan(r):
            return 10.0
        return r

    def get_error(self, scan):
        b_angle = np.deg2rad(90.0)
        a_angle = b_angle - self.theta

        a = self.get_range(scan, a_angle)
        b = self.get_range(scan, b_angle)

        alpha = np.arctan2(
            a * np.cos(self.theta) - b,
            a * np.sin(self.theta)
        )

        Dt = b * np.cos(alpha)
        Dt1 = Dt + self.lookahead * np.sin(alpha)

        return self.desired_distance - Dt1

    def pid_control(self, error, speed):
        now = self.get_clock().now()
        dt = (now - self.prev_time).nanoseconds * 1e-9
        self.prev_time = now

        if dt <= 0.0:
            return

        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error

        angle = (
            self.kp * error +
            self.ki * self.integral +
            self.kd * derivative
        )

        angle = np.clip(angle, -0.418, 0.418)

        msg = AckermannDriveStamped()
        msg.drive.steering_angle = angle
        msg.drive.speed = speed

        self.drive_pub.publish(msg)

    def scan_callback(self, scan):
        error = self.get_error(scan)

        abs_err = abs(error)
        if abs_err < 0.1:
            speed = 1.5
        elif abs_err < 0.3:
            speed = 1.0
        else:
            speed = 0.5

        self.pid_control(error, speed)


def main(args=None):
    rclpy.init(args=args)
    node = WallFollow()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
