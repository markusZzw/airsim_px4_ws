# AirSim Linux Binary + Blocks Install Notes

This document records the AirSim install path that uses the official precompiled Linux Blocks binary. This path does not require building Unreal Engine.

## Installed Locations

- AirSim source checkout: `/home/user/airsim`
- Python virtual environment: `/home/user/airsim/.venv`
- Precompiled Blocks binary root: `/home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor`
- Downloaded zip: `/home/user/airsim-binaries/Blocks.zip`
- AirSim user settings: `/home/user/Documents/AirSim/settings.json`

## Binary Used

Official AirSim release asset:

```text
https://github.com/microsoft/AirSim/releases/download/v1.8.0-linux/Blocks.zip
```

Downloaded with:

```bash
mkdir -p /home/user/airsim-binaries
cd /home/user/airsim-binaries
wget -O Blocks.zip https://github.com/microsoft/AirSim/releases/download/v1.8.0-linux/Blocks.zip
unzip -q Blocks.zip -d Blocks
```

Expected launcher after extraction:

```text
/home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor/Blocks.sh
```

## Python Client Environment

The AirSim Python client is installed in the dedicated virtual environment at `/home/user/airsim/.venv`.

Activate it with:

```bash
cd /home/user/airsim
source .venv/bin/activate
```

Verify import:

```bash
python -c "import airsim; print(airsim.__version__)"
```

Expected version:

```text
1.8.1
```

## Configure Drone Mode

Drone mode is controlled by `~/Documents/AirSim/settings.json`.

Current drone-mode settings:

```json
{
  "SettingsVersion": 1.2,
  "SimMode": "Multirotor",
  "Vehicles": {
    "Drone1": {
      "VehicleType": "SimpleFlight",
      "AutoCreate": true
    }
  }
}
```

To recreate it:

```bash
mkdir -p /home/user/Documents/AirSim
cat > /home/user/Documents/AirSim/settings.json <<'SETTINGS'
{
  "SettingsVersion": 1.2,
  "SimMode": "Multirotor",
  "Vehicles": {
    "Drone1": {
      "VehicleType": "SimpleFlight",
      "AutoCreate": true
    }
  }
}
SETTINGS
```

## Run Blocks In Drone Mode

Start the simulator:

```bash
cd /home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor
./Blocks.sh -ResX=640 -ResY=480 -windowed
```

Useful alternative for a bigger window:

```bash
./Blocks.sh -ResX=1280 -ResY=720 -windowed
```

Leave this terminal running while using AirSim APIs.

## Verify Drone API Connection

In a second terminal:

```bash
cd /home/user/airsim
source .venv/bin/activate
python - <<'PY'
import airsim
client = airsim.MultirotorClient()
client.confirmConnection()
state = client.getMultirotorState(vehicle_name='Drone1')
print('connected drone mode')
print('landed_state', state.landed_state)
print('position', state.kinematics_estimated.position)
PY
```

Verified output during installation included:

```text
Connected!
Client Ver:1 (Min Req: 1), Server Ver:1 (Min Req: 1)
connected drone mode
```

## Run Example Drone Script

With Blocks still running, execute:

```bash
cd /home/user/airsim
source .venv/bin/activate
python PythonClient/multirotor/hello_drone.py
```

## Stop Blocks

Close the simulator window, or from a terminal run:

```bash
pkill -f '/home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor/Blocks/Binaries/Linux/Blocks'
```

## Notes

- This binary route avoids installing or building Unreal Engine.
- The downloaded Blocks binary is packaged with Unreal Engine 4.25 runtime files.
- Runtime dependency check found the required shared libraries available on this machine.
- GPU/display check found `DISPLAY=:20` and an NVIDIA GeForce RTX 3090.
- The first manual binary launch used car mode because no settings file forced multirotor mode. Writing `SimMode: Multirotor` fixed this.

## Official References

- AirSim precompiled binaries: https://microsoft.github.io/AirSim/use_precompiled/
- AirSim releases: https://github.com/microsoft/AirSim/releases
