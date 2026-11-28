# Architecture

![SDN topology: four switches, RYU controller and 30 hosts](sdn-topology.svg)

```text
                  RYU controller
                 (OpenFlow 1.3)
                        |
Hosts 1-15 ----------- S1
                      /  \
                    S2    S3
                      \  /
                       S4 -------- Hosts 16-30
```

The controller manages all four switches. Solid data links form a redundant diamond topology.

Shortest-path controller and topology implemented; traffic-aware balancing and runtime validation pending.
