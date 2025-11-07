# import pyttsx3

# engine = pyttsx3.init()
# engine.setProperty('rate', 150)  # Kecepatan bicara
# engine.setProperty('volume', 0.8)  # Volume (0.0 to 1.0)
# engine.setProperty('voice', 'id')  # Menggunakan suara bahasa Indonesia jika tersedia
# engine.driver_name = 'sapi5'  # Atur driver suara sesuai kebutuhan
# engine.say("Halo, pembayaran ditelah berhasil diproses. sebesar Rp 150.000 telah diterima. Terima kasih telah menggunakan layanan kami.")
# engine.runAndWait()

from gtts import gTTS
import pygame
import os
import hashlib

def text_to_speech_with_cache(text, lang="id", cache_dir="audio_cache"):
    # Buat direktori cache jika belum ada
    if not os.path.exists(cache_dir):
        os.makedirs(cache_dir)
    
    # Buat hash dari teks untuk nama file
    text_hash = hashlib.md5(text.encode()).hexdigest()
    mp3_file = os.path.join(cache_dir, f"{text_hash}.mp3")
    
    # Cek apakah file MP3 sudah ada
    if not os.path.exists(mp3_file):
        print(f"Membuat file audio baru: {mp3_file}")
        tts = gTTS(text, lang=lang)
        tts.save(mp3_file)
    else:
        print(f"Menggunakan file audio yang sudah ada: {mp3_file}")
    
    # Play audio file
    pygame.mixer.init()
    pygame.mixer.music.load(mp3_file)
    pygame.mixer.music.play()
    
    # Tunggu sampai selesai
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

# Contoh penggunaan
text = "Silahkan masuk Buffer Zone Loket B untuk pemeriksaan dokumen"
text_to_speech_with_cache(text)
