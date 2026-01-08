# 🎲 Masterclass: Olasılık Teorisi & Site Güvenilirlik Mühendisliği (SRE)

> "Umut bir strateji değildir. Olasılık öyledir."

BT Mimarisinde, Olasılık Teorisi soyut değildir; güvenilirliğin fiziğidir. Görünüşte hesaplanamaz olanı hesaplamamızı sağlar: Sunucu ne zaman çökecek? Veri çarpışması (collision) ne kadar olası? Bu trafik ani artışı ne kadar önemli?

---

## 1. BT'de Temel Olasılık Dağılımları

### Poisson Dağılımı
Bu, olayların akışını modellememizi sağlar.

$$ P(\text{t aralığında k olay}) = \frac{\lambda^k e^{-\lambda}}{k!} $$

*   **Mühendislik Bağlamı:** **Trafik Varış Oranları**.
*   **Senaryo:** Sunucunuz ortalama 100 İstek/Saniye (RPS) alıyor ($\lambda = 100$).
*   **Uygulama:** 150 RPS'ye ani bir artış olasılığını matematiksel olarak hesaplayabilirsiniz. Olasılık önemliyse (örn. > %1), bunu karşılamak için ekstra kapasite sağlamalısınız. Çok küçükse, riski kabul edebilirsiniz.

### Üstel Dağılım (Exponential Distribution)
Bu, bir Poisson sürecindeki olaylar *arasındaki* süreyi modeller.

$$ f(x) = \lambda e^{-\lambda x} $$

*   **Mühendislik Bağlamı:** **Arıza Modelleme**.
*   **Senaryo:** Bir sonraki sabit disk arızasına veya servis çökmesine kadar geçecek süreyi tahmin etme.
*   **Hafızasızlık:** Üstel dağılımın ilginç bir özelliği "hafızasız" olmasıdır. 5 yıl dayanmış bir sabit diskin bu modelde hemen bozulması "gerektiği" anlamına gelmez (gerçekte donanım aşınması Weibull dağılımını izlese de). Yazılım hataları (buglar) için üstel dağılım harika bir yaklaşımdır.

---

## 2. Güvenilirlik Matematiği ("Dokuzların" Bilimi)

Güvenilirlik, bir sistemin belirli bir süre boyunca gerekli işlevini yerine getirme olasılığıdır.

### Temel Metrikler

#### MTTF (Mean Time To Failure - Arızalar Arası Ortalama Süre)
Onarılamayan bir bileşenin beklenen ömrü (veya onarılabilir olanlar için bir sonraki arızaya kadar geçen süre).
> **Hedef:** MTTF'yi en üst düzeye çıkarın.

#### MTTR (Mean Time To Recovery - Onarım İçin Ortalama Süre)
Arızalı bir bileşeni onarmak için gereken ortalama süre. Bu, tespit süresini, teşhis süresini ve düzeltme süresini içerir.
> **Hedef:** MTTR'yi en aza indirin. (Otomasyon burada anahtardır).

### Erişilebilirliği (Uptime) Hesaplama

Erişilebilirlik ($A$), bir sistemin çalışır durumda olduğu sürenin oranıdır.

$$ A = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}} $$

| Erişilebilirlik | Yıllık Kesinti Süresi | Aylık Kesinti Süresi | Derecelendirme |
| :--- | :--- | :--- | :--- |
| **%99.0** (İki Dokuz) | 3.65 gün | 7.31 saat | Vasat |
| **%99.9** (Üç Dokuz) | 8.76 saat | 43.8 dakika | Standart |
| **%99.99** (Dört Dokuz) | 52.6 dakika | 4.38 dakika | Yüksek Performans |
| **%99.999** (Beş Dokuz) | 5.26 dakika | 26 saniye | Kritik (Telco/Finans) |

---

## 3. Yedeklilik & Arıza Olasılığı

Tek bir sunucunun belirli bir arıza olasılığı ($P_f$) vardır. Güvenilirliği artırmak için sadece "daha iyi" bir sunucu satın almayız; yedeklilik (redundancy) ekleriz.

### Paralel Sistemlerin Matematiği
2 sunucunuz varsa, sistem yalnızca **HER İKİ** sunucu da aynı anda çökerse devre dışı kalır.

$$ P(\text{Sistem Çökük}) = P(\text{Sunucu 1 Çöktü}) \times P(\text{Sunucu 2 Çöktü}) $$

*   **Senaryo:** %99 erişilebilirliğe sahip bir sunucunuz var ($P_f = 0.01$).
*   **Tek Sunucu Erişilebilirliği:** %99.
*   **İki Sunucu (Yedekli) Erişilebilirliği:**
    *   İkisinin de çökme olasılığı: $0.01 \times 0.01 = 0.0001$.
    *   Sistem Erişilebilirliği: $1 - 0.0001 = 0.9999$ (**%99.99**).

> **Mimari İçgörü:** Sadece ikinci bir emtia sunucusu ekleyerek, yılda "Üç Günlük Kesinti Süresinden" "52 Dakikalık Kesinti Süresine" geçiş yaptınız. N+1 mimarisinin gücü budur.

---

## 4. Hata Bütçeleri: Mühendisliğin Finansal Modeli

Google'ın SRE felsefesi, Güvenilirliği bir para birimi olarak ele alır.

*   **Kısıt:** %100 güvenilirlik imkansızdır ve sonsuz derecede pahalıdır.
*   **Hedef:** Kabul edilebilir bir başarısızlık oranı tanımlayın (örneğin, %99.9).
*   **Bütçe:** Kalan %0.1 sizin **Hata Bütçenizdir**.

$$ \text{Hata Bütçesi} = 1 - \text{SLO} $$

### Bütçeyi Yönetmek
1.  **İnovasyon Aşaması:** Hata bütçeniz kaldığı sürece (örneğin, çalışma süresi %99.95), riskli özellikleri zorlayabilir, "dark launch"lar yapabilir ve deneyebilirsiniz.
2.  **İstikrar Aşaması:** Bütçenizi tüketirseniz (örneğin, çalışma süresi %99.8'e düşerse), tüm özellik dağıtımlarını **DURDURURSUNUZ**. Tüm mühendislik ekibi, bütçe yenilenene kadar teknik borcu ve istikrarı düzeltmeye odaklanır.

Bu, teşvikleri hizalar: Geliştiriciler (feature shipping) yeni özellikler göndermek ister (bu yüzden bütçeyi dolu tutmak için kararlı kod yazarlar) ve Operasyon ekipleri istikrar ister (ve bütçe bunu zorunlu kılar).
