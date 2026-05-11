import csv

from tkinter import filedialog, messagebox


def export_to_csv(devices):

    if not devices:

        messagebox.showerror(
            "Error",
            "No scan data available."
        )

        return


    file_path = filedialog.asksaveasfilename(

        defaultextension=".csv",

        filetypes=[
            ("CSV Files", "*.csv")
        ]
    )

    if not file_path:

        return


    with open(

        file_path,

        mode="w",

        newline="",

        encoding="utf-8"

    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            "IP Address",
            "MAC Address",
            "Hostname",
            "Vendor",
            "Open Ports"
        ])


        for device in devices:

            ports = ", ".join(

                [
                    str(port["Port"])
                    for port in device["Ports"]
                ]
            )

            writer.writerow([

                device["IP"],

                device["MAC"],

                device["Hostname"],

                device["Vendor"],

                ports
            ])


    messagebox.showinfo(
        "Success",
        "CSV exported successfully!"
    )