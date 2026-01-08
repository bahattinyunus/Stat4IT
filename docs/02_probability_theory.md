# Probability & Reliability for IT Systems

Probability theory is the backbone of **Site Reliability Engineering (SRE)**. It helps us predict failures, capacity needs, and system behavior under load.

## 1. Key Distributions in IT

### Poisson Distribution
*   **Concept:** Models the number of events occurring in a fixed interval.
*   **IT Scenario:** Requests per second (RPS) hitting a web server.
*   **Why it matters:** It helps in **Capacity Planning**. If your average RPS is 100, Poisson allows you to calculate the probability of hitting 150 RPS (spike) and whether your server can handle it.

### Exponential Distribution
*   **Concept:** Models the time *between* events in a Poisson process.
*   **IT Scenario:** Time between server failures or time between incoming requests.
*   **Why it matters:** Used to model **MTTF (Mean Time To Failure)**.

## 2. Reliability Metrics

### MTTF (Mean Time To Failure)
The average time a system runs before failing.
> High MTTF = High Reliability.

### MTTR (Mean Time To Recovery)
The average time it takes to restore the system after a failure.
> Low MTTR = High Maintainability.

### Availability (Uptime)
The probability that a system is operational at any given time.

$$ Availability = \frac{MTTF}{MTTF + MTTR} $$

*   **99.9% (Three Nines):** ~8.76 hours of downtime per year.
*   **99.99% (Four Nines):** ~52 minutes of downtime per year.
*   **99.999% (Five Nines):** ~5 minutes of downtime per year.

## 3. The "n+1" Redundancy Rule

Probability teaches us that components *will* fail. To increase availability, we use redundancy.

*   **P(System Down)** = Probability that ALL replicas fail simultaneously.
*   If one server has a 1% chance of failing ($P=0.01$), two independent servers having a simultaneous failure is $0.01 * 0.01 = 0.0001$ (0.01%).

## 4. Error Budgets

An internal SRE metric.
> Error Budget = 1 - Reliability Goal

If your goal is 99.9% availability, your error budget is 0.1%.
*   If you have budget left: **Deploy freely.**
*   If budget is exhausted: **Freeze deployments** and focus on stability.
