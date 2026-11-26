import csv

requirements = [
    {"id": 1, "name": "Validate PAN number format", "rules": True},
    {"id": 2, "name": "Predict customer cancellations", "learn": True, "predict": True, "data": True},
    {"id": 3, "name": "Summarise support emails", "generate": True, "unstructured": True},
    {"id": 4, "name": "Detect defects in product photos", "learn": True, "image": True, "data": True},
    {"id": 5, "name": "Calculate GST on an invoice", "rules": True},
    {"id": 6, "name": "Forecast weekly product demand", "learn": True, "predict": True, "data": True},
    {"id": 7, "name": "Answer HR questions from policy PDF", "generate": True, "unstructured": True},
    {"id": 8, "name": "Sort invoices by amount", "rules": True},
    {"id": 9, "name": "Prepare monthly sales dashboard", "history": True, "data": True},
    {"id": 10, "name": "Identify unusual expense claims", "learn": True, "predict": True, "data": True}
]

stages = {
    "Analytics/BI": [
        ("Problem framing", "Choose useful KPIs", "Business Analyst"),
        ("Data", "Collect and clean business records", "Data Engineer"),
        ("Model/analysis", "Create reports and charts", "BI Analyst"),
        ("Deployment", "Publish the dashboard", "BI Developer"),
        ("Monitoring", "Check refresh and report accuracy", "BI Analyst")
    ],
    "Classical ML": [
        ("Problem framing", "Define the prediction target", "Product Owner"),
        ("Data", "Prepare historical records", "Data Engineer"),
        ("Model/analysis", "Train and test a baseline model", "Data Scientist"),
        ("Deployment", "Connect predictions to the application", "ML Engineer"),
        ("Monitoring", "Check accuracy and data drift", "ML Engineer")
    ],
    "Deep Learning": [
        ("Problem framing", "Define defect categories", "Product Owner"),
        ("Data", "Collect and label product photos", "Data Engineer"),
        ("Model/analysis", "Train an image recognition model", "DL Engineer"),
        ("Deployment", "Connect the model to inspection", "ML Engineer"),
        ("Monitoring", "Review missed defects and false alarms", "Quality Team")
    ],
    "Generative AI": [
        ("Problem framing", "Define what the assistant can answer", "Product Owner"),
        ("Data", "Prepare approved text and policy documents", "Data Engineer"),
        ("Model/analysis", "Test a language model with retrieved content", "GenAI Engineer"),
        ("Deployment", "Add the assistant to the application", "Software Engineer"),
        ("Monitoring", "Review answer quality and privacy", "AI Team")
    ]
}

def decide(item):
    if item.get("rules"):
        return "No AI (rules/code)", "Fixed rules or a direct calculation are enough."
    if item.get("generate"):
        return "Generative AI", "The task needs text generation or summarisation."
    if item.get("image"):
        return "Deep Learning", "The task needs visual pattern recognition."
    if item.get("learn") and item.get("predict"):
        return "Classical ML", "The task learns patterns from past data to predict an outcome."
    if item.get("history"):
        return "Analytics/BI", "The task mainly summarises historical data."
    return "No AI (rules/code)", "A simple program is sufficient."

def assess(items):
    if not items:
        raise ValueError("Requirement list cannot be empty.")
    ids = [x["id"] for x in items]
    if len(ids) != len(set(ids)):
        raise ValueError("Requirement IDs must be unique.")
    result = []
    for item in items:
        category, reason = decide(item)
        risk = {
            "No AI (rules/code)": "Incorrect rules or invalid inputs.",
            "Analytics/BI": "Old or inconsistent data may mislead users.",
            "Classical ML": "Poor training data or changing patterns may reduce accuracy.",
            "Deep Learning": "Poor photos or missing defect examples may cause missed defects.",
            "Generative AI": "Answers may be incorrect or expose private information."
        }[category]
        next_step = {
            "No AI (rules/code)": "Write the rules and test valid and invalid inputs.",
            "Analytics/BI": "Agree on KPIs and find the source data.",
            "Classical ML": "Check historical data quality and prediction labels.",
            "Deep Learning": "Collect and label representative product photos.",
            "Generative AI": "Prepare approved documents and define answer checks."
        }[category]
        result.append({"id": item["id"], "requirement": item["name"], "decision": category,
                       "reasons": reason, "risks": risk, "first_next_step": next_step})
    return result

def save_report(rows):
    with open("suitability_report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def main():
    assert decide(requirements[0])[0] == "No AI (rules/code)"
    assert decide(requirements[4])[0] == "No AI (rules/code)"
    assert decide(requirements[3])[0] == "Deep Learning"
    assert decide(requirements[2])[0] == "Generative AI"
    assert decide(requirements[1])[0] == "Classical ML"
    rows = assess(requirements)
    for row in rows:
        print(f'{row["id"]}. {row["requirement"]}: {row["decision"]}')
        print("   Reason:", row["reasons"])
        print("   Risk:", row["risks"])
        print("   Next:", row["first_next_step"])
        if row["decision"] in stages:
            for stage, task, role in stages[row["decision"]]:
                print(f"   {stage}: {task} ({role})")
    save_report(rows)
    print("\nTests passed. suitability_report.csv created.")

if __name__ == "__main__":
    main()
