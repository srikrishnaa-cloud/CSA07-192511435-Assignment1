"""Task A1.3 - Link Capacity & Shared-Hub Analysis for CSA07 CO1 Assignment 1.

Student : Srikrishna P (192511435)
Course  : CSA07 - Computer Networks
"""

def main():
    total_systems = 40
    active_ratio = 0.70
    rate_per_system_mbps = 3.0
    uplink_mbps = 100.0
    target_util = 0.70

    active_systems = total_systems * active_ratio
    offered_load_mbps = active_systems * rate_per_system_mbps
    usable_100m_mbps = uplink_mbps * target_util
    actual_util_100m = (offered_load_mbps / uplink_mbps) * 100.0
    min_capacity_mbps = offered_load_mbps / target_util
    recommended_uplink_mbps = 1000.0  # Standard 1 Gbps IEEE 802.3 Ethernet
    util_1g = (offered_load_mbps / recommended_uplink_mbps) * 100.0

    # Alternative Concept Analysis: Shared 100 Mbps hub segment
    hub_share_per_active = uplink_mbps / active_systems

    print("=== TASK A1.3: LABORATORY UPLINK CAPACITY ANALYSIS ===")
    print(f"Total lab systems             : {total_systems}")
    print(f"Active ratio (peak)           : {active_ratio * 100:.0f}%")
    print(f"Active systems                : {active_systems:.0f}")
    print(f"Average rate per active PC    : {rate_per_system_mbps:.2f} Mbps")
    print(f"Aggregate offered traffic     : {offered_load_mbps:.2f} Mbps")
    print()
    print(f"100 Mbps uplink @ 70% target  : {usable_100m_mbps:.2f} Mbps usable")
    print(f"Actual 100 Mbps utilisation   : {actual_util_100m:.2f}% (target <= {target_util * 100:.0f}%)")
    print(f"100 Mbps adequate?            : {'YES' if offered_load_mbps <= usable_100m_mbps else 'NO (INADEQUATE)'}")
    print(f"Minimum required capacity     : {min_capacity_mbps:.2f} Mbps")
    print(f"Recommended standard uplink   : {recommended_uplink_mbps:.0f} Mbps (1 Gbps Ethernet)")
    print(f"Peak utilisation on 1 Gbps    : {util_1g:.2f}%")
    print()
    print("=== ALTERNATIVE CONCEPT ANALYSIS: SHARED 100 Mbps HUB ===")
    print(f"Shared hub total bandwidth    : {uplink_mbps:.2f} Mbps (half-duplex, 1 collision domain)")
    print(f"Active sharing hosts          : {active_systems:.0f}")
    print(f"Ideal equal share per host    : {hub_share_per_active:.2f} Mbps (before collisions/overhead)")
    print(f"Switched 1 Gbps full-duplex   : 1000 Mbps TX + 1000 Mbps RX per port (subject to uplink)")
    print(f"Shared hub deficit vs 3 Mbps  : {hub_share_per_active - rate_per_system_mbps:+.2f} Mbps ideal margin (eroded by CSMA/CD)")


if __name__ == "__main__":
    main()
