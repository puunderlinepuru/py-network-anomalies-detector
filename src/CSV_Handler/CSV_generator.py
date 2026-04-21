import sys
import csv
from scapy.all import *
from scapy.layers.inet import IP, TCP, ICMP
import pandas as pd
import socket
import psutil
import json
# import netifaces as ni
from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))

generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')
if not os.path.exists(generated_folder_path):
        os.makedirs(generated_folder_path)
        
csv_file_path = os.path.join(generated_folder_path, 'capture.csv')

def get_interface():
    interface = None

    addrs = psutil.net_if_addrs()
    interfaces = list(addrs.keys())
    counter = 1
    for iface_name, iface_addrs in addrs.items():
        for addr in iface_addrs:
            if addr.family == socket.AF_INET:
                console.print(f"[{counter}] - Interface: {iface_name}, IP Address: {addr.address}")
                counter += 1
    choice = console.input("Select the interface to capture packets from (enter the number): ")
    picked_interface = interfaces[int(choice)]
    console.print(f"Selected interface: {addrs[picked_interface][0].address} ({picked_interface})")
    return picked_interface

def listen(interface, count = 1000):

    console.print("Starting sniffer...")
    console.print(f'capturing {count} packets')
    
    assert interface is not None, "Interface not found. Please check the available interfaces and choose the correct one."
    # TCP
    packets = sniff(prn=lambda x: x.summary(), filter=f"tcp", count=count, iface=interface)
    
    # ICMP
    # packets = sniff(prn=lambda x: x.summary(), filter=f"icmp and src not 192.168.0.12", count=count, iface=interface)

    # UDP
    # packets = sniff(prn=lambda x: x.summary(), filter=f"udp and src 10.235.118.137", count=count, iface=interface)
    
    console.print("Sniffing complete.")
    return packets

def generate_csv(packets):
    json_packet = packets[0][IP].json()
    packet_disass = json.loads(json_packet)
    packet_fields = packet_disass.keys()

    with open(csv_file_path, mode='w', newline='') as csv_file:
        # Create a csv.writer object
        writer = csv.writer(csv_file)
        # Write data to the CSV file
        writer.writerow(packet_fields)

        for packet in packets:
            json_packet = packet[IP].json()
            packet_disass = json.loads(json_packet)
            
            writer.writerow(packet_disass.values())
        

    # Open the file in write mode

    # Print a confirmation message
    print(f"CSV file {csv_file_path} created successfully")
    
def do_its_thing():
    count = console.input("How many packets would you like to capture? (default 1000): ")
    count = int(count) if count else 1000

    interface = get_interface()
    packets = listen(interface=interface, count=count)
    generate_csv(packets)
    
    