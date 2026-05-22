from djitellopy import Tello

TELLO_WIFI_SSID = "hello"
TELLO_WIFI_PASSWORD = "skibidifart"

drone = Tello()
drone.connect()
drone.connect_to_wifi(TELLO_WIFI_SSID, TELLO_WIFI_PASSWORD)

print("Sent Wi-Fi config to Tello EDU")