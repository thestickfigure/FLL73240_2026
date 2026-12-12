from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port
from pybricks.tools import wait
from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction



def run(robot):
    print("================L2=======================")

    ### Starting point==dark black near L
    ### Arm position up
    arm = Motor(Port.A)
    sensor = ColorSensor(Port.D)
    robot.use_gyro(True)
    robot.settings(straight_speed=800, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)
    wait(10)

    ## moves straight and positions in front of tangled
    robot.straight(570)
    # wait(50)
    robot.turn(90)
    # wait(50)
    robot.straight(440)
    # wait(50)
    robot.turn(-90)
    # wait(50)

    ## finds the white marker
    WHITE_THRESHOLD = 22
    print(sensor.reflection())

    robot.drive(175, 0)
    while sensor.reflection() < WHITE_THRESHOLD:
        # print("Reflection: ", sensor.reflection())        
        wait(30)
    robot.stop()
    # wait(50)
    ### reached the white band

    ### arm now moves the tangled
    arm.reset_angle(0)
    robot.straight(-60) ## go back to position
    arm.run_target(800, 300) # go down
    # wait(50)
    robot.straight(60)
    arm.reset_angle(0)
    arm.run_target(120, -100) # go up
    # wait(50)
    robot.straight(-100)
    wait(100)
    arm.run_target(1000, -300) # go back
    robot.settings(straight_speed=950, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)

    # robot.straight(50)
    robot.turn(-90)
    robot.straight(410)
    robot.turn(-90)
    # arm.run_target(1000, -300) # go back
    robot.straight(500)


# left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
# right_motor = Motor(Port.B)

# robot = DriveBase(
#     left_motor,
#     right_motor,
#     wheel_diameter=56,
#     axle_track=97.5
# )   

# run(robot)
