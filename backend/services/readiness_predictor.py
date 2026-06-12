def predict_readiness(ats_score):

    if ats_score >= 80:
        return "Interview Ready"

    elif ats_score >= 60:
        return "Almost Ready"

    else:
        return "Needs Preparation"