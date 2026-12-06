"""Message envelope and timestamp formatting"""
from datetime import datetime, timezone


#create timestamp
def timestamp():
    now = datetime.now(timezone.utc)
    timestamp = str(now.isoformat(timespec="milliseconds")+"Z")
    timestamp = timestamp[:-7]+"Z"
    return timestamp

def measurement_message_imu(device_id,sensor_id,boot_counter,timestamp,message_counter, acceleration, angular_velocity ):
    message = {
        "device_id": device_id,
        "sensor_id": sensor_id,
        "message_counter": message_counter,
        "boot_counter": boot_counter,
        "timestamp": timestamp,
        "measurement_type": "acceleration",
        "unit": "m/s^2",
        "value": acceleration,
        "angular_velocity": angular_velocity

    }
    return message

