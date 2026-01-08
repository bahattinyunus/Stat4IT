import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def analyze_latency():
    """
    Simulates and analyzes web server latency data.
    Web sunucusu gecikme verilerini simüle eder ve analiz eder.
    """
    print("--- 📊 BT Sistem Gecikme Analizi (IT System Latency Analysis) ---")

    # 1. Sentetik Veri Oluşturma (Generate Synthetic Data)
    # Çoğu istek hızlıdır (100ms merkezli Normal dağılım)
    fast_requests = np.random.normal(loc=100, scale=20, size=9500)
    
    # Bazı istekler GC duraklamaları veya DB kilitleri nedeniyle yavaştır (800ms merkezli Normal dağılım)
    slow_requests = np.random.normal(loc=800, scale=100, size=500)
    
    # Verileri birleştir
    latencies = np.concatenate([fast_requests, slow_requests])
    df = pd.DataFrame(latencies, columns=['latency_ms'])

    # 2. İstatistikleri Hesapla (Calculate Statistics)
    mean_val = df['latency_ms'].mean()
    median_val = df['latency_ms'].median()
    p95 = df['latency_ms'].quantile(0.95)
    p99 = df['latency_ms'].quantile(0.99)
    std_dev = df['latency_ms'].std()

    # 3. Sonuçları Çıktıla (Output Results)
    print(f"Toplam İstek Sayısı: {len(df)}")
    print(f"Ortalama Gecikme (Mean):   {mean_val:.2f} ms (Aykırı değerler nedeniyle yanıltıcı derecede yüksek)")
    print(f"Medyan Gecikme (Median):   {median_val:.2f} ms (Gerçek tipik deneyim)")
    print(f"Standart Sapma (Std Dev):  {std_dev:.2f} ms (Yüksek değişkenlik)")
    print("-" * 30)
    print("Hizmet Düzeyi Hedefleri (SLO'lar):")
    print(f"p95 Gecikmesi:    {p95:.2f} ms (Kullanıcıların %95'i bundan daha iyisini görüyor)")
    print(f"p99 Gecikmesi:    {p99:.2f} ms (Kuyruk gecikmesi - Tail Latency)")

    # 4. Yorumlama (Interpretation)
    if mean_val > median_val * 2:
        print("\n⚠️  UYARI: Önemli ölçüde çarpık dağılım algılandı!")
        print("    Ortalama (Mean), Medyan'dan çok daha yüksek. Yavaş isteklerin 'uzun kuyruğunu' (long tail) araştırın.")
    else:
        print("\n✅ Sistem performansı nispeten tutarlı.")

if __name__ == "__main__":
    # Kütüphanelerin yüklü olup olmadığını kontrol et, aksi takdirde talimat yazdır
    try:
        analyze_latency()
    except ImportError as e:
        print("Hata: Eksik kütüphaneler.")
        print("Lütfen şunu çalıştırın: pip install numpy pandas matplotlib")
