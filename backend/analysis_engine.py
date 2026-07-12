# Analysis engine for performance feedback

def analyze_performance(score, total, weak_topics):
    """
    Analyze student performance and generate feedback
    """
    percentage = (score / total) * 100 if total > 0 else 0
    
    feedback = f"Your score: {score}/{total} ({percentage:.1f}%)"
    
    if weak_topics:
        feedback += "\nWeak areas: " + ", ".join(weak_topics.keys())
    
    return feedback