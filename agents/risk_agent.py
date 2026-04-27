def kelly_formula(win_prob, odds=1):
    q = 1 - win_prob
    b = odds

    kelly = (b * win_prob - q) / b

    return max(round(kelly * 100, 2), 0)
