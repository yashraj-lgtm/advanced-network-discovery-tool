from device_identifier import identify_device_type

from scapy.all import ARP, Ether, srp

from utils import get_hostname, get_vendor

from port_scanner import scan_ports

from netaddr import IPNetwork # type: ignore

import threading


# -----------------------------------
# Shared Results
# -----------------------------------

devices = []

lock = threading.Lock()


# -----------------------------------
# Scan Single Host
# -----------------------------------

def scan_host(

    ip,

    progress_callback=None,

    device_callback=None
):

    global devices

    try:

        arp = ARP(pdst=ip)

        ether = Ether(
            dst="ff:ff:ff:ff:ff:ff"
        )

        packet = ether / arp

        result = srp(
            packet,
            timeout=2,
            verbose=0
        )[0]

        if result:

            received = result[0][1]

            mac = received.hwsrc

        else:

            mac = "Unknown"

    except:

        mac = "Unknown"


    hostname = get_hostname(ip)

    vendor = (

        get_vendor(mac)

        if mac != "Unknown"

        else "Unknown"
    )

    ports = scan_ports(ip)

    device_type = identify_device_type(

        hostname,

        vendor,

        ports
    )


    # -----------------------------------
    # STRICT FILTERING
    # -----------------------------------

    valid_host = False


    # ARP response exists
    if mac != "Unknown":

        valid_host = True


    # Open ports exist
    elif len(ports) > 0:

        valid_host = True


    


    # Add ONLY real-looking devices
    if valid_host:

        device_info = {

            "IP": ip,

            "MAC": mac,

            "Hostname": hostname,

            "Vendor": vendor,

            "Ports": ports,

            "Type": device_type
        }

        with lock:
            devices.append(device_info)

        if device_callback:
            device_callback(device_info)


# -----------------------------------
# Main Network Scan
# -----------------------------------

def scan_network(

    ip_range,

    progress_callback=None,

    device_callback=None
):
    global devices

    devices = []

    threads = []

    ip_list = list(IPNetwork(ip_range))[1:-1]

    total = len(ip_list)


    for idx, ip in enumerate(ip_list):

        thread = threading.Thread(

            target=scan_host,

            args=(

             str(ip),

             progress_callback,

             device_callback
            )
        )

        threads.append(thread)

        thread.start()

        if progress_callback:

            progress_callback(
                int((idx + 1) / total * 100)
            )


    for thread in threads:

        thread.join()


    return devices