# DroneLab Flight Time Estimator

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Estimate drone flight time from battery capacity, discharge limit, current draw and payload effects.

## Features

- Usable-energy model with depth-of-discharge and reserve margin
- Hover and cruise current draw with payload power penalty
- Battery ageing / health factor and temperature derating
- Range estimate from cruise speed and usable flight time
- Comparison table across common LiPo pack sizes

## How to run

```bash
python3 dronelab_flight_time_estimator.py
```

No external dependencies — Python 3 standard library only. The script runs a built-in demo and prints its results.

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
