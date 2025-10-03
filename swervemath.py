import math
from dataclasses import dataclass, field
from typing import List

@dataclass
class MultiArrayDimension:
    label: str = ""
    size: int = 0        # length of this dimension
    stride: int = 0      # stride (in elements), per ROS spec

@dataclass
class MultiArrayLayout:
    dim: List[MultiArrayDimension] = field(default_factory=list)
    data_offset: int = 0

@dataclass
class Float32MultiArray:
    layout: MultiArrayLayout = field(default_factory=MultiArrayLayout)
    data: List[float] = field(default_factory=list)  # flat, row-major

class Vector3:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vector3(x={self.x}, y={self.y}, z={self.z})"

class Twist:
    def __init__(self, linear=None, angular=None):
        self.linear = linear if linear is not None else Vector3()
        self.angular = angular if angular is not None else Vector3()

    def __repr__(self):
        return f"Twist(linear={self.linear}, angular={self.angular})"


global x_offset, RADIUS
x_offset, WHEEL_RADIUS = 1.0, 4.72

def swerve_math(twist_message: Twist) -> Float32MultiArray:

    linear_x = twist_message.linear.x
    linear_y = twist_message.linear.y
    angular = twist_message.angular.z

    a =  linear_x - angular * x_offset / 2 #this is assuming a square chassis for x offset
    b =  linear_x + angular * x_offset / 2 #if width != length, add a y constant
    c =  linear_y - angular * x_offset / 2 #if CoM != physical center, add two constants for distance for each wheel
    d =  linear_y + angular * x_offset / 2

    front_left_velocity = (math.sqrt( pow( b , 2) + pow ( d , 2) ) )*(1/(WHEEL_RADIUS*math.pi))
    front_right_velocity = (math.sqrt( pow( b , 2) + pow( c , 2 ) ) )*(1/(WHEEL_RADIUS*math.pi))
    rear_left_velocity = (math.sqrt( pow( a , 2 ) + pow( d , 2) ) )*(1/(WHEEL_RADIUS*math.pi))
    rear_right_velocity = (math.sqrt( pow( a, 2 ) + pow( c , 2) ) )*(1/(WHEEL_RADIUS*math.pi))

    front_left_position = math.atan2(b,d)
    front_right_position = math.atan2(b,c)
    rear_left_position = math.atan2(a,d)
    rear_right_position = math.atan2(a,c)

    msg = Float32MultiArray()
    msg.layout = MultiArrayLayout(
        dim=[
            MultiArrayDimension(label="motor", size=4, stride=8),
            MultiArrayDimension(label="field", size=2, stride=2),
        ],
        data_offset=0
    )

    msg.data = [front_left_velocity,front_left_position,
                 front_right_velocity,front_right_position,
                 rear_left_velocity,rear_left_position,
                rear_right_velocity,rear_right_position]

    return msg






