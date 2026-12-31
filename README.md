# Multi-UAV Mission Replay

**[Run the interactive simulation](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#mission)** · [Compare planners](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#research) · [Check the results](#verify-the-results)

How much ground can four drones survey while keeping a radio link to base? This replay shows how the **Connectivity-Aware Predictive Trajectory Planner (CAPT)** handles that trade-off. In 20 baseline runs, the team covered **85.67%** of the free cells and maintained **99.88%** mean connectivity.

[![Animated baseline map showing UAV 3 losing contact at step 15 and reconnecting at step 18](docs/mission-preview.gif)](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#mission)

*The first 24 moves of baseline seed 101. UAV 3 loses contact at step 15 and reconnects at step 18. The animation counts cells for this one map. The dashboard also shows averages across 20 runs.*

## Try it

Open the [live replay](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site/#mission) or download the repository, extract it and open [index.html](index.html) in a browser. All trajectories, styles and JavaScript are included. The demo works offline.

| Choose | What to watch |
| --- | --- |
| Baseline · seed 101 | Press **Start**, then **Dropout** and **Recovery** to inspect the temporary loss of contact. |
| UAV failure at step 75 | Compare steps 75 and 76. UAV 4 stays offline. The other three continue the mission. |
| Communication range 8 | Watch drones relay signals through teammates when the base is out of range. |
| Communication range 16 | All 20 runs retain connectivity. There is no dropout to jump to. |

Select **Finish** to jump to move 150. If the current map has no suitable link loss, an event button can show another seed. The seed number appears on the button.

## How the replay works

The four baseline UAVs start near separate corners of a 20 × 20 grid. The white square at (10, 10) is the base. Each drone senses its own cell and the eight surrounding cells. Green drones have a direct or relayed radio path to base. Orange marks an isolated drone.

- **Coverage** counts distinct free cells sensed at least once.
- **Connectivity** is the fraction of active drones that can reach base, averaged from the initial state through the current step.
- **Travel** sums the distance moved by all drones in grid units, including distance travelled before a failure.
- **Loss events** count steps when fewer drones can reach base than at the preceding step.

The map shows one seed. The four dashboard metrics average seeds 100–119. The paths were regenerated from the CAPT simulation model. The browser calculates the metrics from these paths.

## Study results

These are the Table 6 means from *Connectivity-Aware Predictive Trajectory Planner for Multi-UAV Coverage*, a study I co-authored. The baseline uses four UAVs, 25 obstacles and a radio range of 12 grid units. Each experiment changes one setting.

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

The dropdown also includes a **six-UAV simulation**. It is separate from the nine experiments in Table 6.

## Verify the results

From the extracted folder, run the following command with Python 3.8 or later. No extra packages are needed.

```bash
python3 verify_replay.py
```

[The verifier](verify_replay.py) reads the embedded trajectories and recomputes all four metrics independently of the browser. It checks 200 runs and 30,200 grid states for invalid moves, collisions and changes in fleet size. It compares the nine study cases with the embedded Table 6 values to two decimal places. A mismatch returns a nonzero exit code.

---

[Ashutosh Jaiswal](https://ashutosh-jaiswal-robotics.roanforum10.chatgpt.site) · [LinkedIn](https://www.linkedin.com/in/ashutosh-jaiswal-437551317/)
