from pybricks.pupdevices import ColorSensor
from pybricks.tools import wait
from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction


def run(robot):
    print("=================L4======================")

    sensor = ColorSensor(Port.D)
    robot.settings(straight_speed=950, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)
    # robot.settings(straight_speed=300, straight_acceleration=200) #, turn_rate=45, turn_acceleration=90)
    wait(10) 
    # robot.settings(straight_speed=300, straight_acceleration=300)
    robot.straight(500)
    robot.turn(45)
    robot.straight(250)
    robot.turn(45)
    robot.straight(250)
    robot.turn(45)
    # ### to second black
    # robot.settings(80, 80) ## slow down
    robot.straight(20)
    wait(50)
    # wait(50)


    ## Leaf cutter frenzy
    WHITE_THRESHOLD = 22
    # print(sensor.reflection())
    robot.drive(100, 0)
    while sensor.reflection() < WHITE_THRESHOLD:
      # print("Reflection: ", sensor.reflection()) 
      wait(10)

    robot.stop()
    wait(10)
    robot.settings(80, 80)
    robot.straight(85)

    ## Window to the past
    robot.settings(straight_speed=400, straight_acceleration=400)

    robot.straight(-70)
    robot.turn(93)
    robot.straight(195)

    ####### Go back home       
    robot.settings(straight_speed=950, straight_acceleration=800)
    # robot.straight(-50)
    robot.turn(-20)
    # robot.settings(straight_speed= 600, straight_acceleration=550)
    robot.straight(250)
    robot.turn(30)
    robot.straight(440)


# left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
# right_motor = Motor(Port.B)

# robot = DriveBase(
#     left_motor,
#     right_motor,
#     wheel_diameter=56,
#     axle_track=97.5
# )   

# run(robot)