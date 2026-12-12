from pybricks.pupdevices import Motor
from pybricks.parameters import Port
from pybricks.tools import wait
from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction



def run(robot):
    print("===================L3====================")
   
    ## Starting point==dark black near L
    ### arm verical up

    ## settings
    arm = Motor(Port.A)
    robot.use_gyro(True)
    arm.reset_angle(0)
    robot.settings(straight_speed=400, straight_acceleration=400) #, turn_rate=45, turn_acceleration=90)

    robot.straight(100)
    wait(50)
    robot.turn(45) # face 
    wait(50)

    arm.run_target(800,330) # bring arm down
    wait(50)
    robot.straight(280) # go forward
    wait(50)
    arm.run_target(500, 250) # make arm go up
    wait(100)
    robot.settings(straight_speed=950, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)
    robot.straight(-350)
    arm.run_target(500, 0)



# left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
# right_motor = Motor(Port.B)

# robot = DriveBase(
#     left_motor,
#     right_motor,
#     wheel_diameter=56,
#     axle_track=97.5
# )   

# run(robot)
