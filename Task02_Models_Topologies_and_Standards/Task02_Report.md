# Task A2 – Select the Network Model, Topology and Standards

- **Course:** CSA07 (`CSA0712`) – Computer Networks | Assignment 1 – CO1
- **Sessions:** Sessions #5–#6 (Mon 2026-12-28)
- **Student:** Srikrishna P (`192511435`)
- **Marks:** 5 Marks | **Bloom’s Level:** K5 – Evaluate

---

## A2.1 – Compare Network Topologies (2 Marks)

### 1. Topology Comparison & Failure Impact

| Topology | Single Cable Failure | Central-Device Failure | Fault Isolation | Scalability | Cabling Complexity | Performance | Cost |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Bus** | Breaks backbone; **can bring down entire segment** (reflection/open end) | N/A (passive backbone; terminator fault breaks all) | Poor (hard to locate break) | Poor (degrades rapidly) | Lowest (single cable) | Low (shared medium, collisions) | Lowest |
| **Star** | Affects **only 1 host** connected to that drop | **Entire star goes offline** (mitigated by stack/spare switch) | Excellent (isolate per port) | High (add switch ports) | Moderate (home-run to switch) | High (switched full-duplex) | Moderate |
| **Ring** | **Breaks basic single ring** (unless dual-ring/protection like RPR/FDDI) | Node/relay failure halts ring unless bypassed | Moderate | Moderate (adding node briefly disrupts) | Moderate | Predictable under light load; latency rises with hops | Moderate |
| **Mesh (Full)** | Traffic reroutes via alternate links (**high resilience**) | Only affects direct node; others route around | Excellent | Poor ($n(n-1)/2$ links!) | Very High | Very High (redundant paths) | Very High |
| **Tree / Hierarchical** | Isolates only the downstream branch (zero impact if dual-homed) | Core/dist failure isolates subtree unless redundant pair deployed | Very Good (layered isolation) | Excellent (add floors/buildings modularly) | Moderate–High (structured backbone) | High (aggregation & QoS) | Moderate–High |

![Topology Comparison Diagram](./topologies_diagram.png)

### 2. Recommended Topologies & Justification

- **Laboratory Floor:** **Star Topology** (40 PCs, printers, and APs connected via individual Cat 6 drops to a central 48-port managed Gigabit switch).
  - *Justification:* A damaged patch cord affects only one student PC rather than the entire lab; IT staff can diagnose faults by port LED/counters; new hosts plug directly into spare ports; full-duplex switched ports eliminate collisions. A spare switch or dual-stacked switch mitigates central-device risk.
- **Interconnecting Campus Buildings:** **Hierarchical Tree (Access → Distribution → Core) with Partial-Mesh Redundant Fibre Paths** between Distribution/Core layers.
  - *Justification:* Cleanly scales across the Admin Block, Engineering Block, Library, DLC, two Hostels, and Data Centre. Dual-homed single-mode fibre uplinks prevent a single cable cut or distribution switch outage from isolating a building, avoiding the extreme cabling cost of a full mesh while directly solving the case study's inter-building outage complaint.

---

## A2.2 – Relate the OSI Model to Data Communication (2 Marks)

### 1. Seven-Layer Trace: Student Laptop → Network Printer in Another Building

| Layer | Name | Principal Function | Relevant Protocol / Service | PDU | Sender Action (Encapsulation) | Receiver Action (Decapsulation) |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **7** | Application | User-facing print/network service interface | **IPP / HTTP / LPD** (Port 631/9100) | Data | Generates print job & metadata | Delivers job to printer spooler |
| **6** | Presentation | Data formatting, encoding, compression, encryption | **PDF / PostScript / TLS** | Data | Formats/encodes document (TLS if IPPS) | Decrypts & translates print stream |
| **5** | Session | Establishes, maintains, terminates dialogue/session | **TLS Session / RPC / NetBIOS** | Data | Opens/tracks print session state | Maintains/closes job session |
| **4** | Transport | End-to-end delivery, segmentation, flow/error control | **TCP** (ports e.g. ephemeral → 631/9100) | **Segment** | Splits data, adds TCP header (ports, seq#) | Reorders segments, sends TCP ACKs |
| **3** | Network | Logical addressing & inter-building routing | **IPv4 / IPv6**, ICMP, OSPF/Static | **Packet** | Adds Laptop IP → Printer IP header | Verifies destination IP; strips L3 header |
| **2** | Data Link | **Ethernet framing**, MAC addressing, error detection | **IEEE 802.3 Ethernet / 802.11 Wi-Fi**, ARP | **Frame** | Adds Src/Dst MAC + FCS (hop-by-hop) | Checks CRC-32 FCS; strips L2 header/trailer |
| **1** | Physical | **Physical signalling** & raw bit transmission | **Wi-Fi RF / 1000BASE-T / 10GBASE-LR** | **Bits** | Modulates bits onto radio/copper/light | Demodulates signal back into raw bits |

*Note:* In modern OS networking stacks (TCP/IP), Layers 5–7 are commonly implemented together within user-space applications and TLS libraries rather than as strictly separate OS modules.

### 2. Encapsulation, Decapsulation, and Hop-by-Hop vs. End-to-End

- **Encapsulation (Sender):** Data travels down from Layer 7 to Layer 1. Each layer prepends its own header (and Layer 2 also appends the FCS trailer) to form the next layer’s payload.
- **Decapsulation (Receiver):** At the printer, bits ascend from Layer 1 to Layer 7. Each layer inspects and strips its own control header/trailer before passing the remaining payload upward.
- **Exact layer locations:**
  - **Ethernet framing** occurs at **Layer 2 (Data Link)**.
  - **Physical signalling** occurs at **Layer 1 (Physical)**.
- **Across buildings:** The laptop’s IP packet keeps the **original source IP (laptop) and final destination IP (printer)** end to end (Layer 3), while the **Layer-2 Ethernet frame MAC addresses are rewritten at every router hop** (Laptop → AP → Switch → Router → DC/Building Switch → Printer).

![OSI Encapsulation Diagram](./osi_encapsulation_diagram.png)

---

## A2.3 – Protocols, Standards and Reference Models (1 Mark)

### 1. Protocol vs. Standard

- **Protocol:** A set of rules defining message **syntax** (format), **semantics** (meaning), and **timing** (order/speed) between communicating entities (e.g., HTTP, TCP, IPv4, ARP).
- **Standard:** A formally documented, agreed specification published by a recognised standards body (or de facto industry consensus) so that independent implementations interoperate reliably (e.g., IEEE 802.3, IEEE 802.11ax, IETF RFC 9293).

### 2. Roles of Standards Bodies

- **ISO (International Organization for Standardization):** Develops international standards across industries, including the **OSI 7-layer reference model** (ISO/IEC 7498) and **structured cabling standards** (ISO/IEC 11801).
- **IEEE (Institute of Electrical and Electronics Engineers):** Publishes LAN/MAN physical and data-link standards—**IEEE 802.3** (Ethernet), **IEEE 802.11** (Wi-Fi), **IEEE 802.1Q** (VLAN tagging), and **IEEE 802.1w** (RSTP).
- **IETF (Internet Engineering Task Force):** Publishes open Internet protocol standards as **RFCs**—IPv4/IPv6, TCP/UDP, DNS, DHCP, HTTP/HTTPS, OSPF, and TLS.

### 3. OSI vs. TCP/IP Layer Mapping

| OSI Reference Model (7 Layers) | TCP/IP Model (4 Layers – RFC 1122) | Common 5-Layer Teaching Model | Representative Protocols |
| :--- | :--- | :--- | :--- |
| 7. Application | **Application** | Application | HTTP, HTTPS, DNS, DHCP, IPP, SMB |
| 6. Presentation | Application | Application | TLS, MIME, JPEG, PDF |
| 5. Session | Application | Application | NetBIOS, RPC, TLS Session |
| 4. Transport | **Transport** | Transport | TCP, UDP |
| 3. Network | **Internet** | Network | IPv4, IPv6, ICMP, OSPF |
| 2. Data Link | **Network Access / Link** | Data Link | IEEE 802.3 Ethernet, 802.11, ARP |
| 1. Physical | Network Access / Link | Physical | Cat 6 Copper, SMF Fibre, RF Signals |

**Why interoperability standards matter:** When the university purchases switches from Vendor A, routers from Vendor B, laptops from Vendor C, and Wi-Fi APs from Vendor D, open standards ensure identical frame formats, voltage/optical levels, VLAN tags, and IP/TCP semantics—preventing vendor lock-in, lowering procurement cost, and simplifying upgrades.

---

## Alternative Concept Analysis: Troubleshooting Using Only the 4-Layer TCP/IP Model

If the campus network team used only the **TCP/IP model** instead of the 7-layer OSI model:

- **What changes:** The **Link / Network Access** layer merges Physical + Data Link, while **Application** merges Session + Presentation + Application. Faster high-level triage is possible, *but* staff must manually distinguish cable/SFP faults from VLAN/MAC/duplex faults inside Link, and TLS/encoding/session timeouts from application bugs inside Application. OSI provides finer diagnostic checklists for beginners and ticket handoffs.
- **Layered fault isolation examples (campus):**
  1. **Physical-link fault (OSI L1 / TCP/IP Link):** A kinked Cat 6 patch cord or loose fibre SFP transceiver causes link LED = OFF and zero Rx packets. Stops immediately at L1—no need to debug IP or DNS.
  2. **Network-layer fault (OSI L3 / TCP/IP Internet):** Lab PC has link UP, can ARP/ping local `192.168.10.1`, but **cannot ping** printer `192.168.20.50` due to a wrong default gateway (`192.168.20.1`) or missing inter-VLAN route. Fault is isolated at L3.
  3. **Application-layer fault (OSI L7 / TCP/IP Application):** `ping` to the printer succeeds and TCP port 9100/631 connects, yet print jobs fail because the IPP print service crashed or the wrong driver/authentication policy is configured. Fault is isolated at L7 (or L6 if TLS cert expired).
