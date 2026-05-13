import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("results.csv")

rules = data["Rules"]
bad = data["Bad_CPU"]
good = data["Good_CPU"]

plt.plot(rules, bad, marker='o', label="Unoptimized Rules")
plt.plot(rules, good, marker='o', label="Optimized Rules")

plt.title("Firewall Rule Optimization Impact on CPU Usage")
plt.xlabel("Number of Rules")
plt.ylabel("CPU Usage (%)")

plt.legend()
plt.grid()

plt.savefig("comparison_graph.png")

print("Graph generated successfully!")
