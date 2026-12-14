# Kavolta

Elektrik-elektronik mühendisliği derslerinde ve laboratuvarlarında karşılaşılan tekrar eden hesaplamalar için küçük bir Python kütüphanesi.

[English](README.md) | [Ayrıntılı dokümantasyon](docs/reference.tr.md)

## Kurulum ve kullanım

Python 3.10 veya üzeri ile proje klasöründe:

```bash
python -m pip install .
python -m kavolta resonance 0.01 1e-8
```

Ohm kanunu, RLC, düğüm gerilimleri, Thévenin/Norton, fazör, AC güç ve ideal filtre hesaplamalarını içerir. Grafikler için `python -m pip install ".[plot]"` komutunu kullanabilirsin.

[50 kHz band-stop laboratuvar örneği](examples/bandstop_lab.md) geçmiş ölçüm notlarından derlenmiştir. `python examples/bandstop_lab.py` ile çalıştırılabilir. Resmî raporda kullanmadan önce orijinal notları doğrula.

Proje geliştirme aşamasındadır. Genel amaçlı devre simülatörü değildir. Testler: `python -m unittest discover -s tests -v`. MIT lisansı.

[Geliştirme notları (EN)](CONTRIBUTION_NOTES.md)
