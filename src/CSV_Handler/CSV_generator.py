import sys
import csv
from scapy.all import *
from scapy.layers.inet import IP, TCP, ICMP
import socket
import json
import netifaces as ni
from rich.console import Console

console = Console()

script_folder_path = os.path.dirname(os.path.abspath(__file__))
generated_folder_path = os.path.join(script_folder_path, '..', 'Generated')

def generate_csv():
    # File path for the CSV file
    csv_file_path = os.path.join(generated_folder_path, 'capture.csv')

    print("available_interfaces:")

    ni.interfaces()

    # print("IP for")
    # ip = ni.ifaddresses('Подключение по локальной сети')[ni.AF_INET][0]['addr']
    # print(ip)  # should print "192.168.100.37"

    interface = None
    # Define whether script is run from PC or Laptop
    if (sys.argv[1] == 'pc'):
        interface = 'Подключение по локальной сети'
    elif (sys.argv[1] == 'pc_local'):
        interface = 'Inner Ethernet'
    elif (sys.argv[1] == 'laptop'):
        interface = 'wlan0'
    elif (sys.argv[1] == 'laptop_local'):
        interface = 'lo'

    script_path = sys.argv[0]
    script_directory = os.path.dirname(os.path.abspath(script_path))

    # Getting local IP address
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    print("Local IP address:", s.getsockname()[0])
    print("Interface IP addresses:", {s.getsockname()})
    ip_address = s.getsockname()[0]
    s.close()

    if not os.path.exists(generated_folder_path):
        os.makedirs(generated_folder_path)

    print("Starting sniffer...")

    if len(sys.argv) < 3:
        count = 100
    else:
        count = int(sys.argv[2])
    print(f'capturing {count} packets')

    port = 12345
    
    assert interface is not None, "Interface not found. Please check the available interfaces and choose the correct one."
    # TCP
    packets = sniff(prn=lambda x: x.summary(), filter=f"tcp", count=count, iface=interface)

    # ICMP
    # packets = sniff(prn=lambda x: x.summary(), filter=f"icmp and src not 192.168.0.12", count=count, iface=interface)

    # UDP
    # packets = sniff(prn=lambda x: x.summary(), filter=f"udp and src 10.235.118.137", count=count, iface=interface)

    print("Sniffing complete.")

    data = []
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