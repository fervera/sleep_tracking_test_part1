from .utils import compute_sleep_score

def overall_average_duration(records):
    total, count = 0, 0
    for record in records:
        for d, _ in record.segments:
            total += d
            count += 1
    return round(total / count, 2) if count else 0

def best_sleep_day(records):
    if not records:
        return None
    return max(records, key=lambda r: r.average_sleep_score()).date

def detect_under_sleep_days(records, threshold=6):
    return [r.date for r in records if any(d < threshold for d, _ in r.segments)]

def detect_spike(durations, *, threshold=2):
    for i in range(1, len(durations)):
        if abs(durations[i] - durations[i-1]) >= threshold:
            return True
    return False

def duration_trend(durations):
    trend = []
    for i in range(1, len(durations)):
        if durations[i] > durations[i-1]:
            trend.append('up')
        elif durations[i] < durations[i-1]:
            trend.append('down')
        else:
            trend.append('same')
    return trend

def average_sleep_score_across_days(records):
    scores, count = 0, 0
    for r in records:
        for d, q in r.segments:
            scores += compute_sleep_score(d, q)
            count += 1
    return round(scores / count, 2) if count else 0
