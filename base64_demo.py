import  base64

# Kullanıcıdan işlem tipi al
secim = input("Ne yapmak istiyorsun? (encode/decode): ").strip().lower()


# Kullanıcıdan metin al
metin = input("Metin gir: ")


if secim == "encode":
    # Encode işlemi
    metin_bytes = metin.encode("utf-8")
    encoded = base64.b64encode(metin_bytes)
    print("Base64 Encoded:", encoded.decode("utf-8"))

elif secim == "decode":
    try:
        # Decode işlemi
        decoded_bytes = base64.b64decode(metin)
        decoded = decoded_bytes.decode("utf-8")
        print("Decoded:", decoded)
    except Exception as e:
        print("Hata! Geçersiz Base64 verisi.", e)

else:
    print("Geçersiz seçim. 'encode' veya 'decode' yazmalısın.")


