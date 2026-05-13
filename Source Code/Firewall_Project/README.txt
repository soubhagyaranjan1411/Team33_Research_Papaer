Firewall Rule Optimization Project

Tools Used:
- iptables (Firewall configuration)
- iperf (Traffic generation)
- tshark (Packet capture)
- Python (Data analysis)

----------------------------------------

Unoptimized Rules (Bad Configuration):

sudo iptables -F

for i in {1..100}; do
    sudo iptables -A INPUT -p tcp --dport $((8000+i)) -j ACCEPT
done

sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

----------------------------------------

Optimized Rules (Good Configuration):

sudo iptables -F

sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

for i in {1..100}; do
    sudo iptables -A INPUT -p tcp --dport $((8000+i)) -j ACCEPT
done

----------------------------------------

Traffic Generation:

iperf -s
iperf -c 127.0.0.1 -t 20

----------------------------------------

CPU Measurement:

top

(CPU usage observed for iperf process during execution)

----------------------------------------

Graph Generation:

python compare_graph.py

Output:
comparison_graph.png

----------------------------------------

Description:

This project demonstrates the impact of firewall rule ordering on CPU usage.
Unoptimized rules increase processing overhead, while optimized rules improve performance.
