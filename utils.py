import socket
import subprocess
import platform
from mac_vendor_lookup import MacLookup


def ping(ip):

    system = platform.system().lower()

    if system == "windows":

        command = [

            "ping",
            "-n",
            "1",
            "-w",
            "1000",
            ip
        ]

    else:

        command = [

            "ping",
            "-c",
            "1",
            "-W",
            "1",
            ip
        ]

    result = subprocess.run(

        command,

        stdout=subprocess.DEVNULL,

        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0


def get_hostname(ip):

    try:
        return socket.gethostbyaddr(ip)[0]

    except:
        return "Unknown"


def get_vendor(mac):

    try:
        return MacLookup().lookup(mac)

    except:
        return "Unknown"