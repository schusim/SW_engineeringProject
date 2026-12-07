"""Main program reads settings.py and creates the device with an imu sensor"""
from device_simulator.device import Device

def main():
    device = Device()
    try:
        device.run()
    except KeyboardInterrupt:
        print("Stopping simulator...")
    finally:
        device.client.stop()


if __name__ == "__main__":
    main()
