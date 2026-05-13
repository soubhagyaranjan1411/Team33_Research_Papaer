#!/bin/bash

sudo iptables -F

echo "Adding bad rules..."
for i in {1..100}; do
    sudo iptables -A INPUT -p tcp --dport $((8000+i)) -j ACCEPT
done

sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT

echo "Run iperf manually"
