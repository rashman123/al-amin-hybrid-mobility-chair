import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class ChairController(Node):

    def __init__(self):
        super().__init__('chair_controller')

        self.cmd_vel_publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.get_logger().info(
            'Al-Amin Chair Controller started.'
        )


def main(args=None):
    rclpy.init(args=args)

    node = ChairController()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
