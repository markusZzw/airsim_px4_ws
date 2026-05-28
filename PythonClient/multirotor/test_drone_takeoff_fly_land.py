#!/usr/bin/env python3
"""Simple AirSim drone smoke test: connect, take off, fly a box, and land."""

import time

import airsim


VEHICLE_NAME = "Drone1"
TAKEOFF_ALTITUDE_M = -3.0  # AirSim uses NED coordinates: negative Z is up.
SPEED_MPS = 2.0


def print_position(client):
    state = client.getMultirotorState(vehicle_name=VEHICLE_NAME)
    pos = state.kinematics_estimated.position
    print(f"position: x={pos.x_val:.2f}, y={pos.y_val:.2f}, z={pos.z_val:.2f}")


def fly_to(client, x, y, z, speed=SPEED_MPS):
    print(f"Flying to x={x:.1f}, y={y:.1f}, z={z:.1f}")
    client.moveToPositionAsync(x, y, z, speed, vehicle_name=VEHICLE_NAME).join()
    print_position(client)
    time.sleep(0.5)


def main():
    client = airsim.MultirotorClient()

    print("Connecting to AirSim...")
    client.confirmConnection()

    print("Enabling API control and arming drone...")
    client.enableApiControl(True, vehicle_name=VEHICLE_NAME)
    client.armDisarm(True, vehicle_name=VEHICLE_NAME)

    try:
        print("Taking off...")
        client.takeoffAsync(vehicle_name=VEHICLE_NAME).join()
        print_position(client)

        print(f"Climbing to {abs(TAKEOFF_ALTITUDE_M):.1f} meters...")
        client.moveToZAsync(TAKEOFF_ALTITUDE_M, SPEED_MPS, vehicle_name=VEHICLE_NAME).join()
        print_position(client)

        # Fly a small square in front of the start position.
        fly_to(client, 5, 0, TAKEOFF_ALTITUDE_M)
        fly_to(client, 5, 5, TAKEOFF_ALTITUDE_M)
        fly_to(client, 0, 5, TAKEOFF_ALTITUDE_M)
        fly_to(client, 0, 0, TAKEOFF_ALTITUDE_M)

        print("Hovering briefly...")
        client.hoverAsync(vehicle_name=VEHICLE_NAME).join()
        time.sleep(2)

        print("Landing...")
        client.landAsync(vehicle_name=VEHICLE_NAME).join()
        print_position(client)

    finally:
        print("Disarming and releasing API control...")
        client.armDisarm(False, vehicle_name=VEHICLE_NAME)
        client.enableApiControl(False, vehicle_name=VEHICLE_NAME)

    print("Drone test complete.")


if __name__ == "__main__":
    main()
