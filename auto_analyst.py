# ============================================================
# AutoAnalyst — AI-Powered Data Analysis Agent
# ============================================================
# WHAT IS THIS FILE?
# Give AutoAnalyst ANY CSV file and it will:
# 1. Read and understand your data
# 2. Calculate all key statistics
# 3. Spot trends, patterns and anomalies
# 4. Write a plain English insights report
# 5. Save everything to the outputs folder
#
# HOW TO RUN:
#   cd ~/Documents/ARIA && python3 agents/auto_analyst.py
# ============================================================

# --- IMPORTS ---
from groq import Groq           # Our free AI brain
from dotenv import load_dotenv  # Reads .env file
import os                       # Talks to your computer
import csv                      # Reads CSV files (built into Python!)
import json                     # Formats data neatly

# --- LOAD API KEY ---
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============================================================
# STEP 1 — READ THE CSV FILE
# ============================================================

def read_csv(file_path: str) -> dict:
    """
    Reads a CSV file and returns the data,
    column names, and basic shape info.
    """
    print(f"\n📂 Reading file: {file_path}")

    rows = []
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        for row in reader:
            rows.append(dict(row))

    print(f"✅ Loaded {len(rows)} rows and {len(columns)} columns")
    print(f"📊 Columns: {', '.join(columns)}")

    return {
        "columns": columns,
        "rows": rows,
        "shape": f"{len(rows)} rows x {len(columns)} columns"
    }

# ============================================================
# STEP 2 — CALCULATE BASIC STATISTICS
# ============================================================

def calculate_stats(data: dict) -> dict:
    """
    Calculates total, average, min, max, and trend
    for every numeric column in the CSV.
    """
    print(f"\n📐 Calculating statistics...")

    stats = {}
    for col in data["columns"]:
        values = []
        for row in data["rows"]:
            try:
                values.append(float(row[col].replace(',', '')))
            except:
                pass

        if values:
            stats[col] = {
                "total":   round(sum(values), 2),
                "average": round(sum(values) / len(values), 2),
                "minimum": round(min(values), 2),
                "maximum": round(max(values), 2),
                "trend":   "📈 Growing" if values[-1] > values[0] else "📉 Declining"
            }

    return stats

# ============================================================
# STEP 3 — AI ANALYSIS AGENT
# ============================================================

def analyse_with_ai(data: dict, stats: dict, file_name: str) -> str:
    """
    Sends data + stats to the AI and gets a full
    plain English insights report back.
    """
    print(f"\n🤖 AI Agent analysing your data...\n")

    data_summary = f"""
    File: {file_name}
    Size: {data['shape']}
    Columns: {', '.join(data['columns'])}

    Raw Data:
    {json.dumps(data['rows'], indent=2)}

    Calculated Statistics:
    {json.dumps(stats, indent=2)}
    """

    messages = [
        {
            "role": "system",
            "content": """
                You are AutoAnalyst — an expert data analyst AI.
                You spot patterns, trends, and insights in data
                and explain them in plain English.

                Format your response exactly like this:

                ## 📊 AutoAnalyst Report: [Dataset Name]

                ### 📌 What This Data Shows
                [2-3 sentence plain English description]

                ### 🏆 Top 3 Most Important Findings
                1. **[Finding 1]:** [explanation with numbers]
                2. **[Finding 2]:** [explanation with numbers]
                3. **[Finding 3]:** [explanation with numbers]

                ### 📈 Trends & Patterns
                [Detailed trend analysis with specific numbers]

                ### ⚠️ Anomalies & Watch Points
                [Anything unusual, unexpected dips or spikes]

                ### 💡 Recommendations
                1. [Actionable recommendation]
                2. [Actionable recommendation]
                3. [Actionable recommendation]

                ### 📐 Key Numbers at a Glance
                [Summary of the most important statistics]
            """
        },
        {
            "role": "user",
            "content": f"Analyse this data and give me a full insights report:\n\n{data_summary}"
        }
    ]

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.3,
        max_tokens=2000
    )

    return response.choices[0].message.content

# ============================================================
# STEP 4 — SAVE THE REPORT
# ============================================================

def save_report(report: str, file_name: str):
    """Saves the report to the outputs folder."""
    clean_name = file_name.replace('.csv', '').replace(' ', '_')
    output_path = f"outputs/{clean_name}_analysis.txt"

    with open(output_path, 'w') as f:
        f.write(report)

    print(f"\n💾 Report saved to: {output_path}")
    return output_path

# ============================================================
# RUN AUTOANALYST
# ============================================================

def run_autoanalyst(csv_file: str):
    """Main function — runs the full AutoAnalyst pipeline."""

    print("\n" + "="*55)
    print("📊 AutoAnalyst — AI-Powered Data Analysis Agent")
    print("="*55)

    data   = read_csv(csv_file)
    stats  = calculate_stats(data)
    report = analyse_with_ai(data, stats, os.path.basename(csv_file))

    print("\n" + "="*55)
    print("✅ Analysis Complete!")
    print("="*55)
    print(report)

    save_report(report, os.path.basename(csv_file))
    return report


if __name__ == "__main__":

    print("\nWelcome to AutoAnalyst! 📊")

    csv_file = "sample_data.csv"

    if os.path.exists(csv_file):
        run_autoanalyst(csv_file)
    else:
        print(f"⚠️  '{csv_file}' not found in ~/Documents/ARIA/")
        print("Place any CSV file there and update the filename above!")
