# 🔍 Log Analyzer Project  
Advanced Log Analysis & Security Insights Tool

A professional-grade Python tool designed to analyze authentication logs, extract meaningful security insights, detect suspicious IP activities, and generate structured reports. Suitable for cybersecurity beginners, students, or professionals who need quick visibility into authentication patterns and brute-force attempts.

---

## 🚀 Features

### ✅ **Core Capabilities**
- Extract IP addresses from auth logs using robust Regular Expressions  
- Count failed login attempts and highlight suspicious IPs  
- Generate CSV reports (Top IPs, events summary)  
- Visualize results using bar charts (matplotlib)  
- Automatic output export to `/output` directory  

---

## 📂 Project Structure

log_analyzer_project/
├── log_analyzer.py # Main analysis script
├── sample_auth.log # Example log file
├── requirement.txt # Python dependencies
├── output/ # Generated reports (CSV, images)
└── README.md # Project documentation


---

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/WitsawawitS/log_analyzer_project.git
cd log_analyzer_project

2. Create and Activate Virtual Environment (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1


For CMD:

.\venv\Scripts\activate.bat

3. Install Required Packages
pip install --upgrade pip
pip install -r requirement.txt

▶️ Usage
Run the Log Analyzer:
python log_analyzer.py

Expected Output:

output/top_ips.csv — Top IP addresses sorted by failed attempts

output/top_ips.png — Bar chart visualization

Console-based breakdown of extracted IPs

All generated files are stored in the output/ directory.

📊 Example Output
✔️ Top Suspicious IPs (CSV)
IP Address     Failed Attempts
192.168.1.10   54
202.44.135.3   21
185.199.110.9  18

✔️ Visualization (PNG)

A bar chart showing most active failed login sources.

🧠 How It Works (Technical Overview)

Reads the log file from sample_auth.log

Uses this regex pattern to detect IPv4 addresses:

(\d{1,3}(?:\.\d{1,3}){3})


Counts each IP address occurrence

Converts the result into Pandas DataFrame

Exports as CSV + generates bar chart

Saves to /output automatically

🧩 Future Enhancements (Planned)

🔒 Brute-force attack scoring system

🌐 GeoIP lookup (country-based IP mapping)

⚠️ Alert system for abnormal spikes

📦 Export results to PDF

🕵️ ML-based anomaly detection (optional module)

🤝 Contributing

Contributions, improvements, and suggestions are welcome!
Feel free to fork this project, submit a pull request, or open an issue.

📄 License

This project is licensed under the MIT License — free for personal and commercial use.

👨‍💻 Author

Witsawawit Srikhammaun
Cybersecurity & Automation Engineering Learner
🇹🇭 Thailand
GitHub: https://github.com/WitsawawitS
