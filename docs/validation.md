# Validation and troubleshooting

Expected checks only; no measured results claimed.

| Scenario | Expected evidence | Verification |
|---|---|---|
| Discovery | Four switches and redundant links | mininet> net |
| Connectivity | Host pairs reachable | mininet> pingall |
| Throughput | Record measured result | mininet> iperf h1 h30 |
| Failover | Compare packet loss before and after | mininet> link s1 s2 down |

## Troubleshooting

Check sudo ovs-vsctl show and controller logs for connection errors. Confirm TCP 6653 and OpenFlow13. Restore failed link with link s1 s2 up. Run sudo mn -c after exit. Dijkstra with unit weights is shortest-hop routing, not utilization-aware balancing. Future work: port statistics, EWMA utilization, weighted paths and hysteresis.

## Evidence template

- Date and environment:
- Software versions:
- Command and actual output:
- Pass/fail and reason:
- Remediation and retest:
