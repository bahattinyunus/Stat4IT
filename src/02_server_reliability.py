import random
import statistics

def simulate_system_availability(days=365, failures_per_year=10, repair_time_hours=1):
    """
    Simulates system uptime based on MTTF and MTTR.
    MTTF ve MTTR'ye dayalı olarak sistem çalışma süresini simüle eder.
    """
    print("--- ⚙️ Sistem Güvenilirlik Simülasyonu (System Reliability Simulation) ---")

    # Metrikler
    total_hours = days * 24
    mttf_hours = total_hours / failures_per_year
    mttr_hours = repair_time_hours

    # Teorik Erişilebilirlik (Theoretical Availability)
    availability_theoretical = mttf_hours / (mttf_hours + mttr_hours)
    
    print(f"Simülasyon Süresi: {days} gün ({total_hours} saat)")
    print(f"Beklenen Arızalar: {failures_per_year}")
    print(f"MTTF (Arızalar Arası Ortalama Süre): {mttf_hours:.2f} saat")
    print(f"MTTR (Onarım İçin Ortalama Süre):    {mttr_hours:.2f} saat")
    print("-" * 30)

    # Simülasyon yaklaşımı:
    # Potansiyel arızalar üzerinden yinele
    actual_downtime = 0
    failure_count = 0
    
    # Toplam saati (total_hours) aşana kadar zamanın geçmesini simüle ediyoruz
    current_time = 0
    while current_time < total_hours:
        # Bir sonraki arızaya kadar geçen süre (Üstel dağılım)
        time_to_fail = random.expovariate(1.0 / mttf_hours)
        current_time += time_to_fail
        
        if current_time >= total_hours:
            break
            
        # Bir arıza meydana geldi!
        failure_count += 1
        
        # Onarım süresi (Gerçekçilik için Normal dağılım varyansı)
        # Onarım süresinin biraz değiştiğini ancak ortalama MTTR olduğunu varsayıyoruz
        repair_time = max(0.1, random.gauss(mttr_hours, mttr_hours * 0.2))
        current_time += repair_time
        actual_downtime += repair_time

    # Gerçekleşenleri Hesapla
    actual_availability = (total_hours - actual_downtime) / total_hours
    
    print(f"Gerçekleşen Arızalar: {failure_count}")
    print(f"Toplam Kesinti Süresi: {actual_downtime:.2f} saat")
    print(f"Erişilebilirlik (Teorik):   {availability_theoretical:.5%}")
    print(f"Erişilebilirlik (Simüle):   {actual_availability:.5%}")
    
    # "Dokuzları" Kontrol Et
    if actual_availability > 0.9999:
        print("Derecelendirme: ⭐⭐⭐⭐ (Dört Dokuz - Mükemmel)")
    elif actual_availability > 0.999:
        print("Derecelendirme: ⭐⭐⭐ (Üç Dokuz - Standart)")
    else:
        print("Derecelendirme: ⭐⭐ (Geliştirilmesi Gerekiyor)")

if __name__ == "__main__":
    simulate_system_availability(days=365, failures_per_year=5, repair_time_hours=2)
