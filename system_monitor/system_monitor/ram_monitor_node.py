import rclpy

from rclpy.node import Node



from std_msgs.msg import Float32



import psutil



class RAMMonitorNode(Node):

    def __init__(self):

        super().__init__('ram_monitor_node')

        self.publisher_ = self.create_publisher(Float32,'ram_usage', 10)

        timer_period = 1.0

        self.timer = self.create_timer(timer_period, self.timer_callback)



    def timer_callback(self):

        msg = Float32()

        msg.data = psutil.virtual_memory().percent

        self.publisher_.publish(msg)

        self.get_logger().info('RAM usage: "%f"'% msg.data)



def main(args=None):

    rclpy.init(args=args)

    ram_monitor = RAMMonitorNode()

    rclpy.spin(ram_monitor)



    ram_monitor.destroy_node()

    rclpy.shutdown()



if __name__=='__main__':

    main()
