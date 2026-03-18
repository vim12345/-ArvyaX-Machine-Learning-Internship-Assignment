def decision_engine(state, intensity, stress, energy, time, confidence):

    if confidence < 0.5:
        return "pause", "later_today"

    if stress >= 8:
        return "box_breathing", "now"

    if intensity >= 4:
        if state in ["anxious", "stressed"]:
            return "grounding", "now"
        if state in ["sad"]:
            return "journaling", "within_15_min"

    if energy <= 3:
        if time in ["night", "evening"]:
            return "rest", "tonight"
        return "light_planning", "within_15_min"

    if energy >= 7 and stress <= 4:
        return "deep_work", "now"

    if stress >= 5:
        return "movement", "within_15_min"

    return "pause", "later_today"
