# 🧪 Masterclass: Çıkarımsal İstatistik & A/B Testi

> "Veri kendi başına konuşmaz; onu sorgulamanız gerekir."

Çıkarımsal istatistik, küçük bir veri örneğinden (sample) büyü hakkında (popülasyon) genelleme yapma sanatıdır. BT'de bu, **Karar Verme Mekanizmasıdır**. Bir özelliğin performansı iyileştirdiğini *sanmak* ile *bilmek* arasındaki farktır.

---

## 1. Hipotez Testi: Bilimsel Karar Verme

Her mühendislik değişikliği bir hipotezdir.
*   **Hipotez:** "Veritabanını PostgreSQL 17'ye yükseltmek, sorgu sürelerini azaltacaktır."
*   **Gerçek:** Bunu nasıl kanıtlarsınız?

### Boş Hipotez ($H_0$)
Her değişikliğin "hiçbir etkisi olmadığı" varsayımıdır.
> $H_0$: Yeni sürümün gecikme süresi = Eski sürümün gecikme süresi.

### Alternatif Hipotez ($H_1$)
Değişikliğin bir fark yarattığı iddiasıdır.
> $H_1$: Yeni sürümün gecikme süresi < Eski sürümün gecikme süresi.

Amacımız, verileri kullanarak $H_0$'ı **reddetmektir**.

---

## 2. P-Değeri (P-Value): Şans mı, Gerçek mi?

P-Değeri, gözlemlediğiniz farkın (örneğin, 10ms hızlanma) tamamen **şans eseri** oluşma olasılığıdır.

*   **P < 0.05:** İstatistiksel olarak anlamlı. Şans olma ihtimali %5'ten az. Hipoteziniz muhtemelen doğru.
*   **P > 0.05:** Anlamsız. Fark muhtemelen rastgele gürültü. Değişikliği geri alın.

> **Mühendislik Uyarısı:** Çok büyük veri setlerinde (milyonlarca istek), çok küçük farklar bile (0.01ms) "istatistiksel olarak anlamlı" çıkabilir. Bu yüzden her zaman **Etki Büyüklüğüne (Effect Size)** de bakın. İstatistiksel anlamlılık $\ne$ Pratik önem.

---

## 3. A/B Testi ve Canary Dağıtımları

BT'deki en güçlü araçtır. Trafiği iki gruba ayırırsınız:
1.  **Kontrol Grubu (A):** Mevcut sürümü kullananlar.
2.  **Deney Grubu (B):** Yeni özelliği kullananlar.

### T-Testi (Student's t-test)
İki grubun ortalamaları arasındaki farkın anlamlı olup olmadığını test eder.

$$ t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}} $$

Canary dağıtımınızda, yeni sürüm (B) %10 daha hızlı görünebilir. Ancak T-Testi size bunun gerçek bir iyileştirme mi yoksa o anki trafik dalgalanması mı olduğunu söyler.

---

## 4. Güven Aralıkları (Confidence Intervals)

Tek bir sayı asla gerçeği yansıtmaz. "Yanıt süresi 100ms" demek yanlıştır.
"Yanıt süresi %95 güvenle 95ms ile 105ms arasındadır" demek doğrudur.

Güven aralığı daraldıkça, ölçümünüze olan güveniniz artar.

> **CI Formülü (Basitleştirilmiş):** $\bar{x} \pm Z \frac{s}{\sqrt{n}}$

Veri sayınız ($n$) arttıkça, $\sqrt{n}$ büyür ve aralık daralır. Bu yüzden daha fazla veri toplamak belirsizliği azaltır.

---

## 5. Mühendislik Senaryosu: Yeni Önbellek Katmanı

1.  **Durum:** Redis önbelleğini uyguladınız.
2.  **Gözlem:** Ortalama gecikme 200ms'den 180ms'ye düştü.
3.  **Soru:** Kutlayalım mı?
4.  **Test:** Bir T-Testi çalıştırırsınız.
    *   Sonuç: P-Değeri = 0.25.
    *   **Karar:** 0.25 > 0.05. Fark anlamsız. 20ms'lik düşüş şans eseri olabilir. **REDDEDİLDİ.**
5.  **Aksiyon:** Önbellek yapılandırmasını inceleyin, belki de cache miss oranı çok yüksektir.

İstatistik, sizi başarısız özellikleri canlıya almaktan koruyan güvenlik ağıdır.
