# Applying Bayes' theorem to one of these trading scenarios, such as:
# Market regime detection (updating Bull vs. Bear probabilities with daily returns)

import numpy as np
from scipy.stats import norm


def detect_market_regime(returns, bull_params, bear_params, transition_prob=0.98):
  """
    Sequentially updates Bull vs. Bear regime probabilities using Bayes' theorem.
    
    Parameters:
    - returns: Array of daily percentage returns (e.g., 0.01 for +1%).
    - bull_params: Tuple of (mean, std_dev) for a Bull market.
    - bear_params: Tuple of (mean, std_dev) for a Bear market.
    - transition_prob: Probability of remaining in the same regime the next day.
    """
  # Start with an equal 50/50 prior belief
  p_bull = 0.50
  p_bear = 0.50

  bull_probs = []
  bear_probs = []

  for r in returns:
    # 1. Prediction Step: Account for regime stickiness (Markov transition)
    prior_bull = (p_bull * transition_prob) + (p_bear * (1 - transition_prob))
    prior_bear = (p_bear * transition_prob) + (p_bull * (1 - transition_prob))

    # 2. Likelihood Step: How likely is today's return in each regime?
    lik_bull = norm.pdf(r, loc=bull_params[0], scale=bull_params[1])
    lik_bear = norm.pdf(r, loc=bear_params[0], scale=bear_params[1])

    # 3. Bayes Update Step: Posterior = (Likelihood * Prior) / Total Evidence
    evidence = (lik_bull * prior_bull) + (lik_bear * prior_bear)
    p_bull = (lik_bull * prior_bull) / evidence
    p_bear = (lik_bear * prior_bear) / evidence

    bull_probs.append(p_bull)
    bear_probs.append(p_bear)

  return np.array(bull_probs), np.array(bear_probs)


# --- Simulation Example ---
np.random.seed(42)

# Define regime characteristics: (daily_mean, daily_volatility)
bull_regime = (0.0008, 0.008)  # +0.08% mean, 0.8% daily volatility
bear_regime = (-0.0015, 0.022)  # -0.15% mean, 2.2% daily volatility

# Simulate 60 days: 20 Bull days -> 20 Bear crash days -> 20 Bull recovery days
simulated_returns = np.concatenate([
    np.random.normal(*bull_regime, 20),
    np.random.normal(*bear_regime, 20),
    np.random.normal(*bull_regime, 20),
])

bull_p, bear_p = detect_market_regime(
    simulated_returns, bull_regime, bear_regime
)

# Print key transition snapshots
for day in:
  print(
      f"Day {day+1:2d} | Return: {simulated_returns[day]:+6.2%} | "
      f"P(Bull): {bull_p[day]:6.2%} | P(Bear): {bear_p[day]:6.2%}"
  )

