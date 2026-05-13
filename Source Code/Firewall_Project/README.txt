Firewall Rule Optimization Project

Tools Used:
- iptables (Firewall configuration)
- iperf (Traffic generation)
- tshark (Packet capture and monitoring)
- top (CPU utilization monitoring)
- Python (Data analysis and graph generation)

--------------------------------------------------

1. Unoptimized Rules (Bad Configuration)

sudo iptables -F

for i in {1..100}; do
    sudo iptables -A INPUT -p tcp --dport $((8000+i)) -j ACCEPT
done

sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

Purpose:
In this configuration, the frequently used rule (port 80) is placed at the bottom. 
The firewall checks multiple unnecessary rules before finding a match, which increases processing overhead and CPU utilization.

--------------------------------------------------

2. Optimized Rules (Good Configuration)

sudo iptables -F

sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

for i in {1..100}; do
    sudo iptables -A INPUT -p tcp --dport $((8000+i)) -j ACCEPT
done

Purpose:
In this optimized configuration, the frequently used rule (port 80) is placed at the top.
This reduces unnecessary rule matching and improves packet processing efficiency.

--------------------------------------------------

3. Display Firewall Rules

sudo iptables -L

Purpose:
Used to display and verify the configured firewall rules.

--------------------------------------------------

4. Traffic Generation using iPerf

Start Server:

iperf -s

Start Client:

iperf -c 127.0.0.1 -t 20

Purpose:
Used to generate controlled network traffic for firewall performance testing.

--------------------------------------------------

5. Packet Monitoring using tshark

sudo tshark -i lo

Purpose:
Used to capture and analyze packet flow during traffic generation and firewall testing.

--------------------------------------------------

6. CPU Utilization Monitoring

top

Purpose:
Used to monitor real-time CPU usage during firewall processing and traffic generation.

--------------------------------------------------

7. Python-Based Result Analysis

Run Python Script:

python compare_graph.py

Output:
comparison_graph.png

Purpose:
Used to analyze experimental CPU utilization data and generate a graphical comparison between optimized and unoptimized firewall configurations.

--------------------------------------------------

Project Description:

This project experimentally evaluates the impact of firewall rule ordering on system performance in small network environments.

The experiment compares unoptimized and optimized firewall rule configurations using controlled traffic generation, packet monitoring, CPU utilization analysis, and Python-based graph visualization.

The results demonstrate that unoptimized firewall rules increase processing overhead and CPU usage, while optimized rule ordering improves firewall efficiency and overall system performance.

--------------------------------------------------
