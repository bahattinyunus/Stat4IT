import numpy as np
from scipy import stats

def run_ab_test():
    """
    Canary Release (A/B Test) simulation.
    Comparing Latency of Control Group (v1) vs Treatment Group (v2).
    """
    print("--- 🧪 A/B Testi Simülasyonu (Canary Deployment) ---")

    # 1. Veri Oluşturma (Simülasyon)
    # Kontrol Grubu (Mevcut Sürüm): Ort 250ms, StdDev 50ms
    control_latency = np.random.normal(loc=250, scale=50, size=1000)
    
    # Deney Grubu (Yeni Sürüm): Ort 245ms (Sadece 5ms iyileşme), StdDev 55ms
    treatment_latency = np.random.normal(loc=245, scale=55, size=1000)

    # 2. Tanımlayıcı İstatistikler
    mean_c = np.mean(control_latency)
    mean_t = np.mean(treatment_latency)
    
    print(f"Kontrol Grubu (v1) Ortalaması: {mean_c:.2f} ms")
    print(f"Deney Grubu   (v2) Ortalaması: {mean_t:.2f} ms")
    print(f"Gözlemlenen Fark:              {mean_c - mean_t:.2f} ms")
    print("-" * 30)

    # 3. İstatistiksel Hipotez Testi (T-Test)
    # Bağımsız iki örneklem T-Testi
    t_stat, p_val = stats.ttest_ind(control_latency, treatment_latency)
    
    print(f"T-İstatistiği: {t_stat:.4f}")
    print(f"P-Değeri:      {p_val:.4f}")
    print("-" * 30)

    # 4. Karar Verme (Alpha = 0.05)
    alpha = 0.05
    if p_val < alpha:
        print("✅ SONUÇ: İstatistiksel olarak ANLAMLI fark.")
        print("   Yeni sürüm (v2) gerçekten performans farkı yaratıyor.")
        print("   -> Dağıtımı %100'e çıkarın (Rollout).")
    else:
        print("❌ SONUÇ: İstatistiksel olarak ANLAMSIZ fark.")
        print("   Gözlemlenen fark muhtemelen şans eseri oluştu.")
        print("   -> Dağıtımı durdurun, optimizasyon yapın.")

if __name__ == "__main__":
    run_ab_test()
