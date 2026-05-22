from djitellopy import TelloSwarm
import time

DRONE_IPS = [
    "10.142.100.47",
    "10.142.100.214",
]

swarm = TelloSwarm.fromIps(DRONE_IPS)

try:
    swarm.connect()

    # Check battery before flying
    swarm.parallel(lambda i, tello: print(f"Drone {i} battery: {tello.get_battery()}%"))

    # Start both drones
    swarm.takeoff()

    # Move both up
    swarm.move_up(50)

    # Move them differently
    swarm.parallel(lambda i, tello: tello.move_left(50) if i == 0 else tello.move_right(50))

    time.sleep(2)

    # Bring them back
    swarm.parallel(lambda i, tello: tello.move_right(50) if i == 0 else tello.move_left(50))

    # Land both
    swarm.land()

except Exception as e:
    print("Error:", e)
    swarm.land()