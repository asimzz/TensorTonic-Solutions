import numpy as np
from scipy.stats import f

def anova_f_test(groups: list) -> list:
    """
    Returns the F-statistic, degrees of freedom, p-value, and decision.
    """
    alpha = 0.05
    arrays = [np.asarray(g, dtype=np.float64) for g in groups]
    
    k = len(arrays)                          
    ns = np.array([a.size for a in arrays])  
    N = int(ns.sum())                        
    
    df_between = k - 1
    df_within = N - k
    
    
    group_sums = np.array([a.sum() for a in arrays])
    group_means = group_sums / ns
    grand_mean = group_sums.sum() / N
    
    
    ss_between = float(np.sum(ns * (group_means - grand_mean) ** 2))
    ss_within = float(sum(np.dot(a - m, a - m) for a, m in zip(arrays, group_means)))
    
    
    ms_between = ss_between / df_between
    ms_within = ss_within / df_within
    f_stat = float(ms_between / ms_within)
    
    
    p_value = float(f.sf(f_stat, df_between, df_within))
    
    return [f_stat, df_between, df_within, p_value, p_value < alpha]
   
    
