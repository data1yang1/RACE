def should_expand(predicted_gain: float, predicted_loss: float, predicted_cost: float,
                  cost_penalty: float = 0.0, threshold: float = 0.0) -> bool:
    """Illustrative conditional-expansion gate."""
    score = predicted_gain - predicted_loss - cost_penalty * predicted_cost
    return score > threshold
