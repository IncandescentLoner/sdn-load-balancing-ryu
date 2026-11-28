# SDN shortest-path controller

Reconstructed portfolio lab; not original employer or university code. Use a disposable Ubuntu ARM64 VM.

```sh
sudo apt install -y mininet openvswitch-switch python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install 'setuptools<58' wheel
pip install 'eventlet==0.30.2' 'ryu==4.34' networkx --no-build-isolation
ryu-manager --observe-links --ofp-tcp-listen-port 6653 controller.py
```

Legacy RYU dependencies may require Python 3.9. Installation not verified. In another terminal run sudo python3 topology.py. Wait for discovery, then test pingall, iperf h1 h30, link s1 s2 down, and repeat. Cleanup: sudo mn -c.

30-host topology with Dijkstra shortest-path routing and spanning-tree flooding; not traffic-aware load balancing. Runtime validation pending; no throughput claims.
