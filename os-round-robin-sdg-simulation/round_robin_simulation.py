"""
Operating Systems Lab - Assignment 1
SDG Based Round Robin Scheduling Practical Activities

Author: Devika Suresh
Target: Google Colab / Jupyter Notebook / Standalone Python 3

Aligned Sustainable Development Goals:
  - SDG 6: Clean Water and Sanitation
  - SDG 11: Sustainable Cities and Communities
  - SDG 12: Responsible Consumption and Production
  - SDG 13: Climate Action
"""

from typing import List, Dict, Any


class Process:
    def __init__(self, pid: str, task: str, arrival_time: int, burst_time: int):
        self.pid = pid
        self.task = task
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.first_start_time = -1
        self.completion_time = -1
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = 0

    def reset(self):
        self.remaining_time = self.burst_time
        self.first_start_time = -1
        self.completion_time = -1
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = 0


def simulate_round_robin(processes: List[Process], time_quantum: int, cs_overhead: int = 0) -> Dict[str, Any]:
    """
    Simulates Round Robin CPU scheduling.
    - processes: list of Process objects
    - time_quantum: time slice in ms
    - cs_overhead: context switching overhead in ms (0 if ignored)
    Rule: No overhead before the first process or after the final process.
    """
    for p in processes:
        p.reset()

    current_time = 0
    ready_queue: List[Process] = []
    arrived_ids = set()
    timeline = []  # List of dicts: {'type': 'PROCESS' | 'CS', 'label': str, 'start': int, 'end': int}
    completed_count = 0
    n = len(processes)
    last_process_id = None
    total_context_switches = 0

    def check_new_arrivals():
        for p in processes:
            if p.arrival_time <= current_time and p.pid not in arrived_ids:
                ready_queue.append(p)
                arrived_ids.add(p.pid)

    check_new_arrivals()

    while completed_count < n:
        if not ready_queue:
            # CPU is idle until next process arrival
            unarrived = [p for p in processes if p.pid not in arrived_ids]
            if unarrived:
                next_arrival = min(p.arrival_time for p in unarrived)
                if next_arrival > current_time:
                    timeline.append({'type': 'IDLE', 'label': 'IDLE', 'start': current_time, 'end': next_arrival})
                    current_time = next_arrival
                    check_new_arrivals()
            continue

        curr_proc = ready_queue.pop(0)

        # Context switch overhead if processor changes from one process to another
        if last_process_id is not None and last_process_id != curr_proc.pid:
            total_context_switches += 1
            if cs_overhead > 0:
                cs_start = current_time
                current_time += cs_overhead
                timeline.append({'type': 'CS', 'label': f'CS({cs_overhead}ms)', 'start': cs_start, 'end': current_time})
                check_new_arrivals()

        # Mark response time
        if curr_proc.first_start_time == -1:
            curr_proc.first_start_time = current_time

        last_process_id = curr_proc.pid
        run_duration = min(curr_proc.remaining_time, time_quantum)
        run_start = current_time
        current_time += run_duration
        curr_proc.remaining_time -= run_duration

        timeline.append({'type': 'PROCESS', 'label': curr_proc.pid, 'start': run_start, 'end': current_time})

        # Check for arrivals during this execution window
        check_new_arrivals()

        if curr_proc.remaining_time > 0:
            ready_queue.append(curr_proc)
        else:
            curr_proc.completion_time = current_time
            completed_count += 1

    # Metrics calculation
    total_burst = sum(p.burst_time for p in processes)
    total_tat = 0
    total_wt = 0
    total_rt = 0

    for p in processes:
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        p.response_time = p.first_start_time - p.arrival_time
        total_tat += p.turnaround_time
        total_wt += p.waiting_time
        total_rt += p.response_time

    total_cs_overhead_time = total_context_switches * cs_overhead
    cpu_efficiency = (total_burst / current_time) * 100.0 if current_time > 0 else 0.0

    return {
        'time_quantum': time_quantum,
        'cs_overhead': cs_overhead,
        'timeline': timeline,
        'processes': processes,
        'avg_tat': total_tat / n,
        'avg_wt': total_wt / n,
        'avg_rt': total_rt / n,
        'total_cs': total_context_switches,
        'total_cs_overhead': total_cs_overhead_time,
        'total_time': current_time,
        'cpu_efficiency': cpu_efficiency
    }


def print_gantt_chart(timeline: List[Dict[str, Any]]):
    """Prints an ASCII text-based Gantt chart."""
    print("\n--- Gantt Chart ---")
    bar = "|"
    time_row = f"{timeline[0]['start']:<2}"

    for slot in timeline:
        label = slot['label']
        slot_width = max(len(label) + 2, (slot['end'] - slot['start']) * 3)
        bar += f" {label:^{slot_width - 2}} |"
        time_row += f"{slot['end']:>{slot_width + 1}}"

    print("-" * len(bar))
    print(bar)
    print("-" * len(bar))
    print(time_row)


def print_process_table(processes: List[Process]):
    """Displays tabular metrics for individual processes."""
    header = f"{'Process':<8} | {'Sustainability Task':<35} | {'AT (ms)':<7} | {'BT (ms)':<7} | {'CT (ms)':<7} | {'TAT (ms)':<8} | {'WT (ms)':<7} | {'RT (ms)':<7}"
    divider = "-" * len(header)
    print(divider)
    print(header)
    print(divider)
    for p in processes:
        print(f"{p.pid:<8} | {p.task:<35} | {p.arrival_time:<7} | {p.burst_time:<7} | {p.completion_time:<7} | {p.turnaround_time:<8} | {p.waiting_time:<7} | {p.response_time:<7}")
    print(divider)


def run_activity_1():
    print("=" * 85)
    print("PRACTICAL ACTIVITY 1: ROUND ROBIN WITHOUT CONTEXT SWITCHING OVERHEAD")
    print("Application: Smart Municipal Control Centre (SDG 6, SDG 11, SDG 12)")
    print("=" * 85)

    base_procs = [
        Process("P1", "Water-quality monitoring (SDG 6)", 0, 5),
        Process("P2", "Waste-collection scheduling (SDG 12)", 1, 3),
        Process("P3", "Traffic-pollution analysis (SDG 11)", 2, 4),
        Process("P4", "Public energy-use monitoring (SDG 11)", 3, 2),
    ]

    # Simulation A: TQ = 2 ms
    print("\n>>> SIMULATION 1A: Time Quantum = 2 ms (No Context Switch Overhead)")
    res_2ms = simulate_round_robin(base_procs, time_quantum=2, cs_overhead=0)
    print_gantt_chart(res_2ms['timeline'])
    print("\nProcess Performance Table:")
    print_process_table(res_2ms['processes'])
    print(f"Average Turnaround Time (TAT) : {res_2ms['avg_tat']:.2f} ms")
    print(f"Average Waiting Time (WT)    : {res_2ms['avg_wt']:.2f} ms")
    print(f"Average Response Time (RT)   : {res_2ms['avg_rt']:.2f} ms")
    print(f"Total Context Switches       : {res_2ms['total_cs']}")

    # Simulation B: TQ = 3 ms
    print("\n>>> SIMULATION 1B: Time Quantum = 3 ms (No Context Switch Overhead)")
    res_3ms = simulate_round_robin(base_procs, time_quantum=3, cs_overhead=0)
    print_gantt_chart(res_3ms['timeline'])
    print("\nProcess Performance Table:")
    print_process_table(res_3ms['processes'])
    print(f"Average Turnaround Time (TAT) : {res_3ms['avg_tat']:.2f} ms")
    print(f"Average Waiting Time (WT)    : {res_3ms['avg_wt']:.2f} ms")
    print(f"Average Response Time (RT)   : {res_3ms['avg_rt']:.2f} ms")
    print(f"Total Context Switches       : {res_3ms['total_cs']}")

    # Comparison Table
    print("\n" + "=" * 85)
    print("COMPARISON TABLE: ACTIVITY 1 (TQ = 2 ms vs TQ = 3 ms)")
    print("=" * 85)
    comp_header = f"{'Metric':<32} | {'Time Quantum = 2 ms':<22} | {'Time Quantum = 3 ms':<22}"
    print(comp_header)
    print("-" * len(comp_header))
    print(f"{'Average Turnaround Time (TAT)':<32} | {res_2ms['avg_tat']:.2f} ms{'':<15} | {res_3ms['avg_tat']:.2f} ms{'':<15}")
    print(f"{'Average Waiting Time (WT)':<32} | {res_2ms['avg_wt']:.2f} ms{'':<15} | {res_3ms['avg_wt']:.2f} ms{'':<15}")
    print(f"{'Average Response Time (RT)':<32} | {res_2ms['avg_rt']:.2f} ms{'':<15} | {res_3ms['avg_rt']:.2f} ms{'':<15}")
    print(f"{'Total Context Switches':<32} | {res_2ms['total_cs']:<22} | {res_3ms['total_cs']:<22}")
    print(f"{'Total Schedule Duration':<32} | {res_2ms['total_time']} ms{'':<17} | {res_3ms['total_time']} ms{'':<17}")
    print("-" * len(comp_header))

    print("\nANALYSIS & SELECTION:")
    print("1. Turnaround & Waiting Time: TQ = 3 ms improves average turnaround time (9.50 ms vs 10.50 ms)")
    print("   and average waiting time (6.00 ms vs 7.00 ms) because shorter jobs like P2 (BT=3) finish earlier.")
    print("2. Context Switches: TQ = 3 ms reduces context switches from 7 to 5, lowering scheduling overhead.")
    print("3. Fairness & Response Time: TQ = 2 ms offers quicker initial response (avg 2.00 ms vs 3.00 ms),")
    print("   providing slightly more frequent CPU allocation across municipal monitoring tasks.")
    print("Conclusion: TQ = 3 ms provides the optimal balance of lower waiting time, fewer switches, and higher throughput.")


def run_activity_2():
    print("\n\n" + "=" * 85)
    print("PRACTICAL ACTIVITY 2: ROUND ROBIN WITH CONTEXT SWITCHING OVERHEAD (1 ms)")
    print("Application: Climate Emergency Response Centre (SDG 11, SDG 13)")
    print("Rule: 1 ms context switch between different processes (none before first or after final)")
    print("=" * 85)

    base_procs = [
        Process("P1", "Flood-warning analysis (SDG 13)", 0, 5),
        Process("P2", "Air-quality alert generation (SDG 11)", 1, 4),
        Process("P3", "Emergency evacuation-route update (SDG 11)", 2, 3),
        Process("P4", "Renewable-grid status monitoring (SDG 13)", 3, 2),
    ]

    # Simulation A: TQ = 2 ms, CS = 1 ms
    print("\n>>> SIMULATION 2A: Time Quantum = 2 ms, CS Overhead = 1 ms")
    res_2ms_cs = simulate_round_robin(base_procs, time_quantum=2, cs_overhead=1)
    print_gantt_chart(res_2ms_cs['timeline'])
    print("\nProcess Performance Table:")
    print_process_table(res_2ms_cs['processes'])
    print(f"Average Turnaround Time (TAT) : {res_2ms_cs['avg_tat']:.2f} ms")
    print(f"Average Waiting Time (WT)    : {res_2ms_cs['avg_wt']:.2f} ms")
    print(f"Average Response Time (RT)   : {res_2ms_cs['avg_rt']:.2f} ms")
    print(f"Number of Context Switches   : {res_2ms_cs['total_cs']}")
    print(f"Total CS Overhead Time       : {res_2ms_cs['total_cs_overhead']} ms")
    print(f"CPU Efficiency               : {res_2ms_cs['cpu_efficiency']:.2f}%")

    # Simulation B: TQ = 4 ms, CS = 1 ms
    print("\n>>> SIMULATION 2B: Time Quantum = 4 ms, CS Overhead = 1 ms")
    res_4ms_cs = simulate_round_robin(base_procs, time_quantum=4, cs_overhead=1)
    print_gantt_chart(res_4ms_cs['timeline'])
    print("\nProcess Performance Table:")
    print_process_table(res_4ms_cs['processes'])
    print(f"Average Turnaround Time (TAT) : {res_4ms_cs['avg_tat']:.2f} ms")
    print(f"Average Waiting Time (WT)    : {res_4ms_cs['avg_wt']:.2f} ms")
    print(f"Average Response Time (RT)   : {res_4ms_cs['avg_rt']:.2f} ms")
    print(f"Number of Context Switches   : {res_4ms_cs['total_cs']}")
    print(f"Total CS Overhead Time       : {res_4ms_cs['total_cs_overhead']} ms")
    print(f"CPU Efficiency               : {res_4ms_cs['cpu_efficiency']:.2f}%")

    # Comparison Table
    print("\n" + "=" * 85)
    print("COMPARISON TABLE: ACTIVITY 2 (TQ = 2 ms vs TQ = 4 ms with 1 ms CS Overhead)")
    print("=" * 85)
    comp_header = f"{'Metric':<34} | {'TQ = 2 ms (CS = 1 ms)':<22} | {'TQ = 4 ms (CS = 1 ms)':<22}"
    print(comp_header)
    print("-" * len(comp_header))
    print(f"{'Average Turnaround Time (TAT)':<34} | {res_2ms_cs['avg_tat']:.2f} ms{'':<15} | {res_4ms_cs['avg_tat']:.2f} ms{'':<15}")
    print(f"{'Average Waiting Time (WT)':<34} | {res_2ms_cs['avg_wt']:.2f} ms{'':<15} | {res_4ms_cs['avg_wt']:.2f} ms{'':<15}")
    print(f"{'Average Response Time (RT)':<34} | {res_2ms_cs['avg_rt']:.2f} ms{'':<15} | {res_4ms_cs['avg_rt']:.2f} ms{'':<15}")
    print(f"{'Number of Context Switches':<34} | {res_2ms_cs['total_cs']:<22} | {res_4ms_cs['total_cs']:<22}")
    print(f"{'Total Context Switching Overhead':<34} | {res_2ms_cs['total_cs_overhead']} ms{'':<17} | {res_4ms_cs['total_cs_overhead']} ms{'':<17}")
    print(f"{'Total Schedule Duration':<34} | {res_2ms_cs['total_time']} ms{'':<17} | {res_4ms_cs['total_time']} ms{'':<17}")
    print(f"{'CPU Efficiency (Burst / Total)':<34} | {res_2ms_cs['cpu_efficiency']:.2f}%{'':<16} | {res_4ms_cs['cpu_efficiency']:.2f}%{'':<16}")
    print("-" * len(comp_header))

    print("\nANALYSIS & SELECTION:")
    print("1. Overhead & CPU Efficiency: TQ = 4 ms reduces context switching overhead from 7 ms to 4 ms")
    print("   (a 42.8% reduction), boosting CPU efficiency from 66.67% to 77.78%.")
    print("2. Turnaround Time: Average Turnaround Time improves significantly with TQ = 4 ms (12.50 ms vs 16.25 ms).")
    print("3. Response Time Trade-off: TQ = 2 ms yields faster initial response times (avg 3.75 ms vs 5.75 ms).")
    print("   P2 (Air-quality alert) starts at 3 ms (vs 5 ms) and P3 (Evacuation route) starts at 6 ms (vs 10 ms).")
    print("Conclusion: TQ = 4 ms is superior for overall CPU throughput and reduced overhead. However, for real-time")
    print("disaster emergency operations where immediate responsiveness to alerts is life-critical, TQ = 2 ms (or an")
    print("intermediate value like TQ = 3 ms) provides the necessary low latency.")


if __name__ == "__main__":
    run_activity_1()
    run_activity_2()
