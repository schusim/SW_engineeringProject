"""Tests message and timestamp format."""
from device_simulator.messages import measurement_message_imu, timestamp


def test_timestamp_format():
    ts = timestamp()
    assert list(ts)[-1]==("Z")
    assert len(ts) == 24  

def test_message_contains_given_values():
    acc = {"x": 0.12, "y": -0.08, "z": 9.81}
    gyro = {"x": 0.50, "y": -0.20, "z": 0.00}
    msg = measurement_message_imu(
        "esp32-01", "imu-01", 3, "2026-12-06T10:00:00.000Z", 7, acc, gyro
    )

    assert msg["device_id"] == "esp32-01"
    assert msg["sensor_id"] == "imu-01"
    assert msg["boot_counter"] == 3
    assert msg["message_counter"] == 7
    assert msg["timestamp"] == "2026-12-06T10:00:00.000Z"
    assert msg["value"] == acc
    assert msg["angular_velocity"] == gyro