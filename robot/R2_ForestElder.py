from pybricks.pupdevices import Motor
from pybricks.parameters import Port
from pybricks.tools import wait

from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction

def run(robot):
    print("===================R2====================")
    ## Alignment with 3rd black line from right / 2nd from left
    ## see where the arm is laying 
    
    ## starting position K2
    front_arm = Motor(Port.A)
    front_arm.reset_angle(0)
    robot.settings(straight_speed=950, straight_acceleration=800) #, turn_rate=45, turn_acceleration=90)
    wait(10)

    # ## Forest elder
    robot.straight(470) # go in front
    robot.turn(30) # turn towards
    wait(10)
    front_arm.run_target(900,-150) # arm goes up fast
    wait(20)
    # robot.straight(20) # go a bit more ---- mission is done
    robot.turn(-30) # turn back
    wait(10)
    front_arm.run_target(950,-300) # move back up before coming home
    robot.straight(-500)  # come halfway back



# left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
# right_motor = Motor(Port.B)

# robot = DriveBase(
#     left_motor,
#     right_motor,
#     wheel_diameter=56,
#     axle_track=97.5
# )   

# run(robot)