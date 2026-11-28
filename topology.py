from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI
net=Mininet(controller=None,switch=OVSSwitch,autoSetMacs=True)
net.addController('c0',controller=RemoteController,ip='127.0.0.1',port=6653)
s=[net.addSwitch('s%d'%i,protocols='OpenFlow13') for i in range(1,5)]
for a,b in [(0,1),(1,3),(0,2),(2,3)]: net.addLink(s[a],s[b])
for i in range(30): net.addLink(net.addHost('h%d'%(i+1)),s[0 if i<15 else 3])
try: net.start(); CLI(net)
finally: net.stop()
