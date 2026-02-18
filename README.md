This repository contains a simple security sensor (Honeypot) developed in Python and hosted on an AWS EC2 instance.

## Project Objective
The primary focus of this laboratory was to understand Cloud infrastructure and network security. The objective was to observe how internet-exposed machines are quickly targeted by automated scans (bots) and how to configure effective security perimeters.

## Technologies Used
* Cloud: AWS (EC2 Instance, Amazon Linux 2023).
* Security: Security Groups (Inbound rule configurations for port 80).
* Networking: Public IP vs. Private IP concepts and NAT.
* Language: Python (Socket library).

## How it Works
The script creates a TCP server listening on port 80. When an external IP attempts to connect, the system logs the source IP and the event timestamp into a log file, sending a generic "System under Maintenance" response.

This project was conducted for educational purposes to demonstrate the importance of restrictive security policies in public cloud environments.
