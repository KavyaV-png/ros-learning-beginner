import rclpy
from rclpy.node import Node 

from turtlesim.msg import Pose
from turtlesim.srv import Kill
from turtlesim.srv import Spawn
from geometry_msgs.msg import Twist

import math

class TurtleParameter(Node):
    def __init__(self):
        super().__init__('turtle_param')

        self.current_turtle = 'turtle1'

        self.publisher = self.create_publisher(Twist, f'/{self.current_turtle}/cmd_vel', 10)
        self.subscription = self.create_subscription(
            Pose,
            f'/{self.current_turtle}/pose',
            self.listener_callback,
            10
        )
        self.cli = self.create_client(Kill, '/kill')
        self.cli2 = self.create_client(Spawn, '/spawn')
        
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.initial = True
        self.left_the_start = False
        self.reached_initial = False
        self.position = [0.0,0.0, 0.0]
        self.initial_position = [0.0, 0.0, 0.0]
        
        self.turtle_initial = True

    def listener_callback(self, msg):
        self.position = [msg.x, msg.y, msg.theta]
        if self.initial == True:
            self.initial_position = self.position
            self.get_logger().info(f"Starting point locked at: {self.initial_position}")
            self.initial = False
            return

        d = math.sqrt((self.position[0] - self.initial_position [0])**2 + (self.position[1] - self.initial_position [1])**2)
        if not self.left_the_start:
        
            if (d > 2.0):
                self.left_the_start = True
                self.get_logger().info('Left the near point')
        
            
        else:
            if (d < 0.15):
                self.get_logger().info('Circle complete')
                self.reached_initial = True
            else:
                return
                

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 0.0
        msg.linear.y = 0.0
        msg.linear.z = 0.0

        msg.angular.x = 0.0
        msg.angular.y = 0.0
        msg.angular.z = 0.0

        if not self.reached_initial:
            
            if self.turtle_initial:
                msg.linear.x = 2.0
                msg.angular.z = 2.0
                self.publisher.publish(msg)
            else:
                msg.linear.x = 2.0
                msg.angular.z = -1.0
                self.publisher.publish(msg)
            
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.publisher.publish(msg)
            if self.turtle_initial:
                
                self.timer.cancel()
                self.kill_turtle('turtle1')
                self.spawn_turtle()
                
                
                self.current_turtle = 'turtle2'
                self.destroy_publisher(self.publisher)
                self.destroy_subscription(self.subscription)
                self.publisher = self.create_publisher(Twist, f'/{self.current_turtle}/cmd_vel', 10)
                self.subscription = self.create_subscription(Pose, f'/{self.current_turtle}/pose', self.listener_callback, 10)

                self.initial = True
                self.left_the_start = False
                self.reached_initial = False
                self.turtle_initial = False

                self.timer.reset()


            else:
                
                self.timer.destroy()
                self.kill_turtle('turtle2')
                return
                
                
            

        

    def kill_turtle(self, turtle):
        
        if not self.cli.wait_for_service(timeout_sec=0.1):
            self.get_logger().info('service not available, waiting again...')
            return
        req = Kill.Request()
        req.name = turtle
        self.get_logger().info(f"Sending request to kill {turtle}...")
        
        future = self.cli.call_async(req)
        if turtle == 'turtle1':
            future.add_done_callback(self.kill_turtle1_done_callback)

    def kill_turtle1_done_callback(self, future):
        try:
            future.result()
            self.get_logger().info("turtle1 killed successfully. Spawning turtle2...")
            self.spawn_turtle()
        except Exception as e:
            self.get_logger().error(f"Kill service call failed: {e}")
        

    def spawn_turtle(self):
        if not self.cli2.wait_for_service(timeout_sec=0.1):
            self.get_logger().info('service not available, waiting again')
            return
        req = Spawn.Request()
        req.x = self.initial_position[0]
        req.y = self.initial_position[1]
        req.theta = self.initial_position[2]
        req.name = 'turtle2'
        future = self.cli2.call_async(req)
        future.add_done_callback(self.spawn_turtle2_done_callback)

    def spawn_turtle2_done_callback(self, future):
        try:
            future.result()
            self.get_logger().info("turtle2 spawned successfully. Swapping topics and restarting...")
            
            # Now safe to configure topics!
            self.current_turtle = 'turtle2'
            self.destroy_publisher(self.publisher)
            self.destroy_subscription(self.subscription)
            
            self.publisher = self.create_publisher(Twist, f'/{self.current_turtle}/cmd_vel', 10)
            self.subscription = self.create_subscription(Pose, f'/{self.current_turtle}/pose', self.listener_callback, 10)

            # Reset state variables
            self.initial = True
            self.left_the_start = False
            self.reached_initial = False
            self.turtle_initial = False

            # Safely resume the timer
            self.timer.reset()
        except Exception as e:
            self.get_logger().error(f"Spawn service call failed: {e}")

def main(args=None):
    rclpy.init(args=args)
    turtle_parameter = TurtleParameter()
    rclpy.spin(turtle_parameter)
    turtle_parameter.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()