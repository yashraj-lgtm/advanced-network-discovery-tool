def identify_device_type(hostname, vendor, ports):

    hostname = hostname.lower()

    vendor = vendor.lower()

    port_numbers = [

        port["Port"]

        for port in ports
    ]


    # -----------------------------------
    # Routers
    # -----------------------------------

    router_keywords = [

        "tp-link",
        "d-link",
        "netgear",
        "router",
        "cisco",
        "huawei"
    ]

    if any(keyword in vendor for keyword in router_keywords):

        return "Router"


    # -----------------------------------
    # Phones
    # -----------------------------------

    phone_keywords = [

        "samsung",
        "xiaomi",
        "redmi",
        "oneplus",
        "iphone",
        "oppo",
        "vivo"
    ]

    if any(keyword in vendor for keyword in phone_keywords):

        return "Phone"


    # -----------------------------------
    # Apple Devices
    # -----------------------------------

    if "apple" in vendor:

        return "Apple Device"


    # -----------------------------------
    # IoT Devices
    # -----------------------------------

    iot_keywords = [

        "raspberry",
        "esp",
        "iot"
    ]

    if any(keyword in vendor for keyword in iot_keywords):

        return "IoT Device"


    # -----------------------------------
    # Windows PCs
    # -----------------------------------

    if 445 in port_numbers or 139 in port_numbers:

        return "Windows PC"


    # -----------------------------------
    # Linux Devices
    # -----------------------------------

    if 22 in port_numbers:

        return "Linux/SSH Device"


    # -----------------------------------
    # Default
    # -----------------------------------

    return "Unknown Device"