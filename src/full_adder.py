# İki tek bitlik girdinin mantıksal VE işlemini yapar
def AND(a, b):
    if a == 1 and b == 1:
        return 1
    else:
        return 0


# İki tek bitlik girdinin mantıksal VEYA işlemini yapar
def OR(a, b):
    if a == 1 or b == 1:
        return 1
    else:
        return 0


# İki tek bitlik girdi birbirinden farklıysa 1, aynıysa 0 döndüren XOR kapısı
def XOR(a, b):
    if a != b:
        return 1
    else:
        return 0


# İki tek biti toplayıp (toplam_biti, elde_biti) ikilisi döndüren Yarı Toplayıcı (Half Adder)
def half_adder(a, b):
    sum_bit = XOR(a, b)
    carry_out = AND(a, b)
    return sum_bit, carry_out

# İki bit ve önceki elde girişi (cin) ile tam toplama yapıp (sum_bit, cout) döndüren Tam Toplayıcı
def full_adder(a, b, cin):
    s1, c1 = half_adder(a, b)
    sum_bit, c2 = half_adder(s1, cin)
    cout = OR(c1, c2)
    return sum_bit, cout


# Girilen metnin 4 haneli geçerli bir ikilik sayı (sadece 0 ve 1) olup olmadığını kontrol eder
def valid_4bit(binary_str):
    if len(binary_str) != 4:
        return False
    for ch in binary_str:
        if ch != "0" and ch != "1":
            return False
    return True


# Kullanıcıdan iki adet 4-bit ikilik sayı alıp kapılar üzerinden toplar
def run_4bit_adder():
    while True:
        num1 = input("Birinci 4-bit ikilik sayıyı girin (örn. 1011): ").strip()
        num2 = input("İkinci 4-bit ikilik sayıyı girin (örn. 0110): ").strip()
        if valid_4bit(num1) and valid_4bit(num2):
            break
        print("Hata: Lütfen yalnızca '0' ve '1' karakterlerinden oluşan 4 haneli iki sayı girin.")

    carry = 0
    result_bits = ["0", "0", "0", "0"]

    print("\n--- Basamak Basamak Ripple-Carry Toplama ---")
    # En sağdaki bitten (indeks 3) en soldaki bite (indeks 0) doğru ilerler
    for i in range(3, -1, -1):
        a = 1 if num1[i] == "1" else 0
        b = 1 if num2[i] == "1" else 0
        cin = carry
        sum_bit, cout = full_adder(a, b, cin)
        result_bits[i] = "1" if sum_bit == 1 else "0"
        carry = cout
        print(f"Basamak {i} (sağdan {4 - i}. bit): A={a}, B={b}, Cin={cin} -> Toplam={sum_bit}, Cout={cout}")

    final_result = "".join(result_bits)
    print("\n--- Sonuç ---")
    print("4-Bit Toplam:", final_result)
    print("Nihai Elde (Carry / Taşma):", carry)
    print("Tam Çıktı (Elde + 4-Bit):", ("1" if carry == 1 else "0") + final_result)


# Program doğrudan çalıştırıldığında simülatörü başlatır
if __name__ == "__main__":
    run_4bit_adder()