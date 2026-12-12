def mc_policy_evaluation(episodes: list, gamma: float, num_states: int) -> list:
    """
    Returns first-visit state values; unvisited states are 0.0. Rounding to four decimals is optional.
    """
    returns_sum = [0.0] * num_states
    returns_count = [0] * num_states

    for episode in episodes:
        # Map each state in the episode to its first-visit time step
        first_visit = {}
        for t, (state, _) in enumerate(episode):
            if state not in first_visit:
                first_visit[state] = t

        # Traverse backward to calculate discounted return G
        G = 0.0
        for t in range(len(episode) - 1, -1, -1):
            state, reward = episode[t]
            G = reward + gamma * G

            
            if first_visit[state] == t:
                returns_sum[state] += G
                returns_count[state] += 1

    return [
        round(returns_sum[s] / returns_count[s], 4) if returns_count[s] > 0 else 0.0
        for s in range(num_states)
    ]