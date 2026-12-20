# CodeAlpha – Basic Network Sniffer

## 1. Project Overview

The Basic Network Sniffer is a Python-based cybersecurity project developed as part of the CodeAlpha Cyber Security Internship.

This application captures and analyses network packets to understand how data travels across a network and how different communication protocols operate.

It uses the Scapy library to capture packets and extract useful information such as IP addresses, protocols, port numbers and packet length.

## 2. Project Objectives

- Capture network traffic packets.
- Analyse captured packets to understand their structure and content.
- Identify source and destination IP addresses.
- Identify different network protocols.
- Display useful packet information.
- Understand how data flows through a network.
- Learn the fundamentals of network communication protocols.

## 3. Technologies Used

| Technology | Purpose |
| Python 3.12 | Programming language |
| Scapy 2.8.0 | Packet capturing and analysis |
| Npcap | Windows packet capture support |
| Visual Studio Code | Development environment |
| Windows | Operating system |

## 4. Features

1. Network packet capturing.
2. Source IP address identification.
3. Destination IP address identification.
4. TCP, UDP and ICMP protocol identification.
5. Source and destination port identification.
6. HTTP and HTTPS service identification based on port numbers.
7. Packet length calculation.
8. Payload presence detection.
9. Payload length analysis.
10. Real-time packet information display.

## 5. Understanding Network Data Flow

Network communication involves transferring data between devices through a network.

When a user accesses a website:

1. The browser generates a request.
2. The request is divided into network packets.
3. Each packet contains addressing and protocol information.
4. Packets travel through the network towards the destination server.
5. The server receives and processes the request.
6. The server sends response packets back to the user's device.
7. The browser processes the received information and displays the webpage.

The network sniffer helps observe this communication by capturing and analysing packet metadata.

## 6. Network Protocols

| Protocol | Full Form | Purpose |

| TCP | Transmission Control Protocol | Provides reliable and ordered data transmission. |
| UDP | User Datagram Protocol | Provides connectionless data transmission. |
| ICMP | Internet Control Message Protocol | Used for network diagnostics and error reporting. |
| HTTP | Hypertext Transfer Protocol | Enables communication between browsers and web servers. |
| HTTPS | Hypertext Transfer Protocol Secure | Provides encrypted web communication using TLS. |

## 7. Understanding Packet Structure

A network packet generally contains two important components:

**Header:**
Contains information such as source address, destination address and protocol details.

**Payload:**
Contains the data being transmitted through the network.

The application analyses packet metadata and checks whether a Raw payload layer is present. It also calculates the payload length.

## 8. Installation and Setup

### Prerequisites

- Python 3.12 or compatible Python installation.
- Npcap installed on Windows.
- Visual Studio Code.
- Internet connection for generating test traffic.


## 9. How to Run the Project

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:


python sniffer.py


4. Generate authorised network traffic.
5. Observe the captured packet information in the terminal.
6. Stop the program using Ctrl + C if necessary.

On Windows, packet capture may require running the terminal with administrator privileges.

## 10. Sample Output

The application displays the following information:

- Source IP address
- Destination IP address
- Protocol
- Source port
- Destination port
- Service identification
- Packet length
- Payload status
- Payload length

HTTP and HTTPS identification is based on commonly used port numbers. This is an indication of the service, not definitive application-layer verification.

## 11. Learning Outcomes

Through this project, I gained practical knowledge of:

- Network packet capturing using Python.
- Network packet structure and analysis.
- IP addressing and communication.
- TCP, UDP and ICMP protocols.
- HTTP and HTTPS communication.
- Source and destination port identification.
- Payload metadata analysis.
- Basic network monitoring concepts.

## 12. Security and Ethical Considerations

This project is developed for educational purposes and authorised network analysis.

- Capture only traffic on devices and networks where permission has been granted.
- Avoid collecting or sharing private network data.
- Do not attempt to decrypt encrypted HTTPS traffic.
- Treat captured network information as potentially sensitive.

## 13. Internship Information

**Organisation:** CodeAlpha

**Domain:** Cyber Security

**Project:** Basic Network Sniffer

**Author:** Mantasha Khan