from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import MAIN_DISPATCHER, CONFIG_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet, ether_types
from ryu.topology import event
from ryu.topology.api import get_switch,get_link
import networkx as nx
class Controller(app_manager.RyuApp):
    OFP_VERSIONS=[ofproto_v1_3.OFP_VERSION]
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw);self.g=nx.DiGraph();self.hosts={}
    @set_ev_cls(ofp_event.EventOFPSwitchFeatures,CONFIG_DISPATCHER)
    def features(self,e):
        d=e.msg.datapath;p=d.ofproto_parser;o=d.ofproto
        d.send_msg(p.OFPFlowMod(datapath=d,priority=0,match=p.OFPMatch(),instructions=[p.OFPInstructionActions(o.OFPIT_APPLY_ACTIONS,[p.OFPActionOutput(o.OFPP_CONTROLLER,o.OFPCML_NO_BUFFER)])]))
    @set_ev_cls([event.EventSwitchEnter,event.EventLinkAdd,event.EventLinkDelete,event.EventSwitchLeave])
    def update(self,e):
        g=nx.DiGraph();g.add_nodes_from(s.dp.id for s in get_switch(self,None))
        for l in get_link(self,None):g.add_edge(l.src.dpid,l.dst.dpid,port=l.src.port_no,weight=1)
        self.g=g
    @set_ev_cls(ofp_event.EventOFPPacketIn,MAIN_DISPATCHER)
    def packet_in(self,e):
        m=e.msg;d=m.datapath;p=d.ofproto_parser;o=d.ofproto;src=d.id;port=m.match['in_port'];eth=packet.Packet(m.data).get_protocol(ethernet.ethernet)
        if not eth or eth.ethertype==ether_types.ETH_TYPE_LLDP or src not in self.g:return
        transit={v['port'] for _,_,v in self.g.out_edges(src,data=True)}
        if port not in transit:self.hosts[eth.src]=(src,port)
        if eth.dst in self.hosts:
            target,out=self.hosts[eth.dst]
            try:
                path=nx.dijkstra_path(self.g,src,target);ports=[out if len(path)==1 else self.g[src][path[1]]['port']]
            except (nx.NetworkXNoPath,nx.NodeNotFound):return
        else:
            tree=nx.minimum_spanning_tree(self.g.to_undirected());ports=[self.g[src][n]['port'] for n in tree.neighbors(src) if self.g.has_edge(src,n)]
            ports += [x for x in d.ports if x<o.OFPP_MAX and x not in transit]
        actions=[p.OFPActionOutput(x) for x in set(ports) if x!=port]
        if actions:d.send_msg(p.OFPPacketOut(datapath=d,buffer_id=o.OFP_NO_BUFFER,in_port=port,actions=actions,data=m.data))
