import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

class OgrenciNotAnalizSistemi:
    def __init__(self, dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.df=None

    def veriyi_oku(self):
        try:
            self.df = pd.read_csv(self.dosya_yolu)
            
            if self.df.empty:
                raise ValueError("Veri dosyası boş.")

            gerekli_sutunlar = ( 'isim', 'yas', 'bolum', 'not' )

            for sutun in gerekli_sutunlar:
                if sutun not in self.df.columns:
                    raise ValueError(f"Veri dosyasında '{sutun}' sütunu eksik.")

            self.df["not"]= pd.to_numeric(self.df["not"], errors='raise' )
            print("Veri başarıyla yüklendi ve sütunlar doğrulandı.")
            print(self.df)
        except FileNotFoundError:
            print(f"Hata: '{self.dosya_yolu}' dosyası bulunamadı.")
        except pd.errors.EmptyDataError:
            print(f"Hata: '{self.dosya_yolu}' dosyası boş.")
        except ValueError as error:
            print(f"Hata: {error}")
        except Exception as error:
            print(f"Beklenmeyen bir hata oluştu: {error}")

    def numpy_ile_hesaplama(self):
        try:
            if self.df is None:
                raise ValueError("Veri yüklenmedi. Lütfen önce veriyi yükleyin.")

        
            notlar = self.df['not'].to_numpy()
            istatistikler = {
                'ortalama': np.mean(notlar),
                'medyan': np.median(notlar),
                'standart_sapma': np.std(notlar),
                'min': np.min(notlar),
                'max': np.max(notlar)
            }
            print("Not istatistikleri hesaplandı:")
            for key, value in istatistikler.items():
                print(f"{key}: {value}")
        except Exception as error:
            print(f"İstatistik hesaplanırken bir hata oluştu: {error}")

    def pandas_ile_filtreleme(self):
        try:
            if self.df is None:
                raise ValueError("Veri yüklenmedi. Lütfen önce veriyi yükleyin.")

            print("pandas ile filtreleme işlemi sonucu:")

            yas_22_ustu = self.df[self.df['yas'] > 22]
            print(f"Yaşı 22'den büyük olan öğrenciler: {yas_22_ustu.shape[0]}")
            yapay_zeka_bolumu = self.df[self.df['bolum'] == 'Yapay Zeka']
            print(f"Yapay Zeka bölümünden olan öğrenciler: {yapay_zeka_bolumu.shape[0]}")
            yuksek_notlar = self.df[self.df['not'] > 90]
            print(f"90'dan yüksek not alan öğrenciler: {yuksek_notlar.shape[0]}")
        except Exception as error:
            print(f"Filtreleme işlemi sırasında bir hata oluştu: {error}")

    def matplotlib_ile_gorsellestirme(self):
        try:
            if self.df is None:
                raise ValueError("Veri yüklenmedi. Lütfen önce veriyi yükleyin.")

            plt.figure(figsize=(10, 6))
            plt.bar(self.df['isim'], self.df['not'], color='skyblue')
            plt.title('Öğrenci Not Grafiği')
            plt.xlabel('Öğrenciler')
            plt.ylabel('Notlar')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        except Exception as error:
            print(f"Görselleştirme sırasında bir hata oluştu: {error}")                        
        except ValueError as error:
            print(f"Görselleştirme sırasında bir hata oluştu: {error}")
    def calistir(self):
        self.veriyi_oku()
        if self.df is None:
            print("Analiz durduruldu: Veri yüklenemedi veya eksik sütunlar var.")
            return
        self.numpy_ile_hesaplama()
        self.pandas_ile_filtreleme()
        self.matplotlib_ile_gorsellestirme()
if __name__ == "__main__":
    dosya_yolu = "ogrenci_notlari.csv"  # CSV dosyasının yolu
    analiz_sistemi = OgrenciNotAnalizSistemi(dosya_yolu)
    analiz_sistemi.calistir()