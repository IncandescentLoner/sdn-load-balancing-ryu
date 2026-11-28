# SDN Shortest-Path Routing

Reconstructed educational portfolio project; not original employer or university code.

## Architecture

![SDN topology: four switches, RYU controller and 30 hosts](docs/sdn-topology.svg)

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
