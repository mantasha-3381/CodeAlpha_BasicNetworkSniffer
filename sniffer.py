from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw


def analyze_packet(packet):

    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        packet_length = len(packet)
                # Analyse packet payload
        if packet.haslayer(Raw):
            payload_length = len(packet[Raw].load)
            payload_status = "Payload detected"
        else:
            payload_length = 0
            payload_status = "No application payload"

        source_port = "N/A"
        destination_port = "N/A"
        protocol = "Other"
        service = "Unknown"

        # Identify TCP packets
        if packet.haslayer(TCP):

            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

            if source_port == 80 or destination_port == 80:
                service = "HTTP"

            elif source_port == 443 or destination_port == 443:
                service = "HTTPS"

            else:
                service = "Other TCP"

        # Identify UDP packets
        elif packet.haslayer(UDP):

            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

            if source_port == 443 or destination_port == 443:
                service = "QUIC / HTTPS"

            else:
                service = "Other UDP"

        # Identify ICMP packets
        elif packet.haslayer(ICMP):

            protocol = "ICMP"
            service = "Network Control"

        print("\n========== PACKET DETAILS ==========")
        print("Source IP       :", source_ip)
        print("Destination IP  :", destination_ip)
        print("Protocol        :", protocol)
        print("Source Port     :", source_port)
        print("Destination Port:", destination_port)
        print("Service         :", service)
        print("Packet Length   :", packet_length, "bytes")
        print("Payload Status  :", payload_status)
        print("Payload Length  :", payload_length, "bytes")
        print("====================================")


print("\n===================================")
print("       BASIC NETWORK SNIFFER       ")
print("===================================")
print("Capturing network packet metadata...")
print("Press CTRL + C to stop.")

try:

    sniff(
        filter="ip",
        prn=analyze_packet,
        count=30,
        store=False
    )

except KeyboardInterrupt:

    print("\nPacket capturing stopped.")

except PermissionError:

    print("\nPermission denied. Run VS Code as Administrator.")

except Exception as error:

    print("\nAn error occurred:", error)