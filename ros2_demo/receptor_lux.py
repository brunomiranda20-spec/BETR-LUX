# -*- coding: utf-8 -*-
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class ReceptorLux(Node):
    def __init__(self):
        super().__init__('receptor_lux_betr')
        self.subscription = self.create_subscription(
            Float32, '/betr_lux/iluminancia', self.receber, 10
        )

    def receber(self, msg):
        self.get_logger().info(f'BETR-LUX recebeu: {msg.data:.2f} lux')

def main():
    rclpy.init()
    node = ReceptorLux()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
