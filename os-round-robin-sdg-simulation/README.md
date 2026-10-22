# SDG-Based Round Robin CPU Scheduling Simulation & Visualizer

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/devikaa0010-ops/portfolio-website/blob/main/os-round-robin-sdg-simulation/SDG_Round_Robin_Scheduling_Practical_Activities.ipynb)
[![Interactive Visualizer](https://img.shields.io/badge/Web%20App-Interactive%20Visualizer-brightgreen.svg)](https://github.com/devikaa0010-ops/portfolio-website/blob/main/os-round-robin-sdg-simulation/index.html)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![OS](https://img.shields.io/badge/Lab-Operating%20Systems-green.svg)
![SDG](https://img.shields.io/badge/SDGs-6%20%7C%2011%20%7C%2012%20%7C%2013-orange.svg)

A comprehensive Python simulation and **interactive real-time web visualizer** of **Round Robin (RR) CPU Scheduling** applied to real-world Sustainable Development Goals (SDG) workloads. 

This repository solves **Assignment 1: SDG Based Round Robin Scheduling Practical Activities**, covering both idealized execution (zero overhead) and realistic processor execution with **Context Switching (CS) Overhead**.

---

## 🌟 Interactive Features
- 📊 **Animated Gantt Chart:** Step-by-step millisecond playback with time scrubbing.
- 🚦 **Live Ready Queue Visualizer:** Real-time FIFO process ordering and CPU state inspection.
- ⚡ **Context Switch Tracking:** Explicit visual rendering of context switch overhead blocks.
- ⚖️ **Side-by-Side Comparison:** Instant metrics comparison between TQ choices.
- 🌐 **Zero-Setup Web App:** Open [`index.html`](index.html) in any browser or launch directly from GitHub.

---

## 📌 Table of Contents
1. [Sustainable Development Goals (SDG) Context](#-sustainable-development-goals-sdg-context)
2. [Practical Activity 1: Without Context Switching Overhead](#-practical-activity-1-without-context-switching-overhead)
   - [Workload & Specifications](#activity-1-workload)
   - [Gantt Charts & Process Tables](#activity-1-results)
   - [Comparison: TQ = 2 ms vs TQ = 3 ms](#activity-1-comparison)
   - [Analysis & Recommendation](#activity-1-analysis)
3. [Practical Activity 2: With Context Switching Overhead](#-practical-activity-2-with-context-switching-overhead)
   - [Workload & Specifications](#activity-2-workload)
   - [Gantt Charts & Process Tables](#activity-2-results)
   - [Comparison: TQ = 2 ms vs TQ = 4 ms](#activity-2-comparison)
   - [Emergency Response Latency Analysis](#activity-2-analysis)
4. [Formulas Used](#-formulas-used)
5. [How to Run](#-how-to-run)
   - [Option A: Google Colab (One-Click)](#option-a-google-colab)
   - [Option B: Local Python CLI](#option-b-local-python)
   - [Option C: Jupyter Notebook](#option-c-jupyter-notebook)

---

## 🌍 Sustainable Development Goals (SDG) Context

Modern smart city infrastructures rely on real-time task schedulers to maintain environmental sensors and emergency responsiveness:
- **SDG 6 (Clean Water and Sanitation):** Monitoring drinking water turbidity, pH, and pipe integrity.
- **SDG 11 (Sustainable Cities and Communities):** Coordinating emergency evacuation routes, traffic flow, and emission levels.
- **SDG 12 (Responsible Consumption and Production):** Optimizing municipal solid waste collection schedules.
- **SDG 13 (Climate Action):** Rapid dispatching of early flood-warning analysis and disaster alerts.

---

## ⚡ Practical Activity 1: Without Context Switching Overhead

### Activity 1 Workload
A smart municipal control centre scheduler handles the following tasks:

| Process | Sustainability Task | Arrival Time (AT) | Burst Time (BT) |
| :---: | :--- | :---: | :---: |
| **P1** | Water-quality monitoring (SDG 6) | 0 ms | 5 ms |
| **P2** | Waste-collection scheduling (SDG 12) | 1 ms | 3 ms |
| **P3** | Traffic-pollution analysis (SDG 11) | 2 ms | 4 ms |
| **P4** | Public energy-use monitoring (SDG 11) | 3 ms | 2 ms |

**Rule:** Context switching overhead is ignored ($0\text{ ms}$).

---

### Activity 1 Results

#### 🔹 Simulation 1A: Time Quantum = 2 ms

**Gantt Chart:**
```text
|  P1  |  P2  |  P3  |  P1  |  P4  |  P2  |  P3  |  P1  |
0      2      4      6      8      10     11     13     14
```

**Process Performance Table (TQ = 2 ms):**
| Process | AT (ms) | BT (ms) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) | Response Time (RT) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** | 0 | 5 | 14 ms | 14 ms | 9 ms | 0 ms |
| **P2** | 1 | 3 | 11 ms | 10 ms | 7 ms | 1 ms |
| **P3** | 2 | 4 | 13 ms | 11 ms | 7 ms | 2 ms |
| **P4** | 3 | 2 | 10 ms | 7 ms | 5 ms | 5 ms |
| **Average** | — | — | — | **10.50 ms** | **7.00 ms** | **2.00 ms** |

* **Total Context Switches:** 7 switches

---

#### 🔹 Simulation 1B: Time Quantum = 3 ms

**Gantt Chart:**
```text
|   P1   |   P2   |   P3   |   P4   |   P1   |  P3  |
0        3        6        9        11       13     14
```

**Process Performance Table (TQ = 3 ms):**
| Process | AT (ms) | BT (ms) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) | Response Time (RT) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** | 0 | 5 | 13 ms | 13 ms | 8 ms | 0 ms |
| **P2** | 1 | 3 | 6 ms | 5 ms | 2 ms | 2 ms |
| **P3** | 2 | 4 | 14 ms | 12 ms | 8 ms | 4 ms |
| **P4** | 3 | 2 | 11 ms | 8 ms | 6 ms | 6 ms |
| **Average** | — | — | — | **9.50 ms** | **6.00 ms** | **3.00 ms** |

* **Total Context Switches:** 5 switches

---

### Activity 1 Comparison

| Metric | Time Quantum = 2 ms | Time Quantum = 3 ms | Better Option |
| :--- | :---: | :---: | :---: |
| **Average Turnaround Time (TAT)** | 10.50 ms | **9.50 ms** | **TQ = 3 ms** *(1 ms faster)* |
| **Average Waiting Time (WT)** | 7.00 ms | **6.00 ms** | **TQ = 3 ms** *(1 ms faster)* |
| **Average Response Time (RT)** | **2.00 ms** | 3.00 ms | **TQ = 2 ms** *(Quicker first access)* |
| **Total Context Switches** | 7 switches | **5 switches** | **TQ = 3 ms** *(28% fewer switches)* |
| **Total Schedule Duration** | 14 ms | 14 ms | Equal |

### Activity 1 Analysis
- **Why TQ = 3 ms improves TAT & WT:** Process P2 has a burst time of 3 ms. With TQ = 3 ms, P2 completes entirely in its first CPU burst (at $t=6\text{ ms}$), leaving the queue immediately and relieving CPU contention for subsequent processes.
- **Context Switch Efficiency:** TQ = 3 ms reduces context switches from 7 down to 5, saving processor state-save operations.
- **Selection for Municipal Services:** For routine smart city operations (monitoring energy, waste, and water), **Time Quantum = 3 ms** is the better choice because it significantly lowers waiting and turnaround times while reducing scheduling overhead.

---

## 🚨 Practical Activity 2: With Context Switching Overhead

### Activity 2 Workload
A climate emergency response centre scheduler handles time-critical emergency tasks:

| Process | Sustainability Task | Arrival Time (AT) | Burst Time (BT) |
| :---: | :--- | :---: | :---: |
| **P1** | Flood-warning analysis (SDG 13) | 0 ms | 5 ms |
| **P2** | Air-quality alert generation (SDG 11) | 1 ms | 4 ms |
| **P3** | Emergency evacuation-route update (SDG 11) | 2 ms | 3 ms |
| **P4** | Renewable-grid status monitoring (SDG 13) | 3 ms | 2 ms |

**Overhead Rule:** A context switching overhead of **1 ms** is added whenever the CPU switches from one process to another. No overhead is added before the first process or after the final process.

---

### Activity 2 Results

#### 🔹 Simulation 2A: Time Quantum = 2 ms (CS Overhead = 1 ms)

**Gantt Chart (Showing Context Switches explicitly):**
```text
| P1 | CS | P2 | CS | P3 | CS | P1 | CS | P4 | CS | P2 | CS | P3 | CS | P1 |
0    2    3    5    6    8    9    11   12   14   15   17   18   19   20   21
```

**Process Performance Table (TQ = 2 ms, CS = 1 ms):**
| Process | AT (ms) | BT (ms) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) | Response Time (RT) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** | 0 | 5 | 21 ms | 21 ms | 16 ms | 0 ms |
| **P2** | 1 | 4 | 17 ms | 16 ms | 12 ms | 2 ms |
| **P3** | 2 | 3 | 19 ms | 17 ms | 14 ms | 4 ms |
| **P4** | 3 | 2 | 14 ms | 11 ms | 9 ms | 9 ms |
| **Average** | — | — | — | **16.25 ms** | **12.75 ms** | **3.75 ms** |

* **Number of Context Switches:** 7
* **Total Context Switching Overhead:** 7 ms
* **Total Execution Time:** 21 ms
* **CPU Efficiency:** $\frac{14}{21} \times 100\% = \mathbf{66.67\%}$

---

#### 🔹 Simulation 2B: Time Quantum = 4 ms (CS Overhead = 1 ms)

**Gantt Chart (Showing Context Switches explicitly):**
```text
|   P1   | CS |   P2   | CS |  P3  | CS |  P4  | CS | P1 |
0        4    5        9    10     13   14     16   17   18
```

**Process Performance Table (TQ = 4 ms, CS = 1 ms):**
| Process | AT (ms) | BT (ms) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) | Response Time (RT) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **P1** | 0 | 5 | 18 ms | 18 ms | 13 ms | 0 ms |
| **P2** | 1 | 4 | 9 ms | 8 ms | 4 ms | 4 ms |
| **P3** | 2 | 3 | 13 ms | 11 ms | 8 ms | 8 ms |
| **P4** | 3 | 2 | 16 ms | 13 ms | 11 ms | 11 ms |
| **Average** | — | — | — | **12.50 ms** | **9.00 ms** | **5.75 ms** |

* **Number of Context Switches:** 4
* **Total Context Switching Overhead:** 4 ms
* **Total Execution Time:** 18 ms
* **CPU Efficiency:** $\frac{14}{18} \times 100\% = \mathbf{77.78\%}$

---

### Activity 2 Comparison

| Metric | TQ = 2 ms (CS = 1 ms) | TQ = 4 ms (CS = 1 ms) | Impact / Trade-off |
| :--- | :---: | :---: | :--- |
| **Average Turnaround Time** | 16.25 ms | **12.50 ms** | **TQ = 4 ms** is **23% faster** |
| **Average Waiting Time** | 12.75 ms | **9.00 ms** | **TQ = 4 ms** saves **3.75 ms** waiting |
| **Average Response Time** | **3.75 ms** | 5.75 ms | **TQ = 2 ms** gives **faster first response** |
| **Number of Context Switches** | 7 switches | **4 switches** | **TQ = 4 ms** cuts switches by **43%** |
| **Total CS Overhead** | 7 ms wasted | **4 ms wasted** | **TQ = 4 ms** saves 3 ms wasted CPU |
| **Total Completion Time** | 21 ms | **18 ms** | Workload finishes 3 ms sooner |
| **CPU Efficiency** | 66.67% | **77.78%** | **+11.11%** higher compute efficiency |

---

### Activity 2 Analysis: Balancing Overhead vs. Emergency Response

1. **System Throughput & Overhead Reduction:**
   - Increasing the time quantum from 2 ms to 4 ms reduces the total context switches from **7 to 4**, eliminating **3 ms of overhead**.
   - This boosts CPU efficiency from **66.67% to 77.78%** and completes the entire batch in 18 ms instead of 21 ms.

2. **Latency & Real-Time Emergency Responsiveness:**
   - In a climate emergency centre (SDG 11 & SDG 13), **Response Time** is critical:
     - Under **TQ = 2 ms**, P2 (Air-quality alert) starts receiving CPU at **$t = 3\text{ ms}$**, and P3 (Evacuation route update) starts at **$t = 6\text{ ms}$**.
     - Under **TQ = 4 ms**, P2 must wait until **$t = 5\text{ ms}$**, and P3 must wait until **$t = 10\text{ ms}$** before processing begins.
   - For severe emergency events, delaying evacuation route calculations by an extra 4 ms could delay life-saving alerts.

3. **Engineering Conclusion:**
   - **For throughput and computational efficiency:** **TQ = 4 ms** is strictly superior.
   - **For life-safety emergency systems:** **TQ = 2 ms** (or an intermediate value of 3 ms) is preferred because prompt initial responsiveness outweighs the cost of CPU switching overhead.

---

## 📐 Formulas Used

1. **Turnaround Time (TAT):**
   $$\text{TAT} = \text{Completion Time (CT)} - \text{Arrival Time (AT)}$$

2. **Waiting Time (WT):**
   $$\text{WT} = \text{Turnaround Time (TAT)} - \text{Burst Time (BT)}$$

3. **Response Time (RT):**
   $$\text{RT} = \text{First CPU Start Time} - \text{Arrival Time (AT)}$$

4. **CPU Efficiency (%):**
   $$\text{CPU Efficiency} = \left( \frac{\sum \text{Burst Time}}{\text{Total Schedule Time}} \right) \times 100\%$$

---

## 🚀 How to Run

### Option A: Google Colab (One-Click)
Click the badge below to run the interactive Jupyter Notebook directly in your web browser with zero setup:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/devikaa0010-ops/portfolio-website/blob/main/os-round-robin-sdg-simulation/SDG_Round_Robin_Scheduling_Practical_Activities.ipynb)

### Option B: Local Python CLI
Clone this repository and run the standalone simulation script:
```bash
python round_robin_simulation.py
```

### Option C: Jupyter Notebook
```bash
pip install jupyter pandas matplotlib
jupyter notebook SDG_Round_Robin_Scheduling_Practical_Activities.ipynb
```

---

## 👩‍💻 Author
**Devika Suresh**  
*Master of Computer Applications (MCA)*  
GitHub: [@devikaa0010-ops](https://github.com/devikaa0010-ops)
