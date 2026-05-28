# AirSim Binary Blocks Drone Test

This repository stores the lightweight files needed to reproduce the AirSim precompiled Linux Blocks setup and run a simple drone test.

It does not include AirSim source, Unreal Engine, virtual environments, build outputs, or downloaded simulator binaries.

## Files

- `AIRSIM_BINARY_BLOCKS_INSTALL.md`: how the AirSim Linux binary + Blocks setup was installed
- `RUN_DRONE_TEST.md`: exact steps to run Blocks in drone mode and execute the test
- `PythonClient/multirotor/test_drone_takeoff_fly_land.py`: Python script that connects to AirSim, takes off, flies a square, and lands

## Quick Start

Follow `AIRSIM_BINARY_BLOCKS_INSTALL.md` first, then `RUN_DRONE_TEST.md`.
