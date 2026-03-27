from scapy.all import sniff, IP

def packet_info(packet):
    if packet.haslayer(IP):
        print("\n--- Packet Captured ---")
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", packet[IP].proto)
        
        if packet.payload:
            print("Payload:", packet.payload)

sniff(prn=packet_info, count=10)