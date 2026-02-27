import customtkinter as ctk
from tkinter import messagebox, filedialog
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

        # --- SOFT RENKLER ---
        self.bg_color = "#031B2B"       # Arka plan
        self.header_color = "#70B3DD"   # Başlık
        self.block_color = "#060606"    # Bloklar
        self.btn_color = "#193D44"      # Buton
        self.btn_hover = "#64C1C8"      # Hover
        self.input_text_color = "#0C0C0C"  # Giriş metni
        self.output_text_color = "#0C0C0C" # Çıkış metni

        # --- PENCERE AYARLARI ---
        self.title("🌱 Doğal Şifreleme 🌱")
        self.geometry("550x720")
        self.configure(fg_color=self.bg_color)
        ctk.set_appearance_mode("light")

        # --- BAŞLIK ---
        header_frame = ctk.CTkFrame(self, fg_color=self.header_color)
        header_frame.pack(fill="x", pady=10, padx=10)
        ctk.CTkLabel(header_frame, text="🌱 Doğal Şifreleme 🌱", 
                     font=("Arial", 26, "bold"), text_color="black").pack(pady=10)
        ctk.CTkLabel(header_frame, text="✨Metninizi girin, şifreleyin veya çözün✨", 
                     font=("Arial", 14), text_color="white").pack(pady=5)

        # --- METİN GİRİŞ BLOĞU ---
        input_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        input_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(input_frame, text="Metninizi giriniz:", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.input_text = ctk.CTkTextbox(input_frame, width=500, height=100, fg_color="white", text_color=self.input_text_color)
        self.input_text.pack(padx=5, pady=5)

        # --- ANAHTAR GİRİŞ BLOĞU ---
        key_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        key_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(key_frame, text="Anahtar Şifreniz:", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.pass_entry = ctk.CTkEntry(key_frame, placeholder_text="Anahtarınızı girin", show="*", width=400)
        self.pass_entry.pack(pady=5, padx=5)

        # --- BUTON BLOĞU ---
        btn_frame = ctk.CTkFrame(self, fg_color=self.bg_color)
        btn_frame.pack(fill="x", pady=15)

        # Dosya yükleme butonu
        ctk.CTkButton(btn_frame, text="📂 Metin Yükle 📂", command=self.dosya_oku,
                      fg_color=self.btn_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # Şifrele butonu
        ctk.CTkButton(btn_frame, text="✨ Şifrele ✨", command=self.sifrele_islem,
                      fg_color=self.btn_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # Çöz butonu
        ctk.CTkButton(btn_frame, text="🔓 Çöz 🔓", command=self.coz_islem,
                      fg_color=self.bg_color, text_color=self.header_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # Metni kaydetme butonu
        ctk.CTkButton(btn_frame, text="💾 Şifreyi Kaydet 💾", command=self.dosya_kaydet,
                      fg_color=self.btn_color, hover_color=self.btn_hover, font=("Arial", 14)).pack(pady=5)

        # --- ÇIKIŞ METİN BLOĞU ---
        output_frame = ctk.CTkFrame(self, fg_color=self.block_color)
        output_frame.pack(fill="both", padx=15, pady=10)
        ctk.CTkLabel(output_frame, text="Şifrelenmiş Hali:", text_color=self.header_color).pack(anchor="w", pady=5, padx=5)
        self.output_text = ctk.CTkTextbox(output_frame, width=500, height=120, fg_color="white", text_color=self.output_text_color)
        self.output_text.pack(padx=5, pady=5)

    # --- DOSYA YÜKLEME ---
    def dosya_oku(self):
        
        dosya_yolu = filedialog.askopenfilename(filetypes=[("Metin Dosyaları", "*.txt")])
        if dosya_yolu:
            try:
                with open(dosya_yolu, "r", encoding="utf-8") as f:
                    self.input_text.delete("0.0", "end")
                    self.input_text.insert("0.0", f.read())
            except Exception as e:
                messagebox.showerror("Hata", f"Dosya açılamadı! 🌿")

    # --- DOSYA KAYDETME ---
    def dosya_kaydet(self):
        
        icerik = self.output_text.get("0.0", "end-1c")
        if not icerik:
            messagebox.showwarning("Uyarı", "Kaydedilecek bir veri yok! 🌿")
            return
        dosya_yolu = filedialog.asksaveasfilename(defaultextension=".txt")
        if dosya_yolu:
            try:
                with open(dosya_yolu, "w", encoding="utf-8") as f:
                    f.write(icerik)
                messagebox.showinfo("Başarılı", "Şifreli dosyanız kaydedildi! 💾")
            except Exception as e:
                messagebox.showerror("Hata", f"Dosya kaydedilemedi! 🌿")

    # --- ŞİFRELEME ---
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

    # --- ÇÖZME ---
    def coz_islem(self):
       
        parola = self.pass_entry.get()
        hex_veri = self.output_text.get("0.0", "end-1c")
        if not hex_veri:
            return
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

    #dnm