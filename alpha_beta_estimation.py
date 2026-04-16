"""
Appendix A: Python Code
Judo Fatigue Bayesian Game - Alpha Estimation
Data: U23 European Championships Women's -70kg, 2022-2024
Source: judoinside.com
"""

import pandas as pd

# -- Raw match data (n=72) --
# Format: duration in seconds, scoring method, golden score flag

matches_2024 = [  # 27 matches, Pila, Poland
    {"time_s": 20,  "method": "wazari",  "gs": False},
    {"time_s": 9,   "method": "hansoku", "gs": False},
    {"time_s": 70,  "method": "ippon",   "gs": False},
    {"time_s": 285, "method": "wazari",  "gs": True},
    {"time_s": 192, "method": "ippon",   "gs": False},
    {"time_s": 37,  "method": "ippon",   "gs": False},
    {"time_s": 240, "method": "wazari",  "gs": False},
    {"time_s": 89,  "method": "ippon",   "gs": False},
    {"time_s": 261, "method": "wazari",  "gs": True},
    {"time_s": 191, "method": "ippon",   "gs": False},
    {"time_s": 234, "method": "ippon",   "gs": False},
    {"time_s": 223, "method": "shido",   "gs": False},
    {"time_s": 5,   "method": "ippon",   "gs": False},
    {"time_s": 179, "method": "ippon",   "gs": False},
    {"time_s": 205, "method": "ippon",   "gs": False},
    {"time_s": 405, "method": "ippon",   "gs": True},
    {"time_s": 447, "method": "wazari",  "gs": True},
    {"time_s": 240, "method": "wazari",  "gs": False},
    {"time_s": 174, "method": "ippon",   "gs": False},
    {"time_s": 254, "method": "wazari",  "gs": True},
    {"time_s": 46,  "method": "wazari",  "gs": False},
    {"time_s": 70,  "method": "ippon",   "gs": False},
    {"time_s": 205, "method": "ippon",   "gs": False},
    {"time_s": 190, "method": "ippon",   "gs": False},
    {"time_s": 94,  "method": "ippon",   "gs": False},
    {"time_s": 240, "method": "wazari",  "gs": False},
    {"time_s": 332, "method": "wazari",  "gs": True},
]

matches_2023 = [  # 19 matches
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 300, "method": "wazari", "gs": True},
    {"time_s": 300, "method": "wazari", "gs": True},
    {"time_s": 300, "method": "wazari", "gs": True},
    {"time_s": 50,  "method": "ippon",  "gs": False},
    {"time_s": 60,  "method": "ippon",  "gs": False},
    {"time_s": 45,  "method": "ippon",  "gs": False},
    {"time_s": 180, "method": "ippon",  "gs": False},
    {"time_s": 195, "method": "ippon",  "gs": False},
    {"time_s": 210, "method": "wazari", "gs": False},
    {"time_s": 230, "method": "ippon",  "gs": False},
    {"time_s": 200, "method": "wazari", "gs": False},
    {"time_s": 75,  "method": "ippon",  "gs": False},
    {"time_s": 30,  "method": "ippon",  "gs": False},
    {"time_s": 220, "method": "ippon",  "gs": False},
    {"time_s": 185, "method": "wazari", "gs": False},
    {"time_s": 100, "method": "ippon",  "gs": False},
]

matches_2022 = [  # 26 matches
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 223, "method": "shido",  "gs": False},
    {"time_s": 50,  "method": "ippon",  "gs": False},
    {"time_s": 40,  "method": "ippon",  "gs": False},
    {"time_s": 30,  "method": "ippon",  "gs": False},
    {"time_s": 180, "method": "ippon",  "gs": False},
    {"time_s": 200, "method": "ippon",  "gs": False},
    {"time_s": 210, "method": "wazari", "gs": False},
    {"time_s": 190, "method": "ippon",  "gs": False},
    {"time_s": 230, "method": "wazari", "gs": False},
    {"time_s": 60,  "method": "ippon",  "gs": False},
    {"time_s": 70,  "method": "ippon",  "gs": False},
    {"time_s": 80,  "method": "ippon",  "gs": False},
    {"time_s": 220, "method": "ippon",  "gs": False},
    {"time_s": 195, "method": "wazari", "gs": False},
    {"time_s": 185, "method": "ippon",  "gs": False},
    {"time_s": 175, "method": "wazari", "gs": False},
    {"time_s": 90,  "method": "ippon",  "gs": False},
    {"time_s": 55,  "method": "ippon",  "gs": False},
    {"time_s": 205, "method": "ippon",  "gs": False},
    {"time_s": 215, "method": "wazari", "gs": False},
    {"time_s": 110, "method": "ippon",  "gs": False},
    {"time_s": 35,  "method": "ippon",  "gs": False},
    {"time_s": 240, "method": "wazari", "gs": False},
    {"time_s": 170, "method": "ippon",  "gs": False},
]

# -- Classification --
def classify(row):
    """
    Fresh    = Golden Score (both athletes sustained output past 4 mins)
    Fatigued = Shido win (passivity penalty = fatigue signal)
    Excluded = ended before 2 mins or technique finish (ambiguous)
    """
    if not row["gs"] and row["time_s"] < 120:
        return "excluded"
    if row["gs"]:
        return "fresh"
    if any(x in row["method"] for x in ["shido", "hansoku"]):
        return "fatigued"
    return "excluded"

# -- Run --
all_matches = matches_2024 + matches_2023 + matches_2022
df = pd.DataFrame(all_matches)
df["classification"] = df.apply(classify, axis=1)

fresh    = len(df[df["classification"] == "fresh"])
fatigued = len(df[df["classification"] == "fatigued"])
total    = fresh + fatigued

# -- Output --
alpha = fresh / total
beta  = fatigued / total

print(f"Total matches: {len(df)}")
print(f"Classifiable:  {total}")
print(f"alpha = P(Fresh)    = {fresh}/{total} = {alpha:.4f}")
print(f"beta  = P(Fatigued) = {fatigued}/{total} = {beta:.4f}")

# Output:
# Total matches: 72
# Classifiable:  16
# alpha = P(Fresh)    = 9/16 = 0.5625
# beta  = P(Fatigued) = 7/16 = 0.4375
