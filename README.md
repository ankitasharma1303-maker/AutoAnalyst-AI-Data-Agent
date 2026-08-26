# 📊 AutoAnalyst — AI-Powered Data Analysis Agent

> Drop in any CSV file and get a full AI-generated insights report automatically.

Built by **Ankita Sharma** · 2026

---

## 🎯 What is AutoAnalyst?

You give AutoAnalyst a CSV file — it does the rest.

```
You: Drop in any CSV file

AutoAnalyst:
  📂 Reads & understands your data
  📐 Calculates all key statistics
  📈 Identifies trends & patterns
  ⚠️  Flags anomalies & watch points
  💡 Gives actionable recommendations
  💾 Saves full report to outputs/
```

No manual analysis. No formulas. No dashboards.
Just one command → full insights report.

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/ankitasharma1303-maker/AutoAnalyst-AI-Data-Agent.git
cd AutoAnalyst-AI-Data-Agent
```

### 2. Install dependencies
```bash
pip3 install groq python-dotenv
```

### 3. Get a free Groq API key
Go to **console.groq.com** → Sign up → Create API Key (free!)

### 4. Add your API key
Create a `.env` file:
```
GROQ_API_KEY=your_key_here
```

### 5. Run AutoAnalyst!
```bash
python3 auto_analyst.py
```

---

## 📊 Example Output

```
📂 Reading file: sample_data.csv
✅ Loaded 12 rows and 5 columns
📐 Calculating statistics...
🤖 AI Agent analysing your data...

## 📊 AutoAnalyst Report: sample_data.csv

### 🏆 Top 3 Most Important Findings
1. Revenue grew 150% from Jan to Dec
2. Advertising ROI stable at 3.85x
3. Refund rate needs attention at 13.8%

💾 Report saved to: outputs/sample_data_analysis.txt
```

---

## 📁 Project Structure

```
AutoAnalyst/
├── auto_analyst.py     ← The AI analysis agent
├── sample_data.csv     ← Sample dataset to test with
├── .env                ← Your API key (never share!)
└── outputs/            ← All reports saved here
```

---

## 🛠️ Built With

| Technology | Purpose |
|------------|---------|
| Python | Core language |
| Groq LLM API | AI brain (free!) |
| GPT-OSS 120B | Language model |
| python-dotenv | API key management |
| csv (built-in) | CSV file reading |

---

## 💡 Agentic AI Concepts Demonstrated

| Concept | How It's Implemented |
|---------|---------------------|
| **Tools** | CSV reader, stats calculator, file writer |
| **Reflection** | AI reviews stats and self-generates insights |
| **Memory** | Stats passed as context to AI analysis |
| **Planning** | 4-step pipeline: Read → Calculate → Analyse → Save |

---

## 🤝 Connect

**Ankita Sharma** · AI Automation Specialist · 2026

🔗 [ARIA — Multi-Agent AI System](https://github.com/ankitasharma1303-maker/ARIA-multi-agent-AI)

⭐ Star this repo if you found it useful!
