# Control Systems Simulator

MATLAB/Simulink-style control systems simulator in Python: PID, step and Bode plots

> Portfolio project by Muhammad Umer Mubarik — built to demonstrate electrical engineering, PCB design, industrial automation and Python modelling skills. Not affiliated with any employer.

## Architecture
```
input data -> core engine (pure Python + NumPy/SciPy) -> analysis -> plots / report
```

## Features
- PID controller simulation
- First-order plant model
- Bode magnitude/phase
- Step response analysis

## Usage
```bash
pip install -r requirements.txt
python control_sim.py
python -m pytest tests/ -q
```

## Results
| Metric | Value |
|---|---|
| Final value | ~1.00 |
| Settling | <5s |

## Screenshots
![pid_bode.png](screenshots/pid_bode.svg)

## License
MIT
