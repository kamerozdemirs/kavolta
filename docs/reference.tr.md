# Kavolta

Elektrik-elektronik mühendisliği öğrencileri, eğitimciler ve hobi geliştiricileri için açık kaynak Python hesaplama kütüphanesi. Ohm kanunu, seri/paralel direnç, RLC rezonansı, fazör, AC güç ve birinci dereceden RC/RL filtre hesaplamalarını destekler.

## Kurulum

Python 3.10 veya üstüyle, proje klasöründe:

```sh
python -m pip install .
python -m pip install '.[plot]'
```

İkinci komut grafik desteği içindir. PyPI üzerinde yayınlandığı iddia edilmemektedir.

```python
from kavolta import ohms_law, resonance_frequency, rc_cutoff
print(ohms_law(current=0.02, resistance=1000)) # 20 V
print(resonance_frequency(0.01, 1e-8)) # 15915.49 Hz
print(rc_cutoff(1000, 1e-6)) # 159.15 Hz
```

Tüm girdiler SI birimlerindedir; faz açıları derece, AC güç girdileri RMS fazörleridir. İdeal devreler varsayılır. Gerçek devrelerde toleranslar, yükleme ve parazitler sonucu değiştirebilir. Bu araç güvenlik açısından kritik tasarımın yerine geçmez.

Testler: `python -m unittest discover -s tests -v`

İngilizce [API açıklaması](reference.md), [katkı rehberi](../CONTRIBUTING.md) ve MIT lisansı mevcuttur.


## 0.2.0.dev0 — Geliştirme sürümü

Yeni özellikler: DC düğüm gerilimi analizi, Thévenin/Norton eşdeğeri, yük bağlı gerilim bölücü, ideal op-amp kazancı, maksimum güç transferi, seri RLC kalite faktörü ve bant genişliği, yüzde hata ve ikinci dereceden alçak/yüksek/bant geçiren ve bant durduran filtreler.

```python
from kavolta import solve_dc, thevenin, second_order_bode
r = [("vin", "out", 1000), ("out", "0", 2000)]
print(solve_dc(r, {"vin": 12}))  # out = 8 V
print(thevenin(r, "out", fixed_voltages={"vin": 12}))
print(second_order_bode([45000, 50000, 55000], 50000, 2, gain=2))
```

Düğüm adları metindir, `"0"` topraktır. Dirençler `(başlangıç, bitiş, ohm)`, akım kaynakları `(başlangıç, bitiş, amper)` biçimindedir. Gerilim kaynakları toprağa göre sabit düğüm gerilimleri olarak tanımlanır. Thévenin hesabından önce yük çıkarılır. Yüzen düğümler, bağımlı kaynaklar ve toprağa bağlı olmayan ideal gerilim kaynakları desteklenmez. Op-amp idealdir; doyum ve besleme gerilimleri modellenmez. İkinci dereceden filtreler teorik frekans verisi üretir; mevcut hazır CSV ve grafik fonksiyonları birinci derece içindir.

Bu sürüm geliştirme aşamasındadır. BJT/JFET modelleri, genel AC devre çözücü ve web arayüzü yol haritasındadır, henüz eklenmemiştir. Ayrıntılı API ve yol haritası için [İngilizce README](reference.md).
