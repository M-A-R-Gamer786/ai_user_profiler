def explain(features, baseline):
    explanations = []

    for col in features.columns:
        delta = features[col].iloc[0] - baseline[col]
        if abs(delta) > baseline[col] * 0.4:
            explanations.append(
                f"{col} deviated by {delta:.2f}"
            )

    return explanations
