from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import hub_menu
from pybricks.parameters import Port, Direction

import L1_FlipTheRock
import L2_Tangled
import L3_ExplodingSeeds
import L4_Longrun

try:
    print("==================L0=====================")

    left_motor = Motor(Port.F, Direction.COUNTERCLOCKWISE) 
    right_motor = Motor(Port.B)

    robot = DriveBase(
        left_motor,
        right_motor,
        wheel_diameter=56,
        axle_track=97.5
    )   
        
    choice = hub_menu("1", "2", "3", "4")
    if choice == "1":
        L1_FlipTheRock.run(robot)
    elif choice == "2":
        L2_Tangled.run(robot)
    elif choice == "3": 
        L3_ExplodingSeeds.run(robot)
    elif choice == "4":
        L4_Longrun.run(robot)

        

    print("=(Earth)==============================L1 Lagrange Point=======(Moon)=")

except Exception as e:
    print("!!! Error: ", e)
    raise
