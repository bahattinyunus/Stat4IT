import random
import statistics

def simulate_system_availability(days=365, failures_per_year=10, repair_time_hours=1):
    """
    Simulates system uptime based on MTTF and MTTR.
    """
    print("--- ⚙️ System Reliability Simulation ---")

    # Metrics
    total_hours = days * 24
    mttf_hours = total_hours / failures_per_year
    mttr_hours = repair_time_hours

    # Theoretical Availability
    availability_theoretical = mttf_hours / (mttf_hours + mttr_hours)
    
    print(f"Simulation Duration: {days} days ({total_hours} hours)")
    print(f"Expected Failures:   {failures_per_year}")
    print(f"MTTF (Mean Time To Failure): {mttf_hours:.2f} hours")
    print(f"MTTR (Mean Time To Recovery): {mttr_hours:.2f} hours")
    print("-" * 30)

    # Simulation approach:
    # Iterate through potential failures
    actual_downtime = 0
    failure_count = 0
    
    # We simulate time passing until we exceed total_hours
    current_time = 0
    while current_time < total_hours:
        # Time until next failure (Exponential distribution)
        time_to_fail = random.expovariate(1.0 / mttf_hours)
        current_time += time_to_fail
        
        if current_time >= total_hours:
            break
            
        # A failure occurred!
        failure_count += 1
        
        # Time to repair (Normal distribution variance for realism)
        # Assuming repair time varies slightly but averages to MTTR
        repair_time = max(0.1, random.gauss(mttr_hours, mttr_hours * 0.2))
        current_time += repair_time
        actual_downtime += repair_time

    # Calculate Actuals
    actual_availability = (total_hours - actual_downtime) / total_hours
    
    print(f"Actual Failures: {failure_count}")
    print(f"Total Downtime:  {actual_downtime:.2f} hours")
    print(f"Availability (Theoretical): {availability_theoretical:.5%}")
    print(f"Availability (Simulated):   {actual_availability:.5%}")
    
    # Check "Nines"
    if actual_availability > 0.9999:
        print("Rating: ⭐⭐⭐⭐ (Four Nines - Excellent)")
    elif actual_availability > 0.999:
        print("Rating: ⭐⭐⭐ (Three Nines - Standard)")
    else:
        print("Rating: ⭐⭐ (Needs Improvement)")

if __name__ == "__main__":
    simulate_system_availability(days=365, failures_per_year=5, repair_time_hours=2)
