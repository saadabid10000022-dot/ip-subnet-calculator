# IP Subnet Calculator

A small Python tool that calculates the key facts about an IPv4 network:
network address, broadcast address, netmask, total addresses, and the
range of usable host addresses.

## Why I built it
I am studying Information & Communications Engineering, and subnetting is
one of the first networking topics I wanted to understand by building,
not just by reading.

## How to run
```bash
python ip_subnet_calculator.py
```

Then enter an address with its prefix length, for example:

```text
Enter an IPv4 address with prefix (e.g. 192.168.1.10/24): 192.168.1.10/24
Network address   : 192.168.1.0
Broadcast address : 192.168.1.255
Netmask           : 255.255.255.0
Total addresses   : 256
Usable hosts      : 254
Host range        : 192.168.1.1 - 192.168.1.254
```

## What I learned
- How a prefix length (/24) defines the size of a network
- The difference between network, broadcast, and host addresses
- Using Python's built-in `ipaddress` module and handling invalid input

## Next steps
- Support checking whether two IP addresses are in the same network
- Add a simple graphical interface
