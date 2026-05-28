# Run The AirSim Drone Test

This document records the steps to run the precompiled AirSim Blocks simulator in drone mode and execute the Python takeoff/fly/land test.

## 1. Confirm Drone Mode Settings

AirSim reads user settings from:

```text
/home/user/Documents/AirSim/settings.json
```

The file should contain:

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

If needed, recreate it with:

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

## 2. Start AirSim Blocks

Open a terminal and run:

```bash
cd /home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor
./Blocks.sh -ResX=640 -ResY=480 -windowed
```

Keep this terminal open. Wait until the Blocks window appears and the drone is loaded.

A larger window can be started with:

```bash
./Blocks.sh -ResX=1280 -ResY=720 -windowed
```

## 3. Activate The Python Environment

Open a second terminal and run:

```bash
cd /home/user/airsim
source .venv/bin/activate
```

The shell prompt should show `(.venv)`.

Verify the AirSim Python package if needed:

```bash
python -c "import airsim; print(airsim.__version__)"
```

Expected version:

```text
1.8.1
```

## 4. Run The Drone Test File

With Blocks still running, execute:

```bash
python PythonClient/multirotor/test_drone_takeoff_fly_land.py
```

The script will:

- connect to AirSim
- enable API control for `Drone1`
- arm the drone
- take off
- climb to about 3 meters
- fly a small square path
- hover briefly
- land
- disarm and release API control

## 5. Expected Output

A successful run should look similar to this:

```text
Connecting to AirSim...
Connected!
Client Ver:1 (Min Req: 1), Server Ver:1 (Min Req: 1)

Enabling API control and arming drone...
Taking off...
position: x=0.00, y=0.00, z=-0.86
Climbing to 3.0 meters...
position: x=0.00, y=0.00, z=-2.99
Flying to x=5.0, y=0.0, z=-3.0
Flying to x=5.0, y=5.0, z=-3.0
Flying to x=0.0, y=5.0, z=-3.0
Flying to x=0.0, y=0.0, z=-3.0
Hovering briefly...
Landing...
Disarming and releasing API control...
Drone test complete.
```

Exact position values can vary slightly.

## 6. Stop AirSim

Close the Blocks window, or run:

```bash
pkill -f '/home/user/airsim-binaries/Blocks/Blocks/LinuxNoEditor/Blocks/Binaries/Linux/Blocks'
```

## Troubleshooting

If the Python script prints connection errors such as `ECONNREFUSED` or `Retry connection over the limit`, AirSim is not ready or not running. Start Blocks first, wait for it to finish loading, then run the Python script again.

If Blocks starts in car mode, check that `/home/user/Documents/AirSim/settings.json` has `"SimMode": "Multirotor"`, then restart Blocks.
