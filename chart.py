import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# -----------------------------
# Generate Synthetic Data
# -----------------------------
np.random.seed(42)

channels = ["Email", "Phone", "Live Chat", "Social Media"]
data = []

# Generate realistic response times (in minutes)
for channel in channels:
    if channel == "Email":
        response_times = np.random.normal(loc=180, scale=40, size=200)  # longer response
    elif channel == "Phone":
        response_times = np.random.normal(loc=30, scale=10, size=200)   # quick response
    elif channel == "Live Chat":
        response_times = np.random.normal(loc=15, scale=5, size=200)    # fastest
    else:  # Social Media
        response_times = np.random.normal(loc=90, scale=25, size=200)   # moderate
    
    for t in response_times:
        data.append([channel, max(1, t)])  # ensure positive times

df = pd.DataFrame(data, columns=["Channel", "ResponseTime"])

# -----------------------------
# Seaborn Visualization
# -----------------------------
sns.set_style("whitegrid")
sns.set_context("talk")

plt.figure(figsize=(8, 8))  # 8x8 inches
sns.violinplot(
    x="Channel",
    y="ResponseTime",
    data=df,
    palette="Set2",
    inner="quartile",
    cut=0
)

plt.title("Customer Support Response Time Distribution", fontsize=16, weight="bold")
plt.xlabel("Support Channel", fontsize=14)
plt.ylabel("Response Time (minutes)", fontsize=14)

# ✅ Ensure exact 512x512 pixels
plt.savefig("chart.png", dpi=64)  
plt.close()
