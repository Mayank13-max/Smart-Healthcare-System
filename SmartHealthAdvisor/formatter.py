def format_output(disease, score, matched, advice):
    return (
        f"\nDisease: {disease}\n"
        f"Confidence: {score*100:.1f}%\n"
        f"Matched Symptoms: {', '.join(matched)}\n"
        f"Advice: {advice}\n"
        + "-" * 50 + "\n"
    )
