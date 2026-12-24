# Optical Measurement Automation

A Python-based optical measurement automation system that simulates
a motorized positioning stage and an optical sensor.

The system communicates with a simulated device over TCP, performs
automated position scanning, acquires optical intensity measurements,
and identifies the optimal alignment position.

The project also includes CSV data export, measurement visualization,
and automated unit and integration testing using pytest.

No physical hardware is required.

## Features

- Simulated motorized positioning stage and optical sensor.
- TCP-based client-server communication.
- Custom command protocol with input validation.
- Automated scanning and measurement data acquisition.
- Optimal position detection from measured intensity.
- CSV data export and visualization with Matplotlib.
- Automated unit and TCP integration testing with pytest.
- Automatic simulator startup and teardown during testing.
- Continuous integration (CI) with GitHub Actions to automatically run unit and integration tests on pushes and pull requests.

## System Architecture

```text
Python Controller <-- TCP Commands/Responses --> Device Simulator
       |                                              |
       |                                      Positioning Stage
       |                                      Optical Sensor Model
       |
       +-- Measurement Analysis
       +-- CSV Export
       +-- Measurement Visualization
```

The controller communicates with the simulated device using a
newline-delimited TCP request-response protocol. The simulator
maintains the device position and calculates optical intensity
using a Gaussian model.

## Communication Protocol

The simulator listens on `127.0.0.1:5002` using TCP.

Commands and responses are encoded in UTF-8 and terminated by a newline.

| Command | Description | Example response |
|---|---|---|
| `MOVE 6.0` | Move to a target position | `OK` |
| `GET_POSITION` | Read the current position | `6.0000` |
| `MEASURE` | Read optical intensity | `100.0000` |
| `MOVE 12.0` | Request an invalid position | `ERROR: Position out of range` |
| `START` | Send an unsupported command | `ERROR: Unknown command` |

The valid positioning range is 0.0–10.0.
The controller uses socket timeouts and checks command responses
to handle communication and movement failures.

## Installation

Requires Python 3.13 (the version used for development).

Create and activate a virtual environment on macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Start the device simulator in Terminal 1:

```bash
python3 device_simulator.py
```

In Terminal 2, activate the virtual environment and run the controller:

```bash
source .venv/bin/activate
python controller.py
```

The controller scans 101 positions from 0.0 to 10.0 with a step
size of 0.1, collects intensity measurements, and identifies the
optimal position.

Expected final output:

```text
Optimal position: 6.0
Maximum intensity: 100.0000
```

Generated files:

- `measurements.csv` — collected measurement data.
- `optical_scan.png` — measurement curve with the optimal position highlighted.

## Example Measurement Results

![Optical measurement scan](optical_scan.png)

The measured intensity reaches its maximum at position 6.0.
The controller identifies this position from the acquired
measurements without prior knowledge of the simulator's
optimal position.

## Automated Testing

The project uses pytest for unit and integration testing.

Run the complete test suite:

```bash
python -m pytest -v
```

### Unit Tests

- Optical intensity calculation and Gaussian symmetry.
- Valid and invalid movement commands.
- Device position updates and measurement responses.
- Unknown command handling.
- Optimal position detection.
- CSV file creation and content verification.

### Integration Test

- Automatic simulator startup and teardown.
- TCP command-response communication.
- Error response verification.
- Complete automated measurement scan.
- Optimal position and intensity verification.

The integration test automatically starts a separate simulator
process on port 5003. No manual server startup is required.

## Limitations and Future Improvements

The current implementation uses a deterministic, single-axis
simulation rather than physical measurement hardware.

Potential future improvements include:

- Integration with real positioning stages and optical sensors.
- Simulation of measurement noise and device movement delays.
- Multi-axis optical alignment.
- More efficient alignment algorithms.