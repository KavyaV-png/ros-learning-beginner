import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32

import psutil

class CPUMonitorNode(Node):
    def __init__(self):
        super().__init__('cpu_monitor_node')
        self.publisher_ = self.create_publisher(Float32,'cpu_usage', 10)
        timer_period = 1.0
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = Float32()
        msg.data = psutil.cpu_percent(interval=0)
        self.publisher_.publish(msg)
        self.get_logger().info('CPU usage: "%f"'% msg.data)

def main(args=None):
    rclpy.init(args=args)
    cpu_monitor = CPUMonitorNode()
    rclpy.spin(cpu_monitor)

    cpu_monitor.destroy_node()
    rclpy.shutdown()

if __name__=='__main__':
    main()