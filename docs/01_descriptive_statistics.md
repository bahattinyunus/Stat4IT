# 📊 Masterclass: BT Mühendisliği için Tanımlayıcı İstatistikler

> "Ölçemediğiniz şeyi iyileştiremezsiniz." — Peter Drucker

Tanımlayıcı istatistikler, **Sistem Gözlemlenebilirliğinin (System Observability)** temelini oluşturur. Dağıtık sistemlerin kaotik dünyasında, milyonlarca veri noktasıyla—loglar, metrikler, izler (traces)—bombardımanına tutuluyoruz. Tanımlayıcı istatistikler, bu gürültüyü bir sinyale sıkıştırmamızı sağlayarak kritik mühendislik kararları almak için gereken netliği bize verir.

---

## 1. Merkezi Eğilim Ölçüleri: "Tipik" Durum

Merkezi eğilim metrikleri, bir veri dağılımının "merkezini" tanımlamaya çalışır. Ancak BT'de "merkez" yanıltıcı olabilir.

### Aritmetik Ortalama (Mean)
En yaygın, ancak BT'de genellikle en tehlikeli metriktir.

$$ \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i $$

*   **Mühendislik Bağlamı:** Genellikle "Ortalama Yanıt Süresi" veya "Ortalama CPU Kullanımı" için kullanılır.
*   **Tuzak:** Ortalamalar aykırı değerleri (outliers) gizler. 99 istek 1ms sürerse ve 1 istek 10.000ms (10sn) sürerse, ortalama ~101ms olur. Gösterge paneli yeşil görünür (101ms iyidir), ancak bir kullanıcı son derece kızgındır.
*   **Rehberlik:** Ortalamayı yalnızca düzgün dağılmış veriler için kullanın (örneğin, aynı konteynerlerin bellek kullanımı). Gecikme süresi (latency) için **asla** tek başına kullanmayın.

### Medyan (50. Yüzdelik Dilim)
Veri örneklerinin üst yarısını alt yarısından ayıran değer.

*   **Mühendislik Bağlamı:** "Tipik Kullanıcı Deneyimini" temsil eder.
*   **Sağlamlık:** Ortalamanın aksine, medyan aykırı değerlere karşı dirençlidir. Yukarıdaki örnekte (99 @ 1ms, 1 @ 10sn), medyan hala 1ms'dir. Bu, çoğu kullanıcının iyi durumda olduğunu doğru bir şekilde yansıtırken, başarısız olan o tek kullanıcıyı tamamen gizler.
*   **Rehberlik:** Sisteminizin temel performansını (baseline) anlamak için Medyanı kullanın.

### Mod (Tepe Değer)
En sık görülen değer.

*   **Mühendislik Bağlamı:** Kategorik analizler için kritiktir.
    *   **HTTP Durum Kodları:** Mod `200 OK` olmalıdır. Mod `500 Internal Server Error`'a kayarsa, bir kesintiniz var demektir.
    *   **Log Desenleri:** Bugün loglarınızdaki en yaygın hata mesajı nedir?

---

## 2. Dağılım Ölçüleri: Kaosu Sayısallaştırma

Merkezi bilmek yeterli değildir. Sisteminizin ne kadar "kararlı" veya "titrek" (jittery) olduğunu bilmelisiniz. Bu Dağılımdır.

### Aralık (Range)
Maksimum ve minimum değerler arasındaki fark.

$$ Range = Max(x) - Min(x) $$

*   **Mühendislik Bağlamı:** Gecikme Aralığı. En hızlı isteğiniz 10ms ve en yavaşınız 30sn ise, aralığınız çok büyüktür. Bu, yüksek kararsızlık ve kötü hizmet kalitesi (QoS) olduğunu gösterir.

### Varyans ($s^2$) & Standart Sapma ($s$)
Bunlar sayıların ne kadar yayıldığını ölçer.

$$ s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2} $$

*   **Mühendislik Bağlamı:** **Yük Dengeleme Tutarlılığı**.
    *   **Düşük Standart Sapma:** Tüm sunucular kabaca aynı sürede yanıt veriyor (örn. 100ms ± 5ms). Sistem **Öngörülebilir**.
    *   **Yüksek Standart Sapma:** Yanıtlar çılgınca değişiyor (örn. 100ms ± 500ms). Sistem **Öngörülemez** (Titrek).
*   **Rehberlik:** Yüksek Frekanslı Ticarette (HFT) veya Gerçek Zamanlı sistemlerde, Standart Sapmayı en aza indirmek genellikle Ortalamayı en aza indirmekten daha önemlidir.

---

## 3. Yüzdelik (Percentile) Mühendisliği: SLO'lar için Altın Standart

Modern Site Güvenilirlik Mühendisliğinde (SRE), Ortalamalara bakmayı bırakıp **Yüzdelikleri** yönetmeye başlarız.

### Kuyruğu Anlamak (Uzun Kuyruk / Long Tail)
Herhangi bir dağıtık sistemde, Garbage Collection (GC) duraklamaları, ağ yeniden gönderimleri veya "Soğuk Başlangıçlar" (Cold Starts) nedeniyle az sayıda istek her zaman yavaş olacaktır. Bunlar dağılımın "Kuyruğunu" oluşturur.

### Anahtar Yüzdelikler
*   **p50 (Medyan):** Kullanıcıların %50'si için sonuç.
*   **p90:** En yavaş %10'luk kullanıcı dilimi için sonuç.
*   **p99 (Standart):** En yavaş %1'lik kullanıcı dilimi için sonuç. Bu genellikle **Hizmet Düzeyi Anlaşmaları (SLA'lar)** için eşik değerdir.
    *   *Örnek:* "API'miz, isteklerin %99'unun 200ms'nin altında sunulacağını garanti eder."
*   **p99.9 (Kenar Durum):** En yavaş %0.1 (1000'de 1) için sonuç. Saniyede 1 milyon istek (RPS) alan bir sistemde, bu saniyede 1.000 kızgın kullanıcı demektir.

### Vaka Çalışması: "Mikro-Patlama" (Microburst) Kesintisi
> **Senaryo:** Bir ödeme ağ geçidi 50ms (Mükemmel) Ortalama Gecikme gösteriyor. Ancak, destek biletleri zaman aşımı şikayetleriyle dolup taşıyor.
> **Analiz:** Mühendisler gösterge panelini **p99 Gecikme** gösterecek şekilde değiştirir. Aniden, her dakika 5.000ms'ye çıkan ani artışlar görürler.
> **Kök Neden:** Zamanlanmış bir arka plan işi, veritabanını periyodik olarak birkaç milisaniyeliğine kilitliyordu. Ortalama bunu yumuşattı, ancak p99 hemen açığa çıkardı.
> **Ders:** Ortalamalar yalan söyler; Yüzdelikler gerçeği söyler.

---

## 4. Sistem Sağlığını Görselleştirme

*   **Histogramlar:** En kullanışlı tek grafik. Gecikme sürelerinin frekans dağılımını gösterir. İki farklı davranışı (örn. Önbellek İsabeti vs. Önbellek Iskalaması) gösteren "Çift modlu" (bi-modal) dağılımları (iki kambur) arayın.
*   **Kutu ve Bıyık Grafikleri (Box & Whisker):** Belirli çeyrekleri (Q1, Medyan, Q3) göstermek ve "bıyıkların" dışındaki noktalar olarak aykırı değerleri net bir şekilde tanımlamak için mükemmeldir.
*   **Isı Haritaları (Heatmaps):** Gecikme bantlarını zaman içinde etkileşimli olarak görselleştirmeye yardımcı olan 3 boyutlu bir görünüm (Zaman x Gecikme x Sayı).
