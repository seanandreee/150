# Lab5 Skeleton

from pox.core import core

import pox.openflow.libopenflow_01 as of

from netaddr import IPAddress, IPNetwork

import pprint

log = core.getLogger()

class Routing (object):
    
  def __init__ (self, connection):
    # Keep track of the connection to the switch so that we can
    # send it messages!
    self.connection = connection

    # This binds our PacketIn event listener
    connection.addListeners(self)

  def do_routing (self, packet, packet_in, port_on_switch, switch_id):
    # port_on_switch - the port on which this packet was received
    # switch_id - the switch which received this packet

    def accept(end_port):
      fm = of.ofp_flow_mod()
      fm.data = packet_in
      fm.match = of.ofp_match.from_packet(packet)
      fm.idle_timeout = 30
      fm.hard_timeout = 400


      fm.actions.append(of.ofp_action_output(port= end_port)) 
      fm.buffer_id = packet_in.buffer_id
      self.connection.send(fm)

      print("Packet Accepted - Flow Table Installed on Switches")

    def drop():
      # Write code for a drop function

      fm = of.ofp_packet_out()
      fm.buffer_id = packet_in.buffer_id
      fm.in_port = packet_in.in_port
      self.connection.send(fm)

      print("Packet Dropped - Flow Table Installed on Switches")

    def icmp_helper(studentcreds):
        if switch_id == 1: #core switch
            if dst in IPNetwork('10.0.1.0/24'): #faculty 
                accept(2)
            elif dst in IPNetwork('10.0.2.2/24'): #student housing lan
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'): #it dept
                accept(4)     
            elif dst in IPNetwork('10.100.100.20/24'): #data center
                drop()
            elif str(ip_header.dstip) == ('10.17.4.20'): #discord
                if studentcreds:
                    accept(9)
                else:
                    drop()
            elif str(ip_header.dstip) in ['10.0.203.6','10.0.198.6', '10.0.198.10']: #internets
                drop()
            else: 
                drop()
        elif switch_id == 2: #faculty switch
            if str(ip_header.dstip) == ('10.0.1.2'):
                accept(21)      
            elif str(ip_header.dstip) == ('10.0.1.3'):
                accept(22)   
            elif str(ip_header.dstip) == ('10.0.1.4'):
                accept(23)   
            else:
                accept(2)
        elif switch_id == 3: #student housing switch
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)
        elif switch_id == 4: #it switch
            if str(ip_header.dstip) == ('10.40.3.30'):
                accept(41)      
            elif str(ip_header.dstip) == ('10.40.3.254'):
                accept(42)   
            else:
                accept(4)
        elif switch_id == 5: #data center switch
            if str(ip_header.dstip) == IPNetwork('10.100.100.2/24'):
                drop()
            else:
                accept(5)

    def tcp_helper(facultycheck, studentcreds):
        if switch_id == 1: #core switch
            if dst in IPNetwork('10.0.1.0/24'): #faculty
                accept(2)
            elif dst in IPNetwork('10.0.2.2/24'): #stu housing
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'): #it dept
                accept(4)     
            elif dst in IPNetwork('10.100.100.20/24'): #data center
                accept(5)
            elif str(ip_header.dstip) == ('10.17.4.20'): #discord
                if studentcreds:
                    accept(9)
                else:
                    drop()
            elif str(ip_header.dstip) == '10.0.203.6':
                accept(6)
            elif str(ip_header.dstip) in ['10.0.198.6', '10.0.198.10']:
                drop()
            else: 
                drop()
        elif switch_id == 2:
            if str(ip_header.dstip) == ('10.0.1.2'):
                accept(21)      
            elif str(ip_header.dstip) == ('10.0.1.3'):
                accept(22)   
            elif str(ip_header.dstip) == ('10.0.1.4'):
                accept(23)   
            else:
                accept(2)
        elif switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)
        elif switch_id == 4:
            if str(ip_header.dstip) == ('10.40.3.30'):
                accept(41)      
            elif str(ip_header.dstip) == ('10.40.3.254'):
                accept(42)   
            else:
                accept(4)
        elif switch_id == 5:
            if str(ip_header.dstip) == ('10.100.100.2'):
                if facultycheck:
                    accept(51)
                else:
                    drop()      
            elif str(ip_header.dstip) == ('10.100.100.20'):
                accept(52)   
            elif str(ip_header.dstip) == ('10.100.100.56'):
                accept(53)   
            else:
                accept(5)

    def udp_helper(studentcreds):
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                accept(2)
            elif dst in IPNetwork('10.0.2.2/24'):
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'):
                accept(4)     
            elif dst in IPNetwork('10.100.100.20/24'):
                accept(5)
            elif str(ip_header.dstip) == ('10.17.4.20'):
                if studentcreds:
                    accept(9)
                else:
                    drop()
            elif str(ip_header.dstip) in ['10.0.203.6', '10.0.198.6', '10.0.198.10']:
                drop()
            else: 
                drop()
        if switch_id == 2:
            if str(ip_header.dstip) == ('10.0.1.2'):
                accept(21)      
            elif str(ip_header.dstip) == ('10.0.1.3'):
                accept(22)   
            elif str(ip_header.dstip) == ('10.0.1.4'):
                accept(23)   
            else:
                accept(2)
        if switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)
        if switch_id == 4:
            if str(ip_header.dstip) == ('10.40.3.30'):
                accept(41)      
            elif str(ip_header.dstip) == ('10.40.3.254'):
                accept(42)   
            else:
                accept(4)
        if switch_id == 5:
            if str(ip_header.dstip) == ('10.100.100.2'):
                accept(51)      
            elif str(ip_header.dstip) == ('10.100.100.20'):
                accept(52)   
            elif str(ip_header.dstip) == ('10.100.100.56'):
                accept(53)   
            else:
                accept(5)

    if packet.find('arp'):
      fm = of.ofp_packet_out()
      fm.data = packet_in
      fm.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
      self.connection.send(fm)
      print("ARP Packet Flood")

    if packet.find('icmp'):
      ip_header = packet.find('ipv4')
      if not ip_header:
        ip_header = packet.find('ipv6')
      src = IPNetwork(str(ip_header.srcip))
      dst = IPNetwork(str(ip_header.dstip))
        
      if (src in IPNetwork('10.0.1.2/24')): #faculty lan
        icmp_helper(False)
      elif (src in IPNetwork('10.0.2.2/24')): #student housing lan
        icmp_helper(True)
      elif (src in IPNetwork('10.40.3.30/24')): #it dept lan
        icmp_helper(False)
      elif (src in IPNetwork('10.100.100.2/24')): #uni data center
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                drop()
            elif dst in IPNetwork('10.0.2.2/24'):
                drop()
            elif dst in IPNetwork('10.40.3.30/24'):
                drop()     
            elif dst in IPNetwork('10.100.100.20/24'):
                accept(5)
            elif str(ip_header.dstip) in ['10.0.203.6', '10.0.198.6', '10.0.198.10']:
                drop()
        elif switch_id == 5:
            if str(ip_header.dstip) == ('10.100.100.2'):
                accept(51)      
            elif str(ip_header.dstip) == ('10.100.100.20'):
                accept(52)   
            elif str(ip_header.dstip) == ('10.100.100.56'):
                accept(53)   
            else:
                drop()
      elif(src in IPNetwork('10.17.4.0/24')):
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                drop() 
            elif dst in IPNetwork('10.0.2.2/24'):
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'):
                drop()     
            elif dst in IPNetwork('10.100.100.20/24'):
                drop()
            elif str(ip_header.dstip) == ('10.17.4.20'):
                accept(9)
            elif str(ip_header.dstip) in ['10.0.203.6','10.0.198.6', '10.0.198.10']:
                drop()
            else: 
                drop()
        elif switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)
 
    if packet.find('tcp'):
      ip_header = packet.find('ipv4')
      if not ip_header:
        ip_header = packet.find('ipv6')
      src = IPNetwork(str(ip_header.srcip))
      dst = IPNetwork(str(ip_header.dstip))
      if (src in IPNetwork('10.0.1.2/24')): #faculty lan
        tcp_helper(True, False)
      elif (src in IPNetwork('10.0.2.2/24')): #student housing lan
        tcp_helper(False, True)
      elif (src in IPNetwork('10.40.3.30/24')): #it dept lan
        tcp_helper(False, False)
      elif (src in IPNetwork('10.100.100.2/24')): #uni data center
        tcp_helper(False, False)
      elif str(ip_header.srcip) == '10.0.203.6': #trustedpc
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                accept(2)
            elif dst in IPNetwork('10.0.2.2/24'):
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'):
                accept(4)     
            elif dst in IPNetwork('10.100.100.20/24'):
                accept(5)
            elif str(ip_header.dstip) == '10.0.203.6':
                accept(6)
            elif str(ip_header.dstip) == '10.0.198.10':
                accept(7)
            elif str(ip_header.dstip) == '10.0.198.6':
                accept(8)
        elif switch_id == 2:
            if str(ip_header.dstip) == ('10.0.1.2'):
                accept(21)      
            elif str(ip_header.dstip) == ('10.0.1.3'):
                accept(22)   
            elif str(ip_header.dstip) == ('10.0.1.4'):
                accept(23)   
            else:
                accept(2)
        elif switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)
        elif switch_id == 4:
            if str(ip_header.dstip) == ('10.40.3.30'):
                accept(41)      
            elif str(ip_header.dstip) == ('10.40.3.254'):
                accept(42)   
            else:
                accept(4)
        elif switch_id == 5:
            if str(ip_header.dstip) == ('10.100.100.2'):
                drop()     
            elif str(ip_header.dstip) == ('10.100.100.20'):
                accept(52)   
            elif str(ip_header.dstip) == ('10.100.100.56'):
                accept(53)   
            else:
                accept(5)
      elif(src in IPNetwork('10.17.4.0/24')):
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                drop() 
            elif dst in IPNetwork('10.0.2.2/24'):
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'):
                drop()     
            elif dst in IPNetwork('10.100.100.20/24'):
                drop()
            elif str(ip_header.dstip) == ('10.17.4.20'):
                accept(9)
            elif str(ip_header.dstip) in ['10.0.203.6','10.0.198.6', '10.0.198.10']:
                drop()
            else: 
                drop()
        elif switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)

    if packet.find('udp'):
      ip_header = packet.find('ipv4')
      if not ip_header:
        ip_header = packet.find('ipv6')
      src = IPNetwork(str(ip_header.srcip))
      dst = IPNetwork(str(ip_header.dstip))
      if (src in IPNetwork('10.0.1.2/24')): #faculty lan
        udp_helper(False)
      elif (src in IPNetwork('10.0.2.2/24')): #student housing lan
        udp_helper(True)
      elif (src in IPNetwork('10.40.3.30/24')): #it dept lan
        udp_helper(False)
      elif (src in IPNetwork('10.100.100.2/24')): #uni data center
        udp_helper(False)
      elif(src in IPNetwork('10.17.4.0/24')):
        if switch_id == 1:
            if dst in IPNetwork('10.0.1.0/24'):
                drop() 
            elif dst in IPNetwork('10.0.2.2/24'):
                accept(3)
            elif dst in IPNetwork('10.40.3.30/24'):
                drop()     
            elif dst in IPNetwork('10.100.100.20/24'):
                drop()
            elif str(ip_header.dstip) == ('10.17.4.20'):
                accept(9)
            elif str(ip_header.dstip) in ['10.0.203.6','10.0.198.6', '10.0.198.10']:
                drop()
            else: 
                drop()
        elif switch_id == 3:
            if str(ip_header.dstip) == ('10.0.2.2'):
                accept(31)      
            elif str(ip_header.dstip) == ('10.0.2.3'):
                accept(32)   
            elif str(ip_header.dstip) == ('10.0.2.40'):
                accept(33)   
            else:
                accept(3)

    if not (packet.find('arp') or packet.find('icmp') or packet.find('tcp') or packet.find('udp')):
        drop()  
        
    #Rule 1: ICMP traffic is forwarded only between the Student Housing LAN, Faculty LAN and IT Department subnets or between devices that are on the same subnet.
    #Rule 2: TCP traffic is forwarded only between the University Data Center, IT Department, Faculty LAN, Student Housing LAN, trustedPC, or between devices that are on the same subnet; however, only the Faculty LAN may access the exam server.
    #Rule 3: UDP traffic is forwarded only between the University Data Center, IT Department, Faculty LAN, Student Housing LAN, or between devices that are on the same subnet
    #Rule 4: All other traffic should be dropped.


    # Your code here
    #pass


  def _handle_PacketIn (self, event):
    """
    Handles packet in messages from the switch.
    """
    packet = event.parsed # This is the parsed packet data.
    if not packet.parsed:
      log.warning("Ignoring incomplete packet")
      return

    packet_in = event.ofp # The actual ofp_packet_in message.
    self.do_routing(packet, packet_in, event.port, event.dpid)

def launch ():
  """
  Starts the component
  """
  def start_switch (event):
    log.debug("Controlling %s" % (event.connection,))
    Routing(event.connection)
  core.openflow.addListenerByName("ConnectionUp", start_switch)