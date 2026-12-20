# Lab 4: Heş Cədvəlləri (Hash Tables)

- **Mövzu:** Axtarış və heşləmə — Separate Chaining, MAD sıxışdırma, Open Addressing və kolliziya analizi
- **Dil:** Python
- **Mənbə:** laboratoriya işi, orijinal repozitoriya: https://github.com/royal1211/karatrix-lab4

## Qovluq və Fayllar
- `tap1.py` — Universitet kitabxanası kataloqu (`Book`, `polynomial_hash`, `division_method`, `mad_method`, `LinkedList`, `HashTable` ilə Separate Chaining + MAD)
- `tap2.py` — Firewall qara siyahısı (`HashEntry`, `OpenAddressingHash` ilə `LINEAR` və `QUADRATIC` probing, `DELETED` ilə lazy deletion, load factor > 0.5 olduqda `rehash`)
- `tap3.py` — 5000 unikal ISBN üzərində `poly_hash` (`a=1` vs `a=37`) kolliziya ölçməsi və `BenchSeparateChaining` / `BenchOpenAddressing` müqayisəsi
- `TAP2ARIXTEKTURA.jpg` — Tapşırıq 2 arxitektura sxemi

## Necə İşlədilir
```powershell
python tap1.py
python tap2.py
python tap3.py
```
