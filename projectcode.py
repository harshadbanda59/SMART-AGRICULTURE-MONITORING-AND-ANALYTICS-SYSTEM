import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime
class FarmLog:
    def __init__(self, date, crop, moisture, ph, temp, growth, water, fert):
        self.d = date
        self.c = crop
        self.m = float(moisture)
        self.p = float(ph)
        self.t = float(temp)
        self.g = float(growth)
        self.w = float(water)
        self.f = float(fert)
    def to_dict(self):
        return {"Date": self.d, "Crop": self.c, "Moisture": self.m, "pH": self.p,
                "Temp": self.t, "Growth": self.g, "Water": self.w, "Fertilizer": self.f}
class SAMAS:
    def __init__(self, file='data/farm_logs.csv'):
        self.f = file
        if not os.path.exists('data'): os.makedirs('data')
        self.l()
    def l(self):
        try:
            self.df = pd.read_csv(self.f)
        except FileNotFoundError:
            self.df = pd.DataFrame(columns=["Date", "Crop", "Moisture", "pH", "Temp", "Growth", "Water", "Fertilizer"])
    def s(self):
        self.df.to_csv(self.f, index=False)
    def a(self):
        print("\n--- ADD DAILY RECORD ---")
        try:
            dt = input("Date (YYYY-MM-DD) [Leave blank for today]: ") or datetime.now().strftime("%Y-%m-%d")
            cp = input("Crop Name: ")
            ms = float(input("Soil Moisture (%): "))
            ph = float(input("Soil pH: "))
            tp = float(input("Temperature (C): "))
            gr = float(input("Crop Height (cm): "))
            wt = float(input("Irrigation (Liters): "))
            fr = float(input("Fertilizer Usage (grams): "))
            new_r = FarmLog(dt, cp, ms, ph, tp, gr, wt, fr)
            self.df = pd.concat([self.df, pd.DataFrame([new_r.to_dict()])], ignore_index=True)
            self.s()
            print("Record successfully added and saved.")
        except ValueError:
            print("Error: Please enter numeric values for physical parameters.")
    def v(self):
        print("\n--- FARM MONITORING DASHBOARD ---")
        print(self.df if not self.df.empty else "No records found.")
    def an(self):
        if self.df.empty: return print("Insufficient data for analytics.")
        print("\n--- STATISTICAL INSIGHTS ---")
        m = self.df[['Moisture', 'Temp', 'Growth']].values
        print(f"Average Soil Moisture: {np.mean(m[:, 0]):.2f}%")
        print(f"Max Temperature Recorded: {np.max(m[:, 1])} C")
        print(f"Critical Low-Moisture Days: {len(self.df[self.df['Moisture'] < 30])}")
    def ch(self):
        if self.df.empty: return print("Insufficient data for charts.")
        plt.figure(figsize=(10, 5))
        plt.plot(self.df['Date'], self.df['Moisture'], marker='o', label='Moisture %')
        plt.plot(self.df['Date'], self.df['Temp'], marker='x', label='Temp C')
        plt.title('Soil Moisture & Temperature Trends')
        plt.xlabel('Date')
        plt.ylabel('Value')
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
def main():
    sys = SAMAS()
    while True:
        print("\n" + "=" * 10 + " SAMAS SYSTEM " + "=" * 10)
        print("1. Add Record\n2. View Dashboard\n3. View Stats\n4. Show Trends\n5. Exit")
        c = input("Select: ")
        if c == '1':
            sys.a()
        elif c == '2':
            sys.v()
        elif c == '3':
            sys.an()
        elif c == '4':
            sys.ch()
        elif c == '5':
            break
        else:
            print("Invalid selection.")
if __name__ == "__main__":
    main()