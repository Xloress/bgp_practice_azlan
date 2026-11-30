# BGP Multi-AS and OSPF Multi-Area Infrastructure Practice

This repository contains documentation and configurations for a BGP and OSPF practical project conducted at Polban, focusing on multi-AS and multi-area routing.

---

## 📌 Abstract & Project Workflow

This project demonstrates the implementation of **BGP (iBGP/eBGP)** and **OSPF multi-area** routing in a simulated enterprise network environment. The project is divided into:

1. **Design Phase**: Topology design and protocol configuration.
2. **Implementation Phase**: Configuring routers and switches using Cisco IOS.
3. **Verification Phase**: Testing connectivity, redundancy, and failover mechanisms.

---

## 🔬 Technical Specifications

- **Protocols Used**: BGP (iBGP, eBGP), OSPF (Multi-Area)
- **Devices Involved**: Cisco Routers (R1-R16), Switches (MLS1-MLS8)
- **Topology**: Multi-AS with four sites (Banjarmasin, Denpasar, Semarang, Bandung)
- **Key Features**: OSPF virtual links, BGP redistribution, VLAN segmentation

---

## 🗺️ Network Topology

![Network Topology](assets/topology/topologi_jaringan.jpg)
*Multi-AS topology with OSPF multi-area and BGP peering.*

---

## 📂 Repository Structure

```
├── docs/                  # Official documents (reports, tutorials)
├── configs/               # Device configurations (routers, switches)
│   └── konfigurasi_bandung.txt  # Bandung site configurations
├── assets/                # Images, graphs, and supporting media
│   ├── topology/          # Topology diagrams
│   │   └── topologi_jaringan.jpg  # Network topology diagram
│   └── verification/       # Lab verification proofs
├── calculations/         # Calculation scripts or simulations (optional)
├── README.md              # Main repository documentation
└── LICENSE               # MIT License
```

---

## 🛠️ Key Configurations

### Bandung Site (AS 65114) Configuration

```
! Router R12 (ASBR) Configuration
router bgp 65114
 neighbor 10.0.19.2 remote-as 65113
 neighbor 10.0.19.2 ebgp-multihop 2
 neighbor 10.0.19.2 update-source Loopback0
 address-family ipv4
  neighbor 10.0.19.2 activate
  redistribute ospf 14 match internal external 1 external 2
 exit-address-family

! Router R14 (ABR) Configuration
router ospf 14
 router-id 192.168.0.14
 log-adjacency-changes
 network 192.168.17.0 0.0.0.255 area 0
 network 192.168.18.0 0.0.0.255 area 0
 area 1 virtual-link 10.255.0.15
 area 1 virtual-link 10.255.0.16
 area 2 stub no-summary
 network 192.168.19.0 0.0.0.255 area 2
 network 192.168.20.0 0.0.0.255 area 2
```

---

## 📖 Replication Guide

To replicate this project:
1. Set up a Cisco router/switch lab or use a simulator like PNETLab.
2. Configure the routers and switches according to the provided configurations.
3. Verify the OSPF adjacency and BGP peering using the following commands:
   ```
   show ip ospf neighbor
   show ip bgp summary
   ```

---

## 📸 Gallery of Images

![Network Topology Diagram](assets/topology/topologi_jaringan.jpg)
*Multi-AS topology diagram with OSPF multi-area and BGP peering.*

---

## References

- [Cisco OSPF Documentation](https://www.cisco.com/c/en/us/td/docs/ios/ios-xe/iproute_ospf/configuration/xe-3s/iro-xe-3s-book/iro-bgp.html)
- [BGP Best Practices](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_bgp/configuration/xe-3s/irg-xe-3s-book/irg-bgp.html)
- [PNETLab Simulation Guide](https://pnetlab.com/)
