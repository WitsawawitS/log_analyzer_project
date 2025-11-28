#!/usr/bin/env python3
"""
Simple SSH auth log analyzer:
- อ่านไฟล์ (ส่วนที่ 1)
- ใช้ regex ดึง IP + ตรวจ event (ส่วนที่ 2)
- สรุปด้วย pandas (ส่วนที่ 3)
- รายงาน IP ที่ผิดปกติ (ส่วนที่ 4)
- สร้างกราฟ bar chart ด้วย matplotlib (ส่วนเพิ่มพิเศษ)
"""

import re
import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ====== ส่วนที่ 2: Regex สำหรับดึง IP ======
IP_RE = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')

# ====== ส่วนที่ 1: อ่านไฟล์ log ======
def read_lines(path: Path):
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            yield line.rstrip("\n")

def classify_event(line: str) -> str:
    if "Failed password" in line:
        return "failed"
    elif "Accepted password" in line:
        return "accepted"
    return "other"

# ====== ดึงข้อมูลจาก logs ======
def parse_log(lines):
    records = []
    for line in lines:
        ip = IP_RE.search(line)
        if ip:
            records.append({
                "ip": ip.group(0),
                "event": classify_event(line),
                "raw": line
            })
    return records

# ====== ส่วนที่ 3: ทำสรุป pandas ======
def build_dataframe(records):
    if not records:
        return pd.DataFrame(columns=["ip", "event", "raw"])
    return pd.DataFrame(records)

# ====== ส่วนที่ 4: สรุป IP ที่ผิดปกติ (failed attempts) ======
def summarize_failed_ips(df, top_n=20):
    return df[df["event"] == "failed"]["ip"].value_counts().head(top_n)

# ====== ส่วนสร้างกราฟ matplotlib ======
def plot_report(report_series):
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    plt.figure(figsize=(10, 5))
    report_series.plot(kind="bar")

    plt.title("Top Failed Login IPs")
    plt.xlabel("IP")
    plt.ylabel("Failed Attempts")
    plt.tight_layout()

    save_path = output_dir / "top_ips.png"
    plt.savefig(save_path)
    print(f"\nSaved graph -> {save_path}")

# ====== Main ======
def main():
    parser = argparse.ArgumentParser(description="SSH Auth Log Analyzer")
    parser.add_argument("logfile", nargs="?", default="sample_auth.log",
                        help="Path to log file")
    parser.add_argument("--top", type=int, default=10,
                        help="Show top N failed IPs")
    parser.add_argument("--save-csv", default=None,
                        help="Save DataFrame to CSV file")
    args = parser.parse_args()

    log_path = Path(args.logfile)
    if not log_path.exists():
        print(f"Error: {log_path} not found.")
        return

    lines = read_lines(log_path)
    records = parse_log(lines)
    df = build_dataframe(records)

    print("\n==== DataFrame Preview ====")
    print(df.head(10).to_string(index=False))

    report = summarize_failed_ips(df, top_n=args.top)

    print("\n==== Top Failed IPs ====")
    print(report.to_string())

    # วาดกราฟ
    plot_report(report)

    # บันทึก CSV ถ้า user ต้องการ
    if args.save_csv:
        df.to_csv(args.save_csv, index=False)
        print(f"Saved CSV -> {args.save_csv}")

if __name__ == "__main__":
    main()

    




