from djitellopy import TelloSwarm

DRONE_IPS = [
    "10.142.100.47",
    "10.142.100.214",
]

swarm = TelloSwarm.fromIps(DRONE_IPS)
swarm.connect()

swarm.parallel(lambda i, t: print(f"Drone {i} battery: {t.get_battery()}%"))