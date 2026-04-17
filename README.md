# Medical_Diagnosis System 
<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/30a78aaf-b05e-4686-85d0-3c3513cea5e0" />

This project is a GUI-based **Medical Diagnosis System** that infers possible medical conditions based on selected symptoms using a **rule-based inference engine with confidence scoring**.

The Goal: To demonstrate **Expert Systems and Knowledge-Based AI** in a user-friendly graphical interface.

## How It Works

1. The system loads a **Knowledge Base (JSON file)** containing rules:
   - `if` → list of symptoms  
   - `then` → medical condition  

2. User selects symptoms from the UI.

3. The inference engine:
   - Matches selected symptoms with rules
   - Computes **match ratio**
   - Filters results using a threshold (≥ 50%)
   - Assigns a **confidence score (%)**

4. Results are displayed sorted by highest confidence.

## Inference Logic

- Match Ratio =  (Matched Symptoms) / (Total Symptoms in Rule)
- Confidence Score = match_ratio × 100

## Tech Stack

- **Language**: Python 3.x  
- **Libraries**:<br>
  tkinter (GUI)<br>
  ttk (scrollbar styling)<br>
  json (knowledge base)

## Run the Program

```bash
python main.py
```
## How it works
- Run the application
- Select symptoms from the left panel
- Click "RUN DIAGNOSIS"
- View results on the right panel
- Click "RESET" to clear selections
