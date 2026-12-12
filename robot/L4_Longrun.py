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
    robot.settings(straight_speed=275, straight_acceleration=175) #, turn_rate=45, turn_acceleration=90)
    wait(10)

    ###  drone survey
    robot.straight(740)
    wait(50)
    robot.settings(straight_speed=950, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)

    # robot.settings(straight_speed=900, straight_acceleration=400) #, turn_rate=45, turn_acceleration=90)   
    robot.straight(-400)
    wait(50)
    robot.turn(-45)
    wait(50)
    robot.straight(450)
    wait(50)
    robot.turn(45)
    wait(50)
    robot.straight(1320)
    wait(50)
    robot.turn(-45)
    wait(50)
    robot.straight(40)
    # robot.turn(-40)  #### 45
    # wait(50)
    # robot.straight(300)

    # ### position for first black
    # WHITE_THRESHOLD = 22
    # # print(sensor.reflection())
    # robot.drive(100, 0)
    # while sensor.reflection() < WHITE_THRESHOLD:
    #   #  print("Reflection: ", sensor.reflection())        
    #    wait(10)

    # ### to second black
    # robot.straight(210)
    # wait(50)
    # robot.turn(-10)
    # wait(50)

    # robot.straight(500)
    # wait(100)

    # ## Leaf cutter frenzy
    # WHITE_THRESHOLD = 22
    # print(sensor.reflection())
    # robot.drive(100, 0)
    # while sensor.reflection() < WHITE_THRESHOLD:
    #   print("Reflection: ", sensor.reflection()) 
    #   wait(10)

    # robot.stop()
    # wait(10)
    # robot.settings(80, 80)
    # robot.straight(95)


    # ## Window to the past
    # robot.settings(straight_speed=100, straight_acceleration=200)

    # robot.straight(-105)
    # robot.turn(97)
    # robot.straight(200)

    # ####### Go back home       
    # robot.settings(straight_speed=500, straight_acceleration=500)
    # robot.straight(-50)
    # robot.turn(-20)
    # robot.straight(200)
    # robot.turn(30)
    # robot.straight(440)


# left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
# right_motor = Motor(Port.B)

# robot = DriveBase(
#     left_motor,
#     right_motor,
#     wheel_diameter=56,
#     axle_track=97.5
# )   

# run(robot)