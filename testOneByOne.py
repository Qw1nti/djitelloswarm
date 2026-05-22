from djitellopy import Tello

IPS = [
    "10.142.100.47",
    "10.142.100.214",
]

for ip in IPS:
    print("=" * 40)
    print(f"Testing {ip}")

    tello = Tello(host=ip)

    try:
        tello.connect()
        battery = tello.get_battery()
        print(f"SUCCESS: {ip} battery is {battery}%")
    except Exception as e:
        print(f"FAILED: {ip}")
        print(e)