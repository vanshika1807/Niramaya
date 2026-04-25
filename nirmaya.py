import json

def analyze_patient(data: dict):
    risks = []
    suggestions = []

    # Basic rule-based analysis
    if data.get("bp", 0) > 140:
        risks.append("⚠️ High Blood Pressure (Hypertension Risk)")
        suggestions.append("Reduce salt intake, exercise regularly, consult a doctor")

    if data.get("glucose", 0) > 180:
        risks.append("⚠️ High Blood Sugar (Diabetes Risk)")
        suggestions.append("Monitor sugar levels, follow diabetic diet, consult a specialist")

    if data.get("age", 0) > 50:
        risks.append("⚠️ Age-related cardiovascular risk")
        suggestions.append("Regular health screenings recommended")

    if not risks:
        risks.append("✅ No immediate critical risks detected")
        suggestions.append("Maintain a healthy lifestyle")

    return {
        "risks": risks,
        "suggestions": suggestions
    }


def handle_request(input_text: str):
    try:
        # Try parsing JSON input
        data = json.loads(input_text)
    except:
        return "❌ Invalid input. Please provide patient data in JSON format."

    result = analyze_patient(data)

    # Format response nicely
    response = "🧠 *NiramayaAI Clinical Insights*\n\n"

    response += "🔍 **Detected Risks:**\n"
    for r in result["risks"]:
        response += f"- {r}\n"

    response += "\n💡 **Recommendations:**\n"
    for s in result["suggestions"]:
        response += f"- {s}\n"

    return response