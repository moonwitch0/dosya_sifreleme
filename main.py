import customtkinter as ctk
from tkinter import messagebox
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib

# ===============================
# --- 1. ŞİFRELEME FONKSİYONLARI ---
# ===============================

def anahtar_uret(parola):
    
    return hashlib.sha256(parola.encode()).digest()

def aes_sifrele(veri, anahtar):
    
    cipher = AES.new(anahtar, AES.MODE_CBC)
    return cipher.iv + cipher.encrypt(pad(veri, AES.block_size))

def aes_coz(toplam_veri, anahtar):
    
    iv = toplam_veri[:16]
    sifreli_kisim = toplam_veri[16:]
    cipher = AES.new(anahtar, AES.MODE_CBC, iv=iv)
    return unpad(cipher.decrypt(sifreli_kisim), AES.block_size)

# ===============================
# --- 2. GUI TASARIMI ---
# ===============================

class DogalSifrelemeSoft(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- SOFT RENK TANIMLARI ---
        self.bg_color = "#E8F5E9"       # Açık yeşil arka plan
        self.header_color = "#388E3C"   # Başlık koyu yeşil
        self.block_color = "#C8E6C9"    # Blok yumuşak yeşil
        self.btn_color = "#A5D6A7"      # Buton soft yeşil
        self.btn_hover = "#81C784"      # Hover rengi
        self.input_text_color = "#2E7D32"  # Giriş metni koyu yeşil
        self.output_text_color = "#1B5E20" # Çıkış metni daha soft yeşil

        # --- PENCERE AYARLARI ---
        self.title("🌱 Doğal Şifreleme Soft 🌱")
        self.geometry("550x650")
        self.configure(fg_color=self.bg_color)
        ctk.set_appearance_mode("light")

        # --- BAŞLIK BLOĞU ---
        header_frame = ctk.CTkFrame(self, fg_color=self.header_color)
        header_frame.pack(fill="x", pady=10, padx=10)
        ctk.CTkLabel(header_frame, text="Doğal Şifreleme 🌱", 
                     font=("Arial", 26, "bold"), text_color="white").pack(pady=10)
        ctk.CTkLabel(header_frame, text="Metninizi girin, şifreleyin veya çözün ✨", 
                     font=("Arial", 14), text_color="white").pack(pady=5)

        # --- METİN GİRİŞ BLOĞU ---
        input_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        input_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(input_frame, text="Metin:", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.input_text = ctk.CTkTextbox(input_frame, width=500, height=100, fg_color="white")
        self.input_text.pack(padx=5, pady=5)

        # --- ANAHTAR GİRİŞ BLOĞU ---
        key_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        key_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(key_frame, text="Anahtar Şifre:", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.pass_entry = ctk.CTkEntry(key_frame, placeholder_text="Anahtarınızı girin", show="*", width=400)
        self.pass_entry.pack(pady=5, padx=5)

        # --- BUTON BLOĞU ---
        btn_frame = ctk.CTkFrame(self, fg_color=self.bg_color)
        btn_frame.pack(fill="x", pady=15)

        # Şifrele butonu sembol ile
        ctk.CTkButton(btn_frame, text="✨ Şifrele", command=self.sifrele_islem,
                      fg_color=self.btn_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # Çöz butonu sembol ile
        ctk.CTkButton(btn_frame, text="🔓 Çöz", command=self.coz_islem,
                      fg_color=self.bg_color, text_color=self.header_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # --- ÇIKIŞ METİN BLOĞU ---
        output_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        output_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(output_frame, text="Şifrelenmiş Sonuç (HEX):", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.output_text = ctk.CTkTextbox(output_frame, width=500, height=120, fg_color="white")
        self.output_text.pack(padx=5, pady=5)

    # --- ŞİFRELEME FONKSİYONU ---
    def sifrele_islem(self):
        parola = self.pass_entry.get()
        if not parola:
            messagebox.showwarning("Uyarı", "Anahtar girmelisiniz!")
            return
        anahtar = anahtar_uret(parola)
        metin = self.input_text.get("0.0", "end-1c").encode("utf-8")
        sifreli = aes_sifrele(metin, anahtar)
        self.output_text.delete("0.0", "end")
        self.output_text.insert("0.0", sifreli.hex())

    # --- ÇÖZME FONKSİYONU ---
    def coz_islem(self):
        parola = self.pass_entry.get()
        hex_veri = self.output_text.get("0.0", "end-1c")
        if not hex_veri: return
        anahtar = anahtar_uret(parola)
        try:
            cozulmus = aes_coz(bytes.fromhex(hex_veri), anahtar)
            self.input_text.delete("0.0", "end")
            self.input_text.insert("0.0", cozulmus.decode("utf-8"))
        except:
            messagebox.showerror("Hata", "Yanlış anahtar veya bozuk veri! 🌿")

if __name__ == "__main__":
    app = DogalSifrelemeSoft()
    app.mainloop()