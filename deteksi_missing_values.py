# Import pandas
import pandas as pd

# Membuat dataset jaringan komputer dengan missing values
data = {
    'Perangkat': ['Router1', 'Router2', 'Switch1', 'Switch2', 'Router3'],
    'Alamat_IP': ['192.168.1.1', '192.168.1.2', '192.168.1.3', '192.168.1.4', None],
    'Status_Koneksi': ['Online', None, 'Offline', 'Online', None],
    'Jumlah_Perangkat': [50, 30, None, 40, 25]
}

# Mengubah dictionary menjadi DataFrame
df = pd.DataFrame(data)

# Menampilkan DataFrame sebelum imputasi
print("Dataset sebelum imputasi:")
print(df)

# Deteksi missing values menggunakan isnull().sum()
print("\nJumlah Missing Values per Kolom:")
print(df.isnull().sum())

# Menampilkan informasi umum tentang DataFrame (termasuk missing values)
print("\nInformasi DataFrame:")
df.info()
