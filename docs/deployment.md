# Deployment guide

Use a disposable Linux VM. Install Mininet and Open vSwitch. RYU 4.34 is legacy; use a compatible Python 3.9 environment if system Python is incompatible. Start controller with link discovery, then topology.py as root in a separate terminal. Wait for discovery before sending traffic. Controller uses unit-weight Dijkstra and spanning-tree flooding.

```bash
sudo apt install -y mininet openvswitch-switch python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install 'setuptools<58' wheel
pip install 'eventlet==0.30.2' 'ryu==4.34' networkx --no-build-isolation
ryu-manager --observe-links --ofp-tcp-listen-port 6653 controller.py
# Separate terminal: sudo python3 topology.py
```

Record OS, dependency versions and actual results. Run one VM lab at a time on the M1 16 GB Mac.
