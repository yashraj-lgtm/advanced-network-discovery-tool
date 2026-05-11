from nmap_deep_scan import advanced_scan
from exporter import export_to_csv
import tkinter as tk

from tkinter import ttk, messagebox

import threading

from scanner import scan_network
scanned_devices = []

import time
scan_start_time = 0

# -----------------------------------
# Start Scan
# -----------------------------------

def start_scan():

    ip_range = ip_entry.get().strip()

    if ip_range == placeholder:

        ip_range = ""

    if not ip_range:

        messagebox.showerror(
            "Error",
            "Please enter an IP range."
        )

        return
    
    global scan_start_time
    scan_start_time = time.time()

    progress_bar["value"] = 0
    log_box.delete(
    "1.0",
    tk.END
    )

    add_log("[+] Starting network scan...")

    # Clear old table data
    for item in device_table.get_children():

        device_table.delete(item)

    scan_button.config(state="disabled")


    def run_scan():

        try:

            global scanned_devices
            
            scanned_devices = scan_network(
                ip_range,
                update_progress,
                add_device_to_gui
            )


            # -----------------------------------
            # Update Statistics
            # -----------------------------------

            total_devices = len(scanned_devices)

            total_ports = sum(

             len(device["Ports"])

             for device in scanned_devices
            )

            scan_time = round(

             time.time() - scan_start_time,

             2
            )

            devices_label.config(
              text=f"Devices Found: {total_devices}"
            )

            ports_label.config(
             text=f"Open Ports: {total_ports}"
            )

            time_label.config(
             text=f"Scan Time: {scan_time} sec"
            )


            add_log("[+] Scan completed successfully.")
            
            progress_bar["value"] = 100

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

        scan_button.config(state="normal")


    threading.Thread(
        target=run_scan
    ).start()


# -----------------------------------
# Add Logs
# -----------------------------------

def add_log(message):

    log_box.insert(

        tk.END,

        f"{message}\n"
    )

    log_box.see(tk.END)

    window.update_idletasks()



# -----------------------------------
# Show Device Details
# -----------------------------------

def show_device_details(event):

    selected_item = device_table.selection()

    if not selected_item:

        return

    item = device_table.item(selected_item)

    values = item["values"]

    details_window = tk.Toplevel(window)

    details_window.title("Device Details")

    details_window.geometry("700x750")

    details_window.configure(bg="#0d1117")


    # -----------------------------------
    # Title
    # -----------------------------------

    title = tk.Label(

        details_window,

        text="Device Information",

        font=("Consolas", 16, "bold"),

        fg="#00ffcc",

        bg="#0d1117"
    )

    title.pack(pady=15)


    # -----------------------------------
    # Device Labels
    # -----------------------------------

    labels = [

        f"IP Address     : {values[0]}",

        f"MAC Address    : {values[1]}",

        f"Hostname       : {values[2]}",

        f"Vendor         : {values[3]}",

        f"Device Type    : {values[4]}",

        f"Open Ports     : {values[5]}"
    ]


    for text in labels:

        label = tk.Label(

            details_window,

            text=text,

            font=("Consolas", 11),

            fg="white",

            bg="#0d1117",

            anchor="w",

            justify="left"
        )

        label.pack(

            fill="x",

            padx=25,

            pady=6
        )


    # -----------------------------------
    # Advanced Output Box
    # -----------------------------------

    advanced_output = tk.Text(

        details_window,

        height=10,

        width=65,

        bg="#0b0f14",

        fg="#00ff99",

        insertbackground="white",

        font=("Consolas", 9),

        relief="flat"
    )

    advanced_output.pack(pady=15)


    # -----------------------------------
    # Advanced Nmap Scan
    # -----------------------------------

    def run_advanced_scan():

        ip = values[0]

        advanced_output.delete(
            "1.0",
            tk.END
        )

        advanced_output.insert(

            tk.END,

            "[+] Running Nmap fingerprint scan...\n\n"
        )

        details_window.update_idletasks()

        try:

            result = advanced_scan(ip)

            advanced_output.insert(

                tk.END,

                f"Detected OS: {result['OS']}\n\n"
            )

            advanced_output.insert(

                tk.END,

                "Detected Services:\n\n"
            )

            for service in result["Services"]:

                advanced_output.insert(

                    tk.END,

                    f"Port {service['Port']} | "

                    f"{service['Name']} | "

                    f"{service['Product']} "

                    f"{service['Version']}\n"
                )

        except Exception as e:

            advanced_output.insert(

                tk.END,

                f"\n[ERROR] {str(e)}"
            )


    # -----------------------------------
    # Advanced Scan Button
    # -----------------------------------

    advanced_button = tk.Button(

        details_window,

        text="Advanced Fingerprint Scan",

        font=("Consolas", 10, "bold"),

        bg="#00ffcc",

        fg="black",

        relief="flat",

        padx=15,

        pady=6,

        cursor="hand2",

        command=run_advanced_scan
    )

    advanced_button.pack(pady=10)
    advanced_output.pack(pady=15)


# -----------------------------------
# Add Device To GUI
# -----------------------------------

def add_device_to_gui(device):

    def insert_row():

        ports_text = ", ".join(

            [
                str(port["Port"])

                for port in device["Ports"]
            ]
        )

        if not ports_text:

            ports_text = "No common ports"


        add_log(

            f"[+] Found {device['IP']} | "

            f"{device['Type']} | "

            f"Ports: {ports_text}"
        )


        device_table.insert(

            "",

            tk.END,

            values=(

                device["IP"],

                device["MAC"],

                device["Hostname"],

                device["Vendor"],

                device["Type"],

                ports_text
            )
        )

    window.after(0, insert_row)


# -----------------------------------
# Progress Update
# -----------------------------------

def update_progress(value):

    progress_bar["value"] = value

    window.update_idletasks()


# -----------------------------------
# GUI WINDOW
# -----------------------------------

window = tk.Tk()

window.title(
    "Advanced Network Discovery Tool"
)

window.geometry("1100x700")

window.configure(bg="#0d1117")


# -----------------------------------
# Style
# -----------------------------------

style = ttk.Style()

style.theme_use("default")

style.configure(

    "Treeview",

    background="#161b22",

    foreground="white",

    rowheight=30,

    fieldbackground="#161b22",

    bordercolor="#161b22",

    borderwidth=0,

    font=("Consolas", 10)
)

style.map(
    "Treeview",
    background=[("selected", "#00ccaa")]
)

style.configure(

    "Treeview.Heading",

    background="#00ffcc",

    foreground="black",

    font=("Consolas", 11, "bold")
)


# -----------------------------------
# Title
# -----------------------------------

title = tk.Label(

    window,

    text="Advanced Network Discovery & Enumeration Tool",

    font=("Consolas", 20, "bold"),

    fg="#00ffcc",

    bg="#0d1117"
)

title.pack(pady=20)


# -----------------------------------
# Statistics Frame
# -----------------------------------

stats_frame = tk.Frame(
    window,
    bg="#0d1117"
)

stats_frame.pack(pady=10)


# Devices Found
devices_label = tk.Label(

    stats_frame,

    text="Devices Found: 0",

    font=("Consolas", 11, "bold"),

    fg="#00ffcc",

    bg="#0d1117"
)

devices_label.grid(
    row=0,
    column=0,
    padx=20
)


# Open Ports
ports_label = tk.Label(

    stats_frame,

    text="Open Ports: 0",

    font=("Consolas", 11, "bold"),

    fg="#ffaa00",

    bg="#0d1117"
)

ports_label.grid(
    row=0,
    column=1,
    padx=20
)


# Scan Time
time_label = tk.Label(

    stats_frame,

    text="Scan Time: 0 sec",

    font=("Consolas", 11, "bold"),

    fg="#ff6666",

    bg="#0d1117"
)

time_label.grid(
    row=0,
    column=2,
    padx=20
)


# -----------------------------------
# IP Entry
# -----------------------------------

ip_label = tk.Label(

    window,

    text="Enter IP Range:",

    font=("Consolas", 12),

    fg="white",

    bg="#0d1117"
)

ip_label.pack()

placeholder = "Enter IP Range (e.g. 192.x.x.x/24)"


ip_entry = tk.Entry(

    window,

    width=42,

    font=("Consolas", 13),

    bg="#161b22",

    fg="gray",

    insertbackground="white",

    relief="flat",

    bd=10
)

ip_entry.pack(pady=12)

ip_entry.insert(0, placeholder)


def on_entry_click(event):

    if ip_entry.get() == placeholder:

        ip_entry.delete(0, tk.END)

        ip_entry.config(fg="white")


def on_focusout(event):

    if ip_entry.get() == "":

        ip_entry.insert(0, placeholder)

        ip_entry.config(fg="gray")


ip_entry.bind("<FocusIn>", on_entry_click)

ip_entry.bind("<FocusOut>", on_focusout)


# -----------------------------------
# Scan Button
# -----------------------------------

scan_button = tk.Button(

    window,

    text=" START SCAN ",

    font=("Consolas", 12, "bold"),

    bg="#00ffcc",

    fg="black",

    activebackground="#00ccaa",

    relief="flat",

    bd=0,

    padx=25,

    pady=10,

    cursor="hand2",

    command=start_scan
)

scan_button.pack(pady=18)

export_button = tk.Button(

    window,

    text=" EXPORT CSV ",

    font=("Consolas", 11, "bold"),

    bg="#ffaa00",

    fg="black",

    activebackground="#cc8800",

    relief="flat",

    bd=0,

    padx=20,

    pady=8,

    cursor="hand2",

    command=lambda: export_to_csv(scanned_devices)
)

export_button.pack(pady=5)

# -----------------------------------
# Progress Bar
# -----------------------------------

progress_bar = ttk.Progressbar(

    window,

    orient="horizontal",

    length=750,

    mode="determinate"
)

progress_bar.pack(pady=10)


# -----------------------------------
# Table Frame
# -----------------------------------

table_frame = tk.Frame(
    window,
    bg="#0d1117"
)

table_frame.pack(pady=20)


# -----------------------------------
# Scrollbar
# -----------------------------------

table_scroll = tk.Scrollbar(
    table_frame
)

table_scroll.pack(
    side=tk.RIGHT,
    fill=tk.Y
)


# -----------------------------------
# Device Table
# -----------------------------------

device_table = ttk.Treeview(

    table_frame,

    yscrollcommand=table_scroll.set,

    columns=(

        "IP",
        "MAC",
        "Hostname",
        "Vendor",
        "Type",
        "Ports"
    ),

    show="headings",

    height=18
)

table_scroll.config(
    command=device_table.yview
)


# -----------------------------------
# Headings
# -----------------------------------

device_table.heading(
    "IP",
    text="IP Address"
)

device_table.heading(
    "MAC",
    text="MAC Address"
)

device_table.heading(
    "Hostname",
    text="Hostname"
)

device_table.heading(
    "Vendor",
    text="Vendor"
)

device_table.heading(
    "Type",
    text="Device Type"
)

device_table.heading(
    "Ports",
    text="Open Ports"
)


# -----------------------------------
# Column Widths
# -----------------------------------

device_table.column(
    "IP",
    width=150
)

device_table.column(
    "MAC",
    width=180
)

device_table.column(
    "Hostname",
    width=180
)

device_table.column(
    "Vendor",
    width=220
)

device_table.column(
    "Type",
    width=170
)

device_table.column(
    "Ports",
    width=250
)

device_table.pack()


device_table.bind(

    "<Double-1>",

    show_device_details
)


# -----------------------------------
# Run GUI
# -----------------------------------

# -----------------------------------
# Live Scan Logs
# -----------------------------------

log_label = tk.Label(

    window,

    text="Live Scan Logs",

    font=("Consolas", 11, "bold"),

    fg="#00ffcc",

    bg="#0d1117"
)

log_label.pack(pady=(10, 0))


log_box = tk.Text(

    window,

    height=8,

    width=130,

    bg="#0b0f14",

    fg="#00ff99",

    insertbackground="white",

    font=("Consolas", 9),

    relief="flat"
)

log_box.pack(pady=10)



window.mainloop()