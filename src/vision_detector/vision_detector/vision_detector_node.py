# 导入必要的模块
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image  # 订阅的消息类型
from vision_msgs.msg import Detection2DArray  # 发布的消息类型

# [关键] 导入QoS相关的类
from rclpy.qos import QoSProfile, QoSHistoryPolicy

class VisionDetectorNode(Node):
    def __init__(self):
        super().__init__('vision_detector_node')

        # 1. 定义我们需要的QoS配置
        # 创建一个QoSProfile对象
        qos_profile = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=1
        )

        # 2. 创建发布者 (和之前一样)
        self.detection_publisher = self.create_publisher(
            Detection2DArray, 
            '/vision/detections', 
            10)

        # 3. 创建订阅者时，将qos_profile作为参数传入
        self.image_subscription = self.create_subscription(
            Image,
            '/image_raw',
            self.image_callback,
            qos_profile  # <--- 在这里应用QoS配置！
        )

    def image_callback(self, msg: Image):
        # 打印日志，确认收到了带有特定时间戳的图像
        self.get_logger().info(f'Received image with timestamp: {msg.header.stamp.sec}.{msg.header.stamp.nanosec}')

        # 创建一个空的Detection2DArray消息
        detection_msg = Detection2DArray()

        # [黄金法则] 继承时间戳
        detection_msg.header = msg.header

        # 发布空消息
        self.detection_publisher.publish(detection_msg)

def main(args=None):
    rclpy.init(args=args)
    vision_detector_node = VisionDetectorNode()
    
    print('Vision detector node has started, waiting for images...')

    try:
        # spin会阻塞在这里，直到节点被外部关闭（如Ctrl+C）
        rclpy.spin(vision_detector_node)
    except KeyboardInterrupt:
        # 当Ctrl+C被按下时，spin会抛出KeyboardInterrupt异常
        # 我们在这里捕获它，可以打印一条友好的提示信息
        print('Node stopped cleanly by user.')
    finally:
        # 无论spin是正常退出还是因异常退出，最终都会执行这里
        # 销毁节点，释放资源
        vision_detector_node.destroy_node()
        # 关闭ROS2客户端库
        # 将其放在finally中确保即使发生其他错误也能尝试关闭
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()
