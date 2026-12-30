# Task A4 – Design a Reliable Campus Network

- **Course:** CSA07 (`CSA0712`) – Computer Networks | Assignment 1 – CO1
- **Session:** Session #8 (Wed 2026-12-30, 09:30–11:00)
- **Student:** Srikrishna P (`192511435`)
- **Marks:** 4 Marks | **Bloom’s Level:** K5 – Evaluate

---

## A4.1 – Design the Logical and Physical Layout (2 Marks)

### 1. Hierarchical Campus Architecture Overview

The proposed design uses a **three-tier hierarchical switched topology (Access → Distribution → Core)** centred on the **Data Centre**, spanning **all campus locations** from the case study:
1. **Administrative Block** (500 m from Data Centre) — office PCs, printers, Admin Wi-Fi APs.
2. **Engineering Block (Laboratories)** — multi-lab 40-PC pods, printers, lab servers, Wi-Fi APs.
3. **Library** (300 m from Data Centre) — staff/catalog PCs, printers, dense Wi-Fi 6 APs for students.
4. **Digital-Learning Centre (DLC)** — smart-classroom PCs, AV endpoints, dense Wi-Fi 6 APs.
5. **Student Hostels 1 & 2** — corridor/floor Wi-Fi 6 APs + study-room wired drops.
6. **Data Centre (Core & Server Farm)** — redundant **Layer-3 Core/Distribution Switch Pair**, **Perimeter Router + Firewall → ISP WAN**, Servers (DNS, DHCP, File/LMS, AAA), Wireless LAN Controller (WLC), and Network Management System (NMS).

![Logical and Physical Campus Network Topology](./campus_network_topology.png)

### 2. Proposed VLAN, Addressing & Media Allocation Plan

*(Proposed logical plan for design clarity; actual campus IPs may differ.)*

| Location / Zone | VLAN | Proposed Subnet | Gateway (L3 Core SVI) | Access Medium (Inside Bldg) | Backbone Link to DC Core |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Administrative Block** | 10 | `10.10.10.0/24` | `10.10.10.1` | Cat 6 UTP (1G) + Wi-Fi 6 | Dual 10G SMF OS2 (500 m) |
| **Engineering Block (Labs)** | 20–29 | `10.10.20.0/22` | `10.10.20.1` | Cat 6 UTP (1G, 48-p PoE+ switches) | Dual 10G SMF OS2 (LACP) |
| **Library** | 30 | `10.10.30.0/23` | `10.10.30.1` | Wired Cat 6 + Dense Wi-Fi 6 | Dual 10G SMF OS2 (300 m) |
| **Digital-Learning Centre** | 40 | `10.10.40.0/24` | `10.10.40.1` | Cat 6 UTP + Wi-Fi 6 (AV/Smart) | Dual 10G SMF OS2 |
| **Student Hostels 1 & 2** | 50 / 51 | `10.10.50.0/23` & `.52.0/23` | `.50.1` / `.52.1` | Managed Wi-Fi 6 + study drops | Dual 10G SMF OS2 (diverse ducts) |
| **Data Centre Servers** | 100 | `10.10.100.0/24` | `10.10.100.1` | Cat 6A / Twinax / MMF (10G) | Direct redundant 10G Core |
| **Network Mgmt / Printers** | 99 / 90 | `10.10.99.0/24` / `.90.0/24` | `.99.1` / `.90.1` | Isolated VLAN on access ports | Core routed with ACLs |

### 3. Expansion, Fault Isolation & Centralised Management

- **Scalability:** Modular access switches (leave ~20–25% spare ports per closet) and `/23`–`/22` subnets allow adding new labs/devices effortlessly; SMF OS2 trunks upgrade from 10G → 40G/100G simply by swapping SFP optics.
- **Fault Isolation & Resilience:** Per-building VLANs contain broadcast storms; **RSTP / LACP dual-homed uplinks** to a **dual Layer-3 Core pair** ensure a single fibre cut or switch failure does not isolate any block.
- **Centralised Management:** Dedicated Management VLAN (`99`), **WLC** for zero-touch AP channel/power tuning (fixes crowded Wi-Fi instability), plus **SNMPv3 / Syslog / NetFlow NMS** for proactive bottleneck alerts.

---

## A4.2 – Analyse Addressing and Interface Settings (2 Marks)

### 1. Subnet Membership & Configuration Error Analysis

Given:
- **Lab PC:** `192.168.10.25/24` (mask `255.255.255.0`), gateway `192.168.10.1`, DNS `192.168.10.10`
- **Printer:** `192.168.20.50/24` (mask `255.255.255.0`)

1. **Are PC and Printer in the same subnet?**
   - PC network address: `192.168.10.25 & 255.255.255.0` = **`192.168.10.0/24`** (usable hosts `192.168.10.1` – `.254`).
   - Printer network address: `192.168.20.50 & 255.255.255.0` = **`192.168.20.0/24`** (usable hosts `192.168.20.1` – `.254`).
   - **Verdict:** **NO — different subnets.** Communication between them requires a **router or Layer-3 switch** with interfaces/SVIs on both subnets.
2. **Role of Key Parameters:**
   - **Subnet Mask (`255.255.255.0` / `/24`):** Splits the 32-bit IPv4 address into network prefix (`192.168.10`) and host portion (`.25`), enabling the PC to decide whether a destination is **local (direct ARP)** or **remote (send to gateway)**.
   - **Default Gateway (`192.168.10.1`):** Router/L3 switch IP inside the *same local subnet* that forwards packets destined for any remote subnet or the Internet.
   - **DNS Server (`192.168.10.10`):** Resolves human-readable hostnames (e.g., `lms.campus.edu`, `printer1.lab`) into IP addresses.
3. **Misconfiguration (`PC = 192.168.10.25/24`, Gateway = `192.168.20.1`):**
   - **`192.168.20.1` is outside the PC’s local subnet `192.168.10.0/24`!**
   - Because ARP only works on the local broadcast domain, the PC cannot resolve a Layer-2 MAC for `192.168.20.1`. Hosts inside `192.168.10.0/24` remain reachable, **but all off-subnet traffic (printer `192.168.20.50`, servers in other VLANs, Internet) fails.**

### 2. Complete the Code (`subnet_check.py`)

Template completed with only `TODO 1` replaced (original structure preserved):

```python
"""Basic IPv4 subnet membership check."""
import ipaddress

def same_subnet(ip1, prefix1, ip2, prefix2):
    n1 = ipaddress.ip_network(f"{ip1}/{prefix1}", strict=False)
    n2 = ipaddress.ip_network(f"{ip2}/{prefix2}", strict=False)
    return n1 == n2

tests = [("192.168.10.25", 24, "192.168.10.50", 24),
         ("192.168.10.25", 24, "192.168.20.50", 24),
         ("10.1.4.8", 16, "10.1.9.2", 16)]

for a, p, b, q in tests:
    print(f"{a}/{p} and {b}/{q} -> {same_subnet(a,p,b,q)}")
```

**Captured Python 3.14.0 Output** (see [`subnet_check_output.txt`](./subnet_check_output.txt)):

```text
192.168.10.25/24 and 192.168.10.50/24 -> True
192.168.10.25/24 and 192.168.20.50/24 -> False
10.1.4.8/16 and 10.1.9.2/16 -> True
```

**Required Modification Test** (second address in first test changed to `192.168.11.50`):

```text
192.168.10.25/24 and 192.168.11.50/24 -> False
```

**Why subnet-aware comparison beats text/first-three-octet comparison:**
- `ipaddress.ip_network(..., strict=False)` performs exact **bitwise masking with the prefix length** and checks both network address *and* prefix match.
- Comparing only the first three octets **fails completely** on non-`/24` networks: e.g., `10.1.4.8/16` and `10.1.9.2/16` share the same `/16` network (`10.1.0.0/16` → `True`) despite different third octets; conversely, `192.168.10.10/25` and `192.168.10.200/25` share the first three octets yet lie in **different** `/25` subnets (`192.168.10.0/25` vs `192.168.10.128/25` → `False`).

---

## Alternative Concept Analysis: Static IPv4 vs. DHCP for 600 Campus Computers

| Measure | Manual Static IPv4 (600 PCs) | DHCP + Reservations (Hybrid Policy) |
| :--- | :--- | :--- |
| **Configuration Effort** | **Very High** (manual IP, mask, gateway, DNS on 600 PCs; painful re-numbering) | **Very Low** (centralised pools, automatic updates) |
| **Address Conflicts** | High risk of duplicate IPs from human spreadsheet errors | Very low (server tracks leases + ICMP conflict check) |
| **Troubleshooting & Mobility** | Hard to audit; breaks when laptops move between VLANs | Easy lease lookup/logs; seamless roaming across buildings |
| **Availability / SPOF** | Works without DHCP server | Requires **redundant DHCP failover pair** + **IP Helper / DHCP relay** across VLANs |
| **Suitability for Servers / Printers** | Excellent (fixed predictable IP) | Use **DHCP Reservations** (printers) or **Static** (core infra/servers) |

**Recommended Campus Addressing Policy:**
- **Static IPv4:** Routers/L3 switch SVIs, access/distribution switches, firewall, AP management interfaces, WLC, and Data Centre servers (DNS, DHCP, LMS, file server).
- **DHCP Reservations (MAC-bound):** Network printers, instructor podium PCs, and key CCTV/monitoring endpoints (predictable IP + central changeability).
- **Dynamic DHCP:** All 600 student/staff desktop computers and 250+ mobile Wi-Fi devices (deployed with dual failover DHCP servers and `ip helper-address` relay per VLAN).
