## Features

    State tracking: Tracks when a turtle leaves its starting boundary and completes a full loop.

    Dynamic Lifecycle Management: Utilizing ROS 2 asynchronous client service calls (/kill and /spawn) to dynamically manage simulator entities.

    Topic Hot-Swapping: Dynamically destroys and recreates publishers (cmd_vel) and subscriptions (pose) at runtime to shift control between nodes without crashing.

## Node Architecture
### Subscribed Topics

    /{turtle_name}/pose (turtlesim/msg/Pose): Monitors real-time coordinates (x,y,θ) to track loop completion.

### Published Topics

    /{turtle_name}/cmd_vel (geometry_msgs/msg/Twist): Sends linear and angular velocity commands to drive the turtle.

### Service Clients Used

    /kill (turtlesim/srv/Kill): Destroys the current turtle entity upon loop completion.

    /spawn (turtlesim/srv/Spawn): Dynamically generates a new turtle entity at the cached initial coordinates.

## Logic Workflow

[Start] -> Lock initial position of turtle1
           ↓
    Drive turtle1 in a circle (linear.x = 2.0, angular.z = 2.0)
           ↓
    Has turtle1 left starting boundary? (Distance > 2.0m) -> Yes
           ↓
    Has turtle1 returned to start? (Distance < 0.15m) -> Yes
           ↓
    Stop turtle1 -> Cancel Timer -> Call /kill service
           ↓
    Callback: Call /spawn service for turtle2 at starting coordinates
           ↓
    Callback: Destroy old Pub/Sub -> Create new Pub/Sub for turtle2
           ↓
    Reset Timer -> Drive turtle2 in reverse circle (angular.z = -1.0)
           ↓
    Loop complete -> Kill turtle2 -> Shutdown node

## Installation & Setup
### Prerequisites

Ensure you have ROS 2 (Humble, Iron, or Jazzy) installed along with the standard turtlesim packages.
### Build the Package

Navigate to your ROS 2 workspace root directory and build the package:
Bash

cd ~/project_ws
colcon build --packages-select turtle_two_circle
source install/setup.bash

## How to Run

    Launch the Turtlesim Simulator:
    Open a new terminal and spin up the simulation node:
    Bash

    ros2 run turtlesim turtlesim_node

    Execute the Automation Node:
    Open a second terminal, source your workspace, and launch the script:
    Bash

    cd ~/project_ws
    source install/setup.bash
    ros2 run turtle_two_circle turtle_velocity_position

    (Note: Adjust the executable name turtle_velocity_position if your entry point configured in setup.py differs).
