def bayesian_update(prior_alpha: float, prior_beta: float, successes: int, failures: int) -> dict:
    """
    Returns posterior parameters and prior and posterior means.
    """
    posterior_alpha = prior_alpha + successes
    posterior_beta = prior_beta + failures
    n = successes + failures
    priors_sum = prior_alpha + prior_beta
    priors_sum_n = priors_sum + n
    prior_mean = prior_alpha / priors_sum
    
    if n > 0:
        posterior_mean =  (priors_sum / (priors_sum_n)) * (prior_mean) + (n/(priors_sum_n)) * (successes/n) 

    else:
        posterior_mean =  (priors_sum / (priors_sum_n)) * (prior_mean)

    return {
        "posterior_alpha": posterior_alpha,
        "posterior_beta": posterior_beta,
        "posterior_mean": posterior_mean,
        "prior_mean": prior_mean
    }
