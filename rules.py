def risk_level(speed, limit, distance, braking_distance, signal):
    score = 0
    if speed > limit:
        score += 30
    if distance < braking_distance:
        score += 40
    score += {"RED": 30, "YELLOW": 10}.get(signal, 0)
    level = "HIGH" if score >= 70 else "MEDIUM" if score >= 30 else "SAFE"
    return score, level
