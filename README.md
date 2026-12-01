# Airport Runway Management System — DAA

## Overview
An algorithmic Air Traffic Control (ATC) runway scheduling simulation built using **Design and Analysis of Algorithms (DAA)** principles. The system dynamically assigns aircraft arrivals and departures to available runways while enforcing safety clearance buffers, prioritizing emergencies, and minimizing cumulative aircraft waiting time.

## Algorithmic Approach
- **Min-Heap Priority Queue (`heapq`):** Tracks the earliest available timestamp across multiple runways in $O(\log K)$ time (where $K$ is the number of runways).
- **Greedy Conflict Resolution:** Resolves simultaneous arrival/departure requests by prioritizing fuel/medical emergencies first, followed by landings over takeoffs, while maintaining a mandatory safety clearance interval between consecutive operations.
- **Time Complexity:** $O(N \log N + N \log K)$ for scheduling $N$ aircraft across $K$ runways.

## Key Features
- Multi-runway dynamic allocation with configurable safety clearance buffers.
- Priority handling for emergency landings vs. routine arrivals and departures.
- Automated calculation of per-flight delay, total waiting time, and average runway wait time.

## Tech Stack
- **Language:** Python 3 (Standard Library: `heapq`, `dataclasses`)

## How to Run
```bash
python runway_scheduler.py
