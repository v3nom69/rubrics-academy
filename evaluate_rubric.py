import json

with open("james_columna_rubrics_academy_v2.json", "r", encoding="utf-8") as f:
    data = json.load(f)

max_weight = data["max_positive_weight"]
threshold = data["pass_threshold_pct"]

for model in ["defaultA", "defaultB"]:
    score = sum(item["weight"] for item in data["audited_rubric_v2"] if item[model])
    pct = round((score / max_weight) * 100, 1)
    status = "PASS" if pct >= threshold else "FAIL"
    print(f"{model}: {score}/{max_weight} ({pct}%) -> {status}")
