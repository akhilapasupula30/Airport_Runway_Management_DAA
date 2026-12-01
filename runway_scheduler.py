import heapq
from dataclasses import dataclass, field
from typing import List


@dataclass(order=True)
class FlightRequest:
    priority: int
    scheduled_time: int
    flight_id: str = field(compare=False)
    operation: str = field(compare=False)       # "LANDING" or "TAKEOFF"
    fuel_emergency: bool = field(default=False, compare=False)


class RunwayManagementSystem:
    """
    Schedules aircraft arrivals and departures across limited runways using
    a Min-Heap Priority Queue and Greedy Interval Allocation to minimize
    waiting time and prevent runway collisions.
    """

    def __init__(self, num_runways: int = 2, clearance_buffer_mins: int = 5):
        self.num_runways = num_runways
        self.clearance_buffer = clearance_buffer_mins
        # Tracks next available timestamp for each runway: (available_time, runway_id)
        self.runway_heap = [(0, f"Runway-{i + 1}") for i in range(num_runways)]
        heapq.heapify(self.runway_heap)
        self.request_queue: List[FlightRequest] = []

    def add_flight_request(
        self, flight_id: str, operation: str, scheduled_time: int, fuel_emergency: bool = False
    ):
        # Priority assignment:
        # 1 = Fuel/Medical Emergency, 2 = Standard Landing, 3 = Standard Takeoff
        if fuel_emergency:
            priority = 1
        elif operation.upper() == "LANDING":
            priority = 2
        else:
            priority = 3

        request = FlightRequest(
            priority=priority,
            scheduled_time=scheduled_time,
            flight_id=flight_id,
            operation=operation.upper(),
            fuel_emergency=fuel_emergency,
        )
        heapq.heappush(self.request_queue, request)

    def allocate_runways(self):
        schedule_log = []
        total_wait_time = 0

        # Sort requests chronologically while respecting emergency priority within conflict windows
        pending = sorted(self.request_queue, key=lambda r: (r.scheduled_time, r.priority))

        for req in pending:
            earliest_free_time, runway_id = heapq.heappop(self.runway_heap)
            assigned_time = max(req.scheduled_time, earliest_free_time)
            wait_time = assigned_time - req.scheduled_time
            total_wait_time += wait_time

            next_free_time = assigned_time + self.clearance_buffer
            heapq.heappush(self.runway_heap, (next_free_time, runway_id))

            schedule_log.append({
                "flight_id": req.flight_id,
                "operation": req.operation,
                "emergency": req.fuel_emergency,
                "runway": runway_id,
                "requested_min": req.scheduled_time,
                "assigned_min": assigned_time,
                "wait_min": wait_time,
            })

        avg_wait = total_wait_time / len(schedule_log) if schedule_log else 0
        return schedule_log, total_wait_time, avg_wait


def format_minutes(mins: int) -> str:
    hours = (10 + mins // 60) % 24
    minutes = mins % 60
    return f"{hours:02d}:{minutes:02d}"


def main():
    atc = RunwayManagementSystem(num_runways=2, clearance_buffer_mins=5)

    sample_flights = [
        ("AI-204", "LANDING", 10, False),
        ("6E-512", "TAKEOFF", 10, False),
        ("UK-819", "LANDING", 12, True),   # Fuel emergency
        ("SG-108", "TAKEOFF", 12, False),
        ("AI-409", "LANDING", 15, False),
        ("6E-771", "TAKEOFF", 16, False),
        ("LH-760", "LANDING", 18, False),
    ]

    for flight in sample_flights:
        atc.add_flight_request(*flight)

    schedule, total_wait, avg_wait = atc.allocate_runways()

    print("=== AIRPORT RUNWAY ALLOCATION SCHEDULE ===")
    print(f"{'Flight':<10} {'Type':<10} {'Emergency':<10} {'Runway':<10} {'Req Time':<10} {'Assigned':<10} {'Wait (m)'}")
    print("-" * 75)
    for entry in schedule:
        print(
            f"{entry['flight_id']:<10} "
            f"{entry['operation']:<10} "
            f"{str(entry['emergency']):<10} "
            f"{entry['runway']:<10} "
            f"{format_minutes(entry['requested_min']):<10} "
            f"{format_minutes(entry['assigned_min']):<10} "
            f"{entry['wait_min']}"
        )

    print("-" * 75)
    print(f"Total Aircraft Scheduled : {len(schedule)}")
    print(f"Total Waiting Time       : {total_wait} mins")
    print(f"Average Waiting Time     : {avg_wait:.2f} mins")


if __name__ == "__main__":
    main()