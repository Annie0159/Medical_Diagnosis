import tkinter as tk
from tkinter import ttk
import json

# =========================================================
# 1. INFERENCE ENGINE LOGIC (With Confidence Matching)
# =========================================================
class InferenceEngine:
    def __init__(self, kb_path):
        with open(kb_path, 'r') as f:
            self.rules = json.load(f)['rules']
        
        self.all_symptoms = sorted(list(set(
            symptom for rule in self.rules for symptom in rule['if']
        )))

    def infer(self, selected_facts):
        facts = set(selected_facts)
        # Dictionary to store only the best score for each condition
        best_matches = {}
        threshold = 0.5 
        
        for rule in self.rules:
            rule_symptoms = set(rule['if'])
            intersection = facts.intersection(rule_symptoms)
            match_ratio = len(intersection) / len(rule_symptoms)
            
            if match_ratio >= threshold:
                condition = rule["then"]
                confidence = int(match_ratio * 100)
                
                # Only keep the highest confidence for this specific condition
                if condition not in best_matches or confidence > best_matches[condition]:
                    best_matches[condition] = confidence
        
        # Convert the dictionary back into a list of objects for the UI
        results = [{"condition": k, "confidence": v} for k, v in best_matches.items()]
        
        # Sort by highest confidence
        return sorted(results, key=lambda x: x['confidence'], reverse=True)

# =========================================================
# 2. IMPROVED TWO-COLUMN UI
# =========================================================
class MedicalApp:
    def __init__(self, root, engine):
        self.root = root
        self.engine = engine
        self.root.title("AI Medical Inference System")
        self.root.geometry("800x600")
        self.root.configure(bg="#2E3440")

        # Main Layout: Two large frames (Left for input, Right for results)
        self.main_container = tk.Frame(root, bg="#2E3440")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)

        # --- LEFT COLUMN: SYMPTOM SELECTION ---
        self.left_frame = tk.Frame(self.main_container, bg="#3B4252", bd=2, relief="flat")
        self.left_frame.pack(side="left", fill="both", expand=True, padx=5)

        tk.Label(self.left_frame, text="Select Symptoms", font=("Arial", 14, "bold"), 
                 bg="#3B4252", fg="#88C0D0", pady=10).pack()

        # Scrollable Area for Checkboxes
        container = tk.Frame(self.left_frame, bg="#3B4252")
        container.pack(fill="both", expand=True, padx=10)

        self.canvas = tk.Canvas(container, bg="#3B4252", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#3B4252")

        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Two-Column Grid for Checkboxes
        self.check_vars = {}
        for i, symptom in enumerate(self.engine.all_symptoms):
            var = tk.BooleanVar()
            name = symptom.replace("_", " ").title()
            # Use grid instead of pack for 2 columns
            cb = tk.Checkbutton(self.scrollable_frame, text=name, variable=var,
                               bg="#3B4252", fg="#D8DEE9", selectcolor="#2E3440",
                               activebackground="#434C5E", activeforeground="white",
                               font=("Arial", 10), anchor="w")
            cb.grid(row=i//2, column=i%2, sticky="w", padx=10, pady=2)
            self.check_vars[symptom] = var

        # --- RIGHT COLUMN: RESULTS PANEL ---
        self.right_frame = tk.Frame(self.main_container, bg="#2E3440", width=300)
        self.right_frame.pack(side="right", fill="both", padx=5)

        tk.Label(self.right_frame, text="Inferred Results", font=("Arial", 14, "bold"), 
                 bg="#2E3440", fg="#A3BE8C", pady=10).pack()

        self.results_area = tk.Text(self.right_frame, bg="#3B4252", fg="#E5E9F0", 
                                    font=("Arial", 11), state="disabled", bd=0, padx=10, pady=10)
        self.results_area.pack(fill="both", expand=True)

        # Bottom Buttons
        btn_frame = tk.Frame(root, bg="#2E3440")
        btn_frame.pack(fill="x", side="bottom", pady=10)

        self.diag_btn = tk.Button(btn_frame, text="RUN DIAGNOSIS", command=self.run_diagnosis,
                                 bg="#88C0D0", fg="#2E3440", font=("Arial", 12, "bold"), 
                                 width=20, relief="flat", cursor="hand2")
        self.diag_btn.pack(side="right", padx=20)

        self.reset_btn = tk.Button(btn_frame, text="RESET", command=self.reset_ui,
                                  bg="#BF616A", fg="#E5E9F0", font=("Arial", 12, "bold"), 
                                  width=10, relief="flat", cursor="hand2")
        self.reset_btn.pack(side="right")

    def run_diagnosis(self):
        selected = [s for s, var in self.check_vars.items() if var.get()]
        
        self.results_area.config(state="normal")
        self.results_area.delete("1.0", tk.END)

        if not selected:
            self.results_area.insert(tk.END, "Please select at least one symptom to begin.")
        else:
            inferences = self.engine.infer(selected)
            if not inferences:
                self.results_area.insert(tk.END, "No strong matches found.\nTry selecting more specific symptoms.")
            else:
                for inf in inferences:
                    # Clean up the display string
                    line = f"▶ {inf['condition']}\n   Match: {inf['confidence']}%\n\n"
                    self.results_area.insert(tk.END, line)
        
        self.results_area.config(state="disabled")

    def reset_ui(self):
        for var in self.check_vars.values():
            var.set(False)
        self.results_area.config(state="normal")
        self.results_area.delete("1.0", tk.END)
        self.results_area.config(state="disabled")

# =========================================================
# 3. RUN PROGRAM
# =========================================================
if __name__ == "__main__":
    try:
        engine = InferenceEngine('medical_kb_200.json')
        root = tk.Tk()
        app = MedicalApp(root, engine)
        root.mainloop()
    except Exception as e:
        print(f"UI Error: {e}")