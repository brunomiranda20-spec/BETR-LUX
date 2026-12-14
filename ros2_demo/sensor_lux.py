# -*- coding: utf-8 -*-
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class SensorLux(Node):
    def __init__(self):
        super().__init__('sensor_lux_simulado')
        self.publisher = self.create_publisher(
            Float32, '/betr_lux/iluminancia', 10
        )
        self.valor = 250.0
        self.timer = self.create_timer(2.0, self.publicar)

    def publicar(self):
        msg = Float32()
        msg.data = self.valor
        self.publisher.publish(msg)
        self.get_logger().info(f'Iluminancia publicada: {msg.data:.2f} lux')
        self.valor += 25.0
        if self.valor > 400:
            self.valor = 250.0

def main():
    rclpy.init()
    node = SensorLux()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
