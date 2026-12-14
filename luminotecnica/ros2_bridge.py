# -*- coding: utf-8 -*-
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class ReceptorLux(Node):
    def __init__(self):
        super().__init__("betr_lux_bridge")
        self.valores = []

        self.subscription = self.create_subscription(
            Float32,
            "/betr_lux/iluminancia",
            self.receber,
            10
        )

    def receber(self, msg):
        self.valores.append(float(msg.data))
        self.get_logger().info(
            f"Medicao recebida: {msg.data:.2f} lux"
        )


def coletar_medicoes(quantidade):
    rclpy.init()
    node = ReceptorLux()

    try:
        print(f"\nAguardando {quantidade} medicoes do sensor ROS 2...")

        while len(node.valores) < quantidade:
            rclpy.spin_once(node, timeout_sec=1.0)

        return node.valores[:quantidade]

    finally:
        node.destroy_node()
        rclpy.shutdown()
