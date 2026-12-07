import pygame
import struct
import io
import math

def generate_tone(frequency, duration_ms, volume=0.3, sample_rate=22050):
    """Tạo sóng sin đơn giản, trả về bytes WAV trong bộ nhớ"""
    num_samples = int(sample_rate * duration_ms / 1000)
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        # Envelope: fade out nhanh ở cuối
        envelope = max(0, 1 - (i / num_samples) ** 0.5)
        value = int(volume * envelope * 32767 * math.sin(2 * math.pi * frequency * t))
        value = max(-32768, min(32767, value))
        samples.append(struct.pack('<h', value))
    
    raw_data = b''.join(samples)
    
    # Tạo WAV header
    buf = io.BytesIO()
    # RIFF header
    data_size = len(raw_data)
    buf.write(b'RIFF')
    buf.write(struct.pack('<I', 36 + data_size))
    buf.write(b'WAVE')
    # fmt chunk
    buf.write(b'fmt ')
    buf.write(struct.pack('<I', 16))  # chunk size
    buf.write(struct.pack('<H', 1))   # PCM
    buf.write(struct.pack('<H', 1))   # mono
    buf.write(struct.pack('<I', sample_rate))
    buf.write(struct.pack('<I', sample_rate * 2))  # byte rate
    buf.write(struct.pack('<H', 2))   # block align
    buf.write(struct.pack('<H', 16))  # bits per sample
    # data chunk
    buf.write(b'data')
    buf.write(struct.pack('<I', data_size))
    buf.write(raw_data)
    
    buf.seek(0)
    return buf

def generate_sweep(freq_start, freq_end, duration_ms, volume=0.3, sample_rate=22050):
    """Tạo sweep tần số (tần số thay đổi dần)"""
    num_samples = int(sample_rate * duration_ms / 1000)
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        progress = i / num_samples
        freq = freq_start + (freq_end - freq_start) * progress
        envelope = max(0, 1 - progress ** 0.7)
        value = int(volume * envelope * 32767 * math.sin(2 * math.pi * freq * t))
        value = max(-32768, min(32767, value))
        samples.append(struct.pack('<h', value))
    
    raw_data = b''.join(samples)
    
    buf = io.BytesIO()
    data_size = len(raw_data)
    buf.write(b'RIFF')
    buf.write(struct.pack('<I', 36 + data_size))
    buf.write(b'WAVE')
    buf.write(b'fmt ')
    buf.write(struct.pack('<I', 16))
    buf.write(struct.pack('<H', 1))
    buf.write(struct.pack('<H', 1))
    buf.write(struct.pack('<I', sample_rate))
    buf.write(struct.pack('<I', sample_rate * 2))
    buf.write(struct.pack('<H', 2))
    buf.write(struct.pack('<H', 16))
    buf.write(b'data')
    buf.write(struct.pack('<I', data_size))
    buf.write(raw_data)
    buf.seek(0)
    return buf

def generate_multi_tone(notes, volume=0.3, sample_rate=22050):
    """Tạo âm thanh gồm nhiều nốt liên tiếp. notes = [(freq, duration_ms), ...]"""
    all_samples = []
    for freq, duration_ms in notes:
        num_samples = int(sample_rate * duration_ms / 1000)
        for i in range(num_samples):
            t = i / sample_rate
            envelope = max(0, 1 - (i / num_samples) ** 0.5)
            if freq > 0:
                value = int(volume * envelope * 32767 * math.sin(2 * math.pi * freq * t))
            else:
                value = 0  # Nghỉ
            value = max(-32768, min(32767, value))
            all_samples.append(struct.pack('<h', value))
    
    raw_data = b''.join(all_samples)
    
    buf = io.BytesIO()
    data_size = len(raw_data)
    buf.write(b'RIFF')
    buf.write(struct.pack('<I', 36 + data_size))
    buf.write(b'WAVE')
    buf.write(b'fmt ')
    buf.write(struct.pack('<I', 16))
    buf.write(struct.pack('<H', 1))
    buf.write(struct.pack('<H', 1))
    buf.write(struct.pack('<I', sample_rate))
    buf.write(struct.pack('<I', sample_rate * 2))
    buf.write(struct.pack('<H', 2))
    buf.write(struct.pack('<H', 16))
    buf.write(b'data')
    buf.write(struct.pack('<I', data_size))
    buf.write(raw_data)
    buf.seek(0)
    return buf

def create_sounds():
    """Tạo tất cả âm thanh của game, trả về dict các pygame.mixer.Sound"""
    pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
    
    sounds = {}
    
    # Ăn chấm nhỏ — tiếng "tíc" ngắn
    sounds['eat_dot'] = pygame.mixer.Sound(generate_tone(600, 50, volume=0.15))
    
    # Ăn power pellet — sweep tần số lên
    sounds['eat_power'] = pygame.mixer.Sound(generate_sweep(200, 800, 250, volume=0.25))
    
    # Ăn ghost — sweep xuống "chomp"
    sounds['eat_ghost'] = pygame.mixer.Sound(generate_sweep(800, 200, 200, volume=0.3))
    
    # Mất mạng — 3 nốt giảm dần
    sounds['death'] = pygame.mixer.Sound(generate_multi_tone([
        (400, 150), (300, 150), (200, 300)
    ], volume=0.3))
    
    # Game over — tiếng trầm kéo dài
    sounds['game_over'] = pygame.mixer.Sound(generate_multi_tone([
        (300, 200), (250, 200), (200, 200), (150, 400)
    ], volume=0.3))
    
    # Thắng level — fanfare 3 nốt tăng
    sounds['victory'] = pygame.mixer.Sound(generate_multi_tone([
        (523, 150), (659, 150), (784, 300)
    ], volume=0.3))
    
    # Thắng game — fanfare dài hơn
    sounds['win_game'] = pygame.mixer.Sound(generate_multi_tone([
        (523, 120), (659, 120), (784, 120), (1047, 400)
    ], volume=0.3))
    
    # Menu select — tiếng bíp
    sounds['menu_select'] = pygame.mixer.Sound(generate_tone(800, 100, volume=0.2))
    
    # Ready — 2 nốt ngắn
    sounds['ready'] = pygame.mixer.Sound(generate_multi_tone([
        (440, 150), (0, 50), (660, 200)
    ], volume=0.25))
    
    # Level up — sweep lên nhanh
    sounds['level_up'] = pygame.mixer.Sound(generate_sweep(300, 1200, 400, volume=0.3))
    
    return sounds
