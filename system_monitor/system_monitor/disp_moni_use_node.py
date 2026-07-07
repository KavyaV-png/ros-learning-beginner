import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import tkinter as tk
from tkinter import ttk
import threading

class DisplayUsageMonitor(Node):
    def __init__(self):
        super().__init__('display_monitor_usage')

        self.root = tk.Tk()
        self.root.title('Monitor Usage')
        self.root.geometry("700x100")
        
        style=ttk.Style()
        style.theme_use('default')
        style.configure("Treeview", 
            background="black", 
            foreground="white", 
            fieldbackground="black",
            rowheight=25)
        
        # Configure the headers of the Treeview table
        style.configure("Treeview.Heading", 
            background="#333333", # Dark grey header background
            foreground="white", 
            relief="flat")

        headers = ('Param','CPU usage', 'RAM usage', 'Motherboard Temperature')
        self.tree = ttk.Treeview(self.root, columns=headers, show='headings')

        for col in headers:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=120, anchor=tk.CENTER)
        self.row_id = self.tree.insert(parent="", index=tk.END, values=("Current status","0.0%", "0.0%", "0.0°C"))
        self.tree.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)
        
        self.cpu_data = 0.0
        self.ram_data = 0.0
        self.temp_data = 0.0


        
        self.subscription_cpu = self.create_subscription(Float32, 'cpu_usage', self.cpu_callback, 10)
        self.subscription_ram = self.create_subscription(Float32, 'ram_usage', self.ram_callback, 10)
        self.subscription_tmp = self.create_subscription(Float32, 'mb_temperature', self.temp_callback, 10)

    def cpu_callback(self, msg):
        self.cpu_data = msg.data
        self.log_combined_status()

    def ram_callback(self, msg):
        self.ram_data = msg.data
        self.log_combined_status()

    def temp_callback(self, msg):
        self.temp_data = msg.data
        self.log_combined_status()

    def log_combined_status(self):
        self.get_logger().info(
            f"System Status -> CPU: {self.cpu_data:.1f}%, RAM: {self.ram_data:.1f}%, Motherboard Temp: {self.temp_data:.1f}°C"
        )
        new_values = (' Current status',f"{self.cpu_data:.1f}%", f"{self.ram_data:.1f}%", f"{self.temp_data:.1f}°C")
        self.tree.item(self.row_id, values=new_values)
        
        

def main(args=None):
    rclpy.init(args=args)
    display_usage_monitor = DisplayUsageMonitor()
    ros_thread = threading.Thread(
        target=rclpy.spin,
        args=(display_usage_monitor,),
        daemon=True
    )
    ros_thread.start()
    display_usage_monitor.root.mainloop()
    display_usage_monitor.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()