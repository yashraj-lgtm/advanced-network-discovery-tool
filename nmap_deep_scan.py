import nmap


scanner = nmap.PortScanner()


def advanced_scan(ip):

    try:

        scanner.scan(

            ip,

            arguments="-O -sV"
        )

        result = {

            "OS": "Unknown",

            "Services": []
        }


        # -------------------------------
        # OS Detection
        # -------------------------------

        if "osmatch" in scanner[ip]:

            os_matches = scanner[ip]["osmatch"]

            if os_matches:

                result["OS"] = os_matches[0]["name"]


        # -------------------------------
        # Service Detection
        # -------------------------------

        for protocol in scanner[ip].all_protocols():

            ports = scanner[ip][protocol].keys()

            for port in ports:

                service = scanner[ip][protocol][port]

                result["Services"].append({

                    "Port": port,

                    "Name": service.get("name", "Unknown"),

                    "Product": service.get("product", ""),

                    "Version": service.get("version", "")
                })

        return result

    except Exception as e:

        return {

            "OS": "Scan Failed",

            "Services": [],

            "Error": str(e)
        }