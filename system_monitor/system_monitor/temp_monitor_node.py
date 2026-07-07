import rclpy

from rclpy.node import Node



from std_msgs.msg import Float32



import psutil



class TempMonitorNode(Node):

    def __init__(self):

        super().__init__('temp_monitor_node')

        self.publisher_ = self.create_publisher(Float32,'mb_temperature', 10)

        timer_period = 1.0

        self.timer = self.create_timer(timer_period, self.timer_callback)



    def timer_callback(self):

        msg = Float32()
        temps = psutil.sensors_temperatures()
        temp_value = temps['acpitz'][0].current

        msg.data = temp_value

        self.publisher_.publish(msg)

        self.get_logger().info('Temperature of the mother board: "%f"'% msg.data)



def main(args=None):

    rclpy.init(args=args)

    temp_monitor = TempMonitorNode()

    rclpy.spin(temp_monitor)



    temp_monitor.destroy_node()

    rclpy.shutdown()



if __name__=='__main__':

    main()
