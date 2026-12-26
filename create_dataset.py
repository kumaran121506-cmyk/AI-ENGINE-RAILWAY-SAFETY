import pandas as pd
import random
from rules import risk_level

random.seed(42)

data = []

for i in range(5000):
    train_speed = random.randint(40, 130)
    speed_limit = random.choice([80, 90, 100, 110, 120])
    distance = random.randint(100, 2000)
    braking_distance = random.randint(100, 800)
    signal_status = random.choice(["GREEN", "YELLOW", "RED"])
    direction = random.choice(["NORTH", "SOUTH", "EAST", "WEST"])

    risk_score, level = risk_level(
        train_speed, speed_limit, distance, braking_distance, signal_status
    )

    data.append([
        train_speed,
        speed_limit,
        distance,
        braking_distance,
        signal_status,
        direction,
        risk_score,
        level
    ])

columns = [
    "train_speed",
    "speed_limit",
    "distance",
    "braking_distance",
    "signal_status",
    "direction",
    "risk_score",
    "risk_level"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("railway_safety_dataset.csv", index=False)

print("Railway safety dataset created successfully!")
print("Total records:", len(df))
print(df.head())