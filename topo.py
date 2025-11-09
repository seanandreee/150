#!/usr/bin/python
"""
Lab 6 Topology – Revised to avoid interface conflicts

This topology uses the 10.x.x.x addressing scheme expected by your controller.
It maps switches as follows (controller’s expected switch_id values):
  - s1 (dpid "0000000000000001"): Core switch.
  - s2 (dpid "0000000000000002"): Faculty LAN switch (switch_id == 2)
  - s3 (dpid "0000000000000003"): Student Housing switch (switch_id == 3)
  - s4 (dpid "0000000000000004"): IT Department switch (switch_id == 4)
  - s5 (dpid "0000000000000005"): Data Center switch (switch_id == 5)

Core switch (s1) fixed port assignments (as expected by your controller, with one change):
  - Port 2 → Faculty (s2)
  - Port 3 → Student Housing (s3)
  - Port 4 → IT Department (s4)
  - Port 9 → Data Center (s5)  <-- Note: Changed from 5 to 9 to avoid conflict.
  - Ports 6, 7, 8 → Internet hosts

IP addresses:
  Faculty LAN (s2): 10.0.1.0/24
      • facultyWS: 10.0.1.2/24
      • printer:   10.0.1.3/24
      • facultyPC: 10.0.1.4/24
  Student Housing (s3): 10.0.2.0/24
      • studentPC1: 10.0.2.2/24
      • studentPC2: 10.0.2.3/24
      • labWS:      10.0.2.40/24
  IT Department (s4): 10.40.3.0/24
      • itWS:     10.40.3.30/24
      • itBackup: 10.40.3.254/24
  Data Center (s5): 10.100.100.0/24
      • webServer:  10.100.100.2/24
      • examServer: 10.100.100.20/24
      • dnsServer:  10.100.100.56/24
  Internet hosts (attached to s1): /32 addresses
      • trustedPC:  10.0.203.6/32
      • trustedPC2: 10.0.198.6/32
      • guest:      10.0.198.10/32
"""

from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI

class Lab6Topo(Topo):
    def __init__(self):
        Topo.__init__(self)

        # Core switch (s1)
        core = self.addSwitch('s1', dpid="0000000000000001")

        # Departmental switches:
        # s2: Faculty LAN (switch_id == 2)
        faculty = self.addSwitch('s2', dpid="0000000000000002")
        # s3: Student Housing (switch_id == 3)
        student = self.addSwitch('s3', dpid="0000000000000003")
        # s4: IT Department (switch_id == 4)
        it = self.addSwitch('s4', dpid="0000000000000004")
        # s5: Data Center (switch_id == 5)
        dc = self.addSwitch('s5', dpid="0000000000000005")

        # Connect departmental switches to core with fixed ports:
        # Core port 2 → Faculty (s2)
        self.addLink(core, faculty, port1=2, port2=1)
        # Core port 3 → Student Housing (s3)
        self.addLink(core, student, port1=3, port2=1)
        # Core port 4 → IT Department (s4)
        self.addLink(core, it, port1=4, port2=1)
        # Core port 9 → Data Center (s5)
        # Use explicit interface names to help avoid conflicts.
        self.addLink(core, dc, port1=9, port2=1, intfName1='s1-dc', intfName2='s5-dc')

        # Faculty LAN hosts (attached to s2): 10.0.1.x
        facultyWS = self.addHost('facultyWS', ip='10.0.1.2/24', mac='00:00:00:00:01:02')
        printer   = self.addHost('printer',   ip='10.0.1.3/24', mac='00:00:00:00:01:03')
        facultyPC = self.addHost('facultyPC', ip='10.0.1.4/24', mac='00:00:00:00:01:04')
        self.addLink(facultyWS, faculty, port2=2)
        self.addLink(printer,   faculty, port2=3)
        self.addLink(facultyPC, faculty, port2=4)

        # Student Housing hosts (attached to s3): 10.0.2.x
        studentPC1 = self.addHost('studentPC1', ip='10.0.2.2/24', mac='00:00:00:00:02:02')
        studentPC2 = self.addHost('studentPC2', ip='10.0.2.3/24', mac='00:00:00:00:02:03')
        labWS      = self.addHost('labWS',      ip='10.0.2.40/24', mac='00:00:00:00:02:40')
        self.addLink(studentPC1, student, port2=2)
        self.addLink(studentPC2, student, port2=3)
        self.addLink(labWS,      student, port2=4)

        # IT Department hosts (attached to s4): 10.40.3.x
        itWS     = self.addHost('itWS',     ip='10.40.3.30/24', mac='00:00:00:00:03:30')
        itBackup = self.addHost('itBackup', ip='10.40.3.254/24', mac='00:00:00:00:03:fe')
        self.addLink(itWS,     it, port2=2)
        self.addLink(itBackup, it, port2=3)

        # Data Center hosts (attached to s5): 10.100.100.x
        webServer  = self.addHost('webServer',  ip='10.100.100.2/24', mac='00:00:00:00:04:02')
        examServer = self.addHost('examServer', ip='10.100.100.20/24', mac='00:00:00:00:04:20')
        dnsServer  = self.addHost('dnsServer',  ip='10.100.100.56/24', mac='00:00:00:00:04:56')
        self.addLink(webServer,  dc, port2=2)
        self.addLink(examServer, dc, port2=3)
        self.addLink(dnsServer,  dc, port2=4)

        # Internet hosts (attached directly to core s1): /32 addresses
        trustedPC  = self.addHost('trustedPC',  ip='10.0.203.6/32', mac='00:00:00:00:ff:06')
        trustedPC2 = self.addHost('trustedPC2', ip='10.0.198.6/32', mac='00:00:00:00:ff:07')
        guest      = self.addHost('guest',      ip='10.0.198.10/32', mac='00:00:00:00:ff:08')
        self.addLink(trustedPC,  core, port1=6)
        self.addLink(trustedPC2, core, port1=7)
        self.addLink(guest,      core, port1=8)

topos = { 'lab6topo': (lambda: Lab6Topo()) }

if __name__ == '__main__':
    topo = Lab6Topo()
    net = Mininet(topo=topo, controller=RemoteController('c0', ip='127.0.0.1', port=6633))
    net.start()
    CLI(net)
    net.stop()
