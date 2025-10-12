# 机器人应用工作区 (`robot_app_ws`)

这里是机器人“智慧”的诞生地！本工作区用于开发所有实现机器人具体功能的上层应用程序。它的核心理念是 **“从算法到应用，让机器人动起来、思考起来”**。

## 职责

所有不直接与硬件交互、实现机器人高级功能的包都应放在这里。这包括但不限于：

*   SLAM 与建图算法
*   路径规划与导航
*   计算机视觉（物体识别、跟踪等）
*   语音交互
*   任务调度与状态机
*   用户图形界面 (GUI)

**注意：** 本工作区 **不应** 包含任何硬件驱动或核心系统服务。

## 工作流程：如何创建一个新的应用程序

假设你要创建一个新的 Python 应用，名为 `my_path_planner`。

#### 第 1 步：创建功能包骨架

使用 ROS 2 命令行工具可以快速生成标准的功能包结构。

```bash
# 进入本工作区的 src 目录
cd ~/robot_app_ws/src

# 创建一个名为 my_path_planner 的 Python 包，并指定一个节点名
ros2 pkg create --build-type ament_python --node-name planner_node my_path_planner
```
> 对于 C++ 包, 使用 `--build-type ament_cmake`。

#### 第 2 步：编写你的代码

*   你的代码文件位于 `my_path_planner/my_path_planner/planner_node.py`。
*   打开并编辑它，实现你的应用逻辑。

#### 第 3 步：添加依赖项

编辑 `my_path_planner/package.xml` 文件，在 `<depend>` 标签中添加你的包所依赖的其他 ROS 包（例如 `rclpy`, `nav_msgs`）。

#### 第 4 步：编译与运行

1.  **编译工作区：**
    ```bash
    cd ~/robot_app_ws
    colcon build --symlink-install
    ```
2.  **加载所有环境并运行：**
    这是一个开发流程，所以我们手动启动它。请遵循 `robot_core_ws/README.md` 中 **“方法 B: 手动启动节点进行开发与调试”** 的指南。
    ```bash
    # 在新终端中，加载所有环境
    source /opt/ros/jazzy/setup.bash
    source ~/robot_core_ws/install/setup.bash || true
    source ~/robot_driver_ws/install/setup.bash || true
    source ~/robot_app_ws/install/setup.bash || true

    # 运行你的新节点
    ros2 run my_path_planner planner_node
    ```

## 重要约定

1.  **开发 > 部署:** 应用开发阶段，**务必使用手动启动** (`ros2 run` 或 `ros2 launch`) 的方式。这能让你直接在终端看到日志，便于快速调试。

2.  **依赖所有工作区:** 你的应用程序很可能会依赖于 `core` 和 `driver` 工作区提供的服务和话题。因此，在运行应用前，**必须确保已加载所有工作区的 `setup.bash` 文件**，如上所示。

3.  **最终部署:** 只有当一个应用被证明是高度稳定且需要随机器人一同启动时，才可以考虑将其注册为系统服务。届时，请参考 `robot_core_ws` 中的模板和指南。