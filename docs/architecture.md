# Architecture

```mermaid
flowchart TD
 R[RYU controller] -. OpenFlow 1.3 .-> S1
 R -.-> S2
 R -.-> S3
 R -.-> S4
 H1[Hosts 1 to 15] --- S1
 S1 --- S2
 S1 --- S3
 S2 --- S4
 S3 --- S4
 S4 --- H2[Hosts 16 to 30]
```

Shortest-path controller and topology implemented; traffic-aware balancing and runtime validation pending.
