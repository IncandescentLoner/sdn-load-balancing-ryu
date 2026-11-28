# SDN Shortest-Path Routing

Reconstructed educational portfolio project; not original employer or university code.

## Architecture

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

## Quick start

```bash
sudo apt install -y mininet openvswitch-switch python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install 'setuptools<58' wheel
pip install 'eventlet==0.30.2' 'ryu==4.34' networkx --no-build-isolation
ryu-manager --observe-links --ofp-tcp-listen-port 6653 controller.py
# Separate terminal: sudo python3 topology.py
```

## Engineering documentation

- [Architecture](docs/architecture.md)
- [Detailed deployment guide](docs/deployment.md)
- [Validation and troubleshooting](docs/validation.md)

## Implementation status

Shortest-path controller and topology implemented; traffic-aware balancing and runtime validation pending.

Use only authorized lab environments. No production or measured performance claims.
