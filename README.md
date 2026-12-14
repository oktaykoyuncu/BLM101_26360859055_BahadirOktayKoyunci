# BLM101 - Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)

# Öğrenci Bilgileri
* **Ad Soyad: Bahadır Oktay Koyunci** 
* **Öğrenci Numarası: 26360859055** 

## Proje Konusu
1. Proje - Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)

## Kurulum ve Çalıştırma (Macbook kullandığım için bilgiler ona göredir.)
1. Bilgisayarda **Python 3** kurulu olmalıdır.
2. Terminalde ana proje klasöründeyken şu komutu çalıştırın:
   python3 src/full_adder.py
3. Ekrandaki yönlendirmelere göre 4 haneli iki ikilik sayı girin (örneğin `1011` ve `0110`).

## Proje ve Algoritma Açıklaması
Bu program, Python'daki `+` toplama operatörünü kullanmadan temel mantık kapıları üzerinden 4-bit ikilik toplama yapar:

* **Temel Mantık Kapıları (`AND`, `OR`, `XOR`):** Tek bitlik (`0` veya `1`) girişler için mantıksal VE, VEYA ve özel VEYA işlemlerini döndürür.

* **Yarı Toplayıcı (`half_adder`):** İki biti toplar; toplam bitini `XOR`, elde bitini `AND` ile bulur ve `(sum_bit, carry_out)` ikilisini döndürür.

* **Tam Toplayıcı (`full_adder`):** Önceki basamaktan gelen elde girişi (`cin`) ile birlikte iki biti toplar; iki `half_adder` ve bir `OR` kapısı birleştirerek `(sum_bit, cout)` üretir.

* **4-Bit Ripple-Carry Döngüsü (`run_4bit_adder`):** En sağdaki bitten (indeks `3`) en soldaki bite (indeks `0`) doğru döngüyle ilerler, her basamakta çıkan `cout` değerini sonraki basamağa `cin` olarak aktarır ve adımları ekrana yazdırır.