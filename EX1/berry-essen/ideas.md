## **Terminology and ideas index**

### **Probability theory**

| Term                             | Meaning                                                                                  |
| -------------------------------- | ---------------------------------------------------------------------------------------- |
| **i.i.d.**                       | Independent and identically distributed random variables.                                |
| **Law of Large Numbers (LLN)**   | The empirical average converges to the expectation.                                      |
| **Central Limit Theorem (CLT)**  | The normalized sum converges in distribution to a Gaussian.                              |
| **Normalization**                | Centering and scaling a random variable to obtain zero mean and unit variance.           |
| **Convergence in distribution**  | Convergence of CDFs at continuity points of the limiting CDF.                            |
| **Universality**                 | The emergence of the same limiting distribution from different underlying distributions. |
| **Berry–Esseen inequality (BE)** | A quantitative upper bound on the error of the Gaussian approximation.                   |

### **Computational probability and statistics**

| Term                                       | Meaning                                                                     |
| ------------------------------------------ | --------------------------------------------------------------------------- |
| **Monte Carlo simulation**                 | Approximating mathematical quantities through repeated random sampling.     |
| **Cumulative distribution function (CDF)** | \\(F_X(z)=\Pr(X\leq z)\\).                                                  |
| **Empirical CDF (ECDF)**                   | An approximation of the CDF constructed from observed samples.              |
| **Sampling error**                         | The discrepancy between an empirical estimate and its theoretical quantity. |
| **Kolmogorov distance**                    | The maximum absolute difference between two CDFs.                           |

### **Asymptotic and numerical analysis**

| Term                                   | Meaning                                                                                 |
| -------------------------------------- | --------------------------------------------------------------------------------------- |
| **Qualitative convergence**            | Establishing that a sequence converges, without specifying how quickly.                 |
| **Quantitative convergence**           | Characterizing convergence through explicit error bounds.                               |
| **Convergence rate**                   | How quickly the approximation error decreases.                                          |
| **Asymptotic analysis**                | Studying mathematical behavior as a parameter tends to infinity.                        |
| **Supremum norm (**\\(L^\infty\\)**)** | Measuring the largest absolute discrepancy between functions in this CDF setting.       |
| **Big-O notation**                     | Characterizing an asymptotic upper bound.                                               |
| **Power-law decay**                    | Error decreasing according to \\(Cn^{-\alpha}\\).                                       |
| **Log-log scale**                      | A logarithmic transformation of both axes that converts power laws into straight lines. |
| **Linear regression**                  | Used here to estimate the empirical convergence exponent.                               |
| **Sharpness of a bound**               | Whether a theoretical bound captures the actual behavior or convergence rate.           |

### **Core mathematical relationships**

| Concept               | Expression                                           |
| --------------------- | ---------------------------------------------------- |
| Law of Large Numbers  | \\(\bar X_n\xrightarrow{P}\mu\\)                     |
| Central Limit Theorem | \\(Z_n\xrightarrow{d}\mathcal N(0,1)\\)              |
| Kolmogorov distance   | \\(D_n=\\\|F_n-\Phi\\\|\_\infty\\)                   |
| Berry–Esseen rate     | \\(D_n=O(n^{-1/2})\\)                                |
| Monte Carlo error     | \\(\\\|\widehat F_n-F_n\\\|\_\infty=O_p(M^{-1/2})\\) |
| Log-log linearization | \\(\log D_n\approx\log C-\alpha\log n\\)             |

### **General methodology**

The overarching applied mathematics methodology introduced in this exercise is:

**Qualitative convergence**

**Definition of an error metric**

**Theoretical error bound**

**Numerical simulation**

**Empirical convergence rate estimation**

**Assessment of theoretical sharpness**

This methodology is transferable to numerical analysis, optimization, statistical learning theory, and approximation theory.
