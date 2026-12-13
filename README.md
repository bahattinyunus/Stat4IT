# Stat4IT: Bilişim Teknolojileri için İstatistiksel Mühendislik Manifestosu

![Stat4IT Banner](assets/stat4it_banner.png)

> **1. "Veriniz yoksa, sadece fikri olan bir başkasısınız." — W. Edwards Deming**
>
> **2. "Ölçemediğiniz şeyi yönetemezsiniz." — Peter Drucker**
>
> **3. "Veriye yeterince işkence ederseniz, her şeyi itiraf edecektir." — Ronald Coase**
>
> **4. "Amaç veriyi bilgiye, bilgiyi ise içgörüye dönüştürmektir." — Carly Fiorina**
>
> **5. "Elde veri yokken teori üretmek, sermaye hatasıdır." — Arthur Conan Doyle**

> **Büyük Uçurumu Birleştirmek: Soyut İstatistiksel Teoriden Somut Mühendislik Mükemmelliğine.**

[![Lisans: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Bakım Durumu](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/bahattinyunus)
[![PR'lar Bekleniyor](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Mühendislik](https://img.shields.io/badge/Focus-Engineering-orange.svg)](README.md)
[![Durum](https://img.shields.io/badge/Status-Active-success.svg)](README.md)

---

## 📖 Vizyon ve Stratejik Amaç

**Stat4IT**, yalnızca basit bir not koleksiyonu veya referans kılavuzu olmanın çok ötesindedir; bu proje, modern **İstatistiksel Mühendislik** disiplini için yaşayan bir **Manifesto** niteliğindedir. İçinde bulunduğumuz Hiper-ölçekli Bulut Bilişim (Hyperscale Cloud Computing), karmaşık Dağıtık Mikroservis Mimarileri ve Yapay Zeka Destekli Operasyonlar (AIOps) çağında, mühendislik kararlarını sadece sezgilere veya "en iyi tahminlere" dayandırmak artık kabul edilemez bir risktir. Her mimari karar, her kapasite planı ve her performans optimizasyonu, sağlam matematiksel temellere ve kanıtlanabilir verilere dayanmalıdır.

Bu depo, Yazılım Mühendislerini, Veri Bilimcilerini ve Site Güvenilirlik Mühendislerini (SRE) sıradan uygulayıcılardan, **Veri Odaklı Mimarlara** dönüştürmek için tasarlanmış kesin ve kapsamlı bir **Masterclass** (Ustalık Sınıfı) kaynağıdır. Amacımız, genellikle karmaşık ve erişilmez görünen akademik istatistiksel disiplini parçalamak, çekirdeğindeki temel gerçekleri ortaya çıkarmak ve bunları doğrudan, sahada uygulanabilir, somut mühendislik modellerine dönüştürmektir.

Geleneksel akademik kaynaklar ve üniversite ders kitapları, genellikle modern Bilgi Teknolojileri altyapısıyla ilgisiz olan soyut kanıtlar ve teorik türetmeler üzerinde dururlar. Buna karşılık, bu proje acımasızca **sistemlerin uygulamalı matematiğine** ve gerçek dünya problemlerine odaklanır:
*   Karmaşık bir dağıtık sistemin, öngörülemeyen yükler altında bile güvenilir kalacağını matematiksel olarak nasıl kanıtlarız?
*   Ağ trafiğindeki rastgele, geçici bir dalgalanma (blip) ile yaklaşan felaket niteliğindeki sistemsel bir arızayı birbirinden nasıl kesin olarak ayırt ederiz?
*   Gelecekteki altyapı ve kapasite ihtiyaçlarını, maliyetli tahminler yürütmek yerine, istatistiksel kesinlikle ve güven aralıklarıyla nasıl öngörürüz?

---

## 🗂️ Temel Bilgi Alanları ve Derinlemesine İnceleme

Bu depoyu, modern BT Mühendisliğinin en kritik ve ihmal edilen yönlerini ele alan, her biri kendi içinde bir uzmanlık alanı olan, farklı ve yüksek etkili sütunlar halinde yapılandırdık.

### 1. Tanımlayıcı İstatistikler & Gözlemlenebilirlik Mühendisliği (Observability)
Gözlemlenebilirlik, sadece logları toplamak değil, onları anlamlandırmaktır.
*   [**📘 Masterclass Modülü**](docs/01_descriptive_statistics.md) | [**💻 Python Simülasyonu**](src/01_latency_analysis.py)
*   **Ortalamalar Yanılgısı (The Fallacy of Averages):** Dağıtık sistemlerde "Ortalama" (Mean) değerinin neden son derece tehlikeli ve yanıltıcı bir metrik olduğunu derinlemesine inceliyoruz. Ortalama değerlerin, sistemin uç noktalarında yaşanan ve kullanıcı deneyimini yok eden felaket niteliğindeki arızaları (tail latency) nasıl maskelediğini ve mühendisleri yanlış güven hissine sürüklediğini vaka analizleriyle gösteriyoruz.
*   **Yüzdelik (Percentile) Mühendisliği:** Hizmet Düzeyi Hedeflerini (SLO'lar) garanti altına almak ve gerçek kullanıcı deneyimini ölçmek için p95, p99 ve p99.9 gibi kuyruk gecikme sürelerinde (tail latency) ustalaşmanın yollarını anlatıyoruz. Milyonlarca isteğin işlendiği sistemlerde, o "küçük" %0.1'lik dilimin aslında binlerce mutsuz müşteriyi temsil ettiğini kanıtlıyoruz.
*   **Dağılım Analizi ve Şekil Bilimi:** Verilerinizin istatistiksel şeklini/dağılımını anlamanın önemine değiniyoruz. Verileriniz Normal (Gaussian) bir dağılım mı izliyor, yoksa Uzun Kuyruk (Pareto/Power Law) prensibine mi uyuyor? Bu ayrımın, sisteminizin sağlığı, ölçeklenebilirliği ve kapasite planlaması hakkında size neler söylediğini analiz ediyoruz.
*   **Varyans, Standart Sapma & Titreme (Jitter):** Ağ veriminde, disk I/O işlemlerinde ve yük dengeleme algoritmalarında kararlılığı ve öngörülebilirliği ölçmenin matematiksel yöntemlerini sunuyoruz. Düşük varyansın, yüksek performanstan bazen neden daha kritik olduğunu açıklıyoruz.

### 2. Olasılık Teorisi & Site Güvenilirlik Mühendisliği (SRE)
Güvenilirlik şans işi değildir; bir olasılık problemidir.
*   [**📘 Masterclass Modülü**](docs/02_probability_theory.md) | [**💻 Python Simülasyonu**](src/02_server_reliability.py)
*   **Arıza Fiziği ve Stokastik Modelleme:** Sistemlere gelen isteklerin zamanlamasını ve yoğunluğunu modellemek için **Poisson Dağılımı**nı nasıl kullanacağımızı ve sistem bileşenlerinin arızalanma sürelerini tahmin etmek için **Üstel Dağılım** ile varışlar arası süreleri nasıl hesaplayacağımızı gösteriyoruz.
*   **Yüksek Erişilebilirlik Mimarileri (High Availability):** Efsanevi "Beş Dokuz" (%99.999 Erişilebilirlik) hedefine ulaşmanın matematiksel zorluklarını ve mimari gereksinimlerini inceliyoruz. Sadece donanım ekleyerek değil, akıllı olasılık hesaplamalarına dayanarak N+1, 2N ve 2N+1 yedeklilik modellerinin nasıl tasarlanacağını ve maliyet-güvenilirlik dengesinin nasıl optimize edileceğini öğretiyoruz.
*   **Hata Bütçeleri (Error Budgets) ve Risk Yönetimi:** Google'ın öncülük ettiği SRE disiplininin kalbi olan Hata Bütçelerini, bir "Risk Hesabı" olarak ele alıyoruz. İstatistiksel hata marjlarını kullanarak, inovasyon hızı (yeni özellikler çıkma) ile sistem kararlılığı (uptime koruma) arasındaki hassas dengeyi nasıl kuracağınızı ve yöneteceğinizi finansal modellerle açıklıyoruz.
*   **Güvenilirlik Metrikleri (MTTF/MTTR):** Arızalar Arası Ortalama Süre (MTTF) ile sistemin dayanıklılığını, Onarım İçin Ortalama Süre (MTTR) ile operasyonel çevikliğinizi nasıl ölçeceğinizi ve iyileştireceğinizi derinlemesine analiz ediyoruz.

### 3. Çıkarımsal İstatistik & Algoritmik Performans
*   [**📘 Masterclass Modülü**](docs/03_inferential_statistics.md) | [**💻 Python Simülasyonu**](src/03_ab_testing.py)
*   **Dağıtımlar için Hipotez Testi:** Yeni bir özelliğin performansı veya dönüşümü gerçekten artırıp artırmadığını belirlemek için A/B test sonuçlarını (Canary Dağıtımları) titizlikle analiz etmek.
*   **Güven Aralıkları:** Benchmarklarınızdaki hata payını tanımlamak.
*   **Korelasyon vs. Nedensellik:** Farklı sistem metrikleri (örn. belirli SQL sorguları ile CPU artışları) arasındaki ilişkileri analiz ederek karmaşık olaylarda hata ayıklama.

### 4. Uygulamalı Makine Öğrenimi Temelleri (Çok Yakında)
İstatistiksel öğrenme ile geleceği öngörmek.
*   **Öngörücü Ölçekleme (Predictive Scaling):** Reaktif (tepkisel) ölçekleme yerine, geçmiş verileri kullanarak kaynak tüketimini tahmin etmek ve belirgin eşiklere ulaşılmadan önce otomatik ölçekleme olaylarını tetiklemek için Doğrusal ve Lojistik Regresyon modellerini (Linear/Logistic Regression) altyapınıza nasıl entegre edeceğinizi göstereceğiz.
*   **Anomali Tespiti ve Gürültü Filtreleme:** Siber güvenlik tehditlerini, DDoS saldırılarını veya sinsi sistem bozulmalarını (degradation) belirlemek için Z-Score, IQR ve daha gelişmiş istatistiksel aykırı değer tespit algoritmalarının (Outlier Detection) gerçek zamanlı veri akışlarına nasıl uygulanacağını anlatacağız.

---

## 🚀 Depo Mimarisi ve Tasarım Felsefesi

Proje, maksimum erişilebilirlik, temizlik ve sürdürülebilirlik sağlamak için katı bir "Standart Arayüz" tasarım modelini izler. Her klasörün ve dosyanın belirli bir amacı vardır.

```bash
Stat4IT/
├── docs/                   # Bilgi Tabanı: Her biri bir kitap bölümü derinliğinde olan teorik masterclass notları.
│   ├── 01_descriptive_statistics.md
│   └── 02_probability_theory.md
├── src/                    # Laboratuvar: Teorik kavramları kanıtlayan çalıştırılabilir Python/R kod örnekleri.
│   ├── 01_latency_analysis.py
│   └── 02_server_reliability.py
├── assets/                 # Görsel İstihbarat: Karmaşık kavramları basitleştiren diyagramlar, grafikler ve eğitim görselleri.
├── requirements.txt        # Bağımlılık Manifestosu: Yazılımın her ortamda aynı şekilde çalışmasını sağlayan kütüphane tanımları.
├── LICENSE                 # Yasal Çerçeve: Açık İnovasyonu ve paylaşımı teşvik eden MIT Lisansı.
├── README.md               # Giriş Noktası ve Manifesto (Şu anda okuduğunuz belge).
└── CONTRIBUTING.md         # İşbirliği Protokolü: Topluluk katılımı için etik ve teknik standartlar.
```

---

## 🛠️ Stratejik Yol Haritası ve Gelecek Vizyonu

Bu kapsamlı kaynağı oluşturmak ve sürekli geliştirmek için çok aşamalı, titiz bir sunum planı (rollout) yürütüyoruz.

- [x] **Aşama 1: Temel Katman (Başarıyla Tamamlandı)**
    - Projenin temel mimari yapısı ve dosya hiyerarşisi kuruldu.
    - "Tanımlayıcı İstatistikler" Masterclass modülü, Gecikme Analizi odaklı olarak uygulandı.
    - "Olasılık & Güvenilirlik" Masterclass modülü, Sistem Çalışma Süresi Matematiği odaklı olarak uygulandı.
    - Uluslararası standartlarda topluluk protokolleri (Davranış Kuralları, Katkıda Bulunma Yönergeleri) devreye alındı.
    - Tüm içerik "Masterclass" derinliğine yükseltildi ve profesyonel Türkçeye çevrildi.

- [ ] **Aşama 2: İleri Çıkarım ve Analitik (Planlandı)**
    - Modül: CI/CD Sürekli Entegrasyon Boru Hatları için Otomatik Hipotez Testi entegrasyonu.
    - Modül: Büyük Olay Müdahalesi (Incident Response) için Bayes İstatistiği ("Yeni olay verilerine dayanarak geçmiş inançları/öncülleri güncelleme").
    - Python Kodu: Geliştiricilerin kendi sistemlerinde kullanabileceği Otomatik Benchmark Analiz Aracı.

- [ ] **Aşama 3: Yapay Zeka Arayüzü ve Otomasyon (Gelecek Vizyonu)**
    - Modül: Bulut Maliyet Tahmini (FinOps) için gelişmiş Zaman Serisi Analizi (ARIMA, Prophet).
    - Log dosyalarındaki anormallikleri tespit etmek için temel Denetimsiz Öğrenme (Unsupervised Learning) modellerinin entegrasyonu.
    - Mühendislerin kavramları interaktif olarak deneyimleyebileceği, tarayıcı tabanlı Atölye Çalışmaları (Jupyter Notebooks).

---

## 🤝 Katkıda Bulunma Protokolü

Küresel ve yerel mühendislik topluluğunu bu bilgi birikimine katkıda bulunmaya aktif olarak davet ediyoruz. İster bir matematiksel kanıttaki hatayı düzeltin, ister bir Python simülasyonunu daha verimli hale getirin, ister yeni bir gerçek dünya vaka çalışması ekleyin, katkılarınız projenin büyümesi için hayati önem taşır. Bu proje hepimizindir.

Kalite standartlarımızı, etik kurallarımızı ve pull request (çekme isteği) sürecimizi tam olarak anlamak için lütfen [**Katkıda Bulunma Yönergelerimizi**](CONTRIBUTING.md) dikkatlice inceleyin.

---

## 👨‍💻 Mimar & Baş Bakımcı

**Bahattin Yunus Çetin**

*   **Rol:** IT Architect (Bilişim Teknolojileri Mimarı)
*   **Akademik Üs:** Karadeniz'in teknoloji ve bilim merkezi olma yolundaki **Of, Trabzon**'da, akademik teorinin disiplini ile endüstriyel uygulamanın pragmatizmini birleştiren ileri düzey eğitimine ve araştırmalarına devam etmektedir.
*   **Teknik Odak:** Yüksek Performanslı Dağıtık Sistemler, Yapay Zeka Entegrasyonu, Bulut Mimarisi ve İstatistiksel Mühendislik.
*   **Kişisel Misyon:** Seçkin, yüksek seviyeli mühendislik bilgisine erişimi demokratikleştirmek, gelecek nesil mühendislere ilham vermek ve geleceğin teknolojilerine güç veren sağlam, ölçeklenebilir, hataya dayanıklı dijital altyapılar inşa etmek.

[**GitHub Profili**](https://github.com/bahattinyunus) | [**LinkedIn Ağı**](https://www.linkedin.com/in/bahattinyunus/)

---



ਊ瀼愠楬湧∽散瑮牥㸢 㰠畳㹢敄楳湧戠⁹猼牴湯㹧牁瑡䐠湹浡捩㱳猯牴湯㹧⼼畳㹢㰊瀯ਾ

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>Stat4IT — VERİ &amp; ANALİTİK</h3>

<p>
  <i>Veriyi anlamlandıran, kararları güçlendiren analitik teknoloji çalışması.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/Stat4IT#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-VER%C4%B0%20%26%20ANAL%C4%B0T%C4%B0K-C8102E?style=for-the-badge" alt="PROJECT FOCUS: VERİ & ANALİTİK" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/Stat4IT#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
