# Multi-UAV Mission Replay

[Open the interactive replay](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#mission) · [Explore the study and planner comparisons](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#research)

How much of a search area can a drone team cover while staying connected to its base? This browser replay shows the **Connectivity-Aware Predictive Trajectory Planner (CAPT)** on a 20 × 20 grid. It uses regenerated simulation paths from the study *Connectivity-Aware Predictive Trajectory Planner for Multi-UAV Coverage*.

## Run it locally

Download the repository, extract it and open [index.html](index.html) in a modern browser. The file includes the HTML, CSS, JavaScript and trajectories. It works offline without a server or package installation.

1. Choose a scenario and map seed, then press **Start**. Drag the timeline to inspect any of the 150 moves.
2. Try **UAV failure at step 75**. Use **Dropout** and **Recovery** to compare steps 75 and 76. UAV 4 stays offline while the three remaining UAVs continue.
3. Select **Finish** to see the final means. Change the seed to compare maps for the same experiment.

## Read the map

In the baseline, four UAVs start near separate corners. The white square at (10, 10) is the fixed base. Green UAVs can reach it directly or through another UAV. Orange marks an isolated UAV. A shortcut may display a different seed when the selected run has no link loss.

The grid shows **one run**. The four metrics average **20 runs** per scenario, using seeds 100–119. Coverage counts free cells sensed at least once. Connectivity measures the fraction of active UAVs that can reach the base, averaged over the states so far. Travel sums the team's distance in grid units. A loss event occurs when fewer UAVs can reach the base than at the preceding step.

## Study results

The baseline uses four UAVs, 25 obstacles and a communication range of 12 grid units. Each other row changes one setting. These are the final means reported in Table 6.

| Scenario | Coverage | Connectivity | Travel | Loss events |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 85.67% | 99.88% | 204.23 | 0.35 |
| UAV failure at step 75 | 87.09% | 99.88% | 219.75 | 1.35 |
| 10 obstacles | 86.65% | 99.83% | 253.43 | 0.40 |
| 50 obstacles | 86.09% | 99.90% | 243.44 | 0.35 |
| Communication range 8 | 84.00% | 96.18% | 242.19 | 3.05 |
| Communication range 16 | 87.92% | 100.00% | 183.10 | 0.00 |
| 3 UAVs | 79.29% | 99.91% | 216.28 | 0.40 |
| 5 UAVs | 86.80% | 99.93% | 241.09 | 0.25 |
| 8 UAVs | 91.72% | 99.93% | 215.96 | 0.35 |

The **6 UAVs** option is an additional simulation outside Table 6. The replay computes metrics from the embedded paths. It does not run the Python planner or use flight telemetry.

[Ashutosh Jaiswal](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site) · Robotics and Automation
