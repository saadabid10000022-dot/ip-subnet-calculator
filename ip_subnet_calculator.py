"""IP Subnet Calculator.

Given an IPv4 address with a prefix length (for example 192.168.1.10/24),
calculate the network address, broadcast address, netmask, and the range
of usable host addresses.
"""

import ipaddress


def describe_network(cidr: str) -> dict:
    """Return the key facts about the network that contains the address."""
    network = ipaddress.ip_network(cidr, strict=False)
    hosts = list(network.hosts())
    return {
        "network_address": str(network.network_address),
        "broadcast_address": str(network.broadcast_address),
        "netmask": str(network.netmask),
        "total_addresses": network.num_addresses,
        "usable_hosts": len(hosts),
        "first_host": str(hosts[0]) if hosts else None,
        "last_host": str(hosts[-1]) if hosts else None,
    }


def main() -> None:
    cidr = input("Enter an IPv4 address with prefix (e.g. 192.168.1.10/24): ").strip()
    try:
        info = describe_network(cidr)
    except ValueError:
        print("That is not a valid IPv4 network. Example: 192.168.1.10/24")
        return

    print(f"Network address   : {info['network_address']}")
    print(f"Broadcast address : {info['broadcast_address']}")
    print(f"Netmask           : {info['netmask']}")
    print(f"Total addresses   : {info['total_addresses']}")
    print(f"Usable hosts      : {info['usable_hosts']}")
    print(f"Host range        : {info['first_host']} - {info['last_host']}")


if __name__ == "__main__":
    main()
