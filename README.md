# Kitap Okuma Takip Sistemi

Python ile geliştirilen, terminalde çalışan menü tabanlı bir okuma takip uygulamasıdır.

## Projenin Amacı
Okunan kitapları kaydetmek, türlerine göre incelemek ve toplam okunan sayfa sayısını görmektir. Proje; fonksiyon, döngü, koşul, liste, sözlük, dosya işlemleri ve `try-except` konularını uygular.

## Projenin Özellikleri
- Numaralarla yönetilen menü
- Altı tür: Roman, Hikaye, Şiir, Bilim, Tarih, Diğer
- Kayıt tarihinin otomatik eklenmesi
- Tür bazında kitap sayısı ve toplam sayfa
- Kayıtların `kitaplar.json` dosyasında saklanması
- Hatalı girişlerde uyarı

## Kullanıcı İşlemleri
| Menü | İşlem | Açıklama |
|---|---|---|
| 1 | Ekle | Kitap adı, yazar, tür ve sayfa sayısı girilir. |
| 2 | Listele | Tüm kitaplar numaralı gösterilir. |
| 3 | Sil | Seçilen kitap silinir. |
| 4 | Özet | Tür dağılımı, toplam kitap ve sayfa gösterilir. |
| 5 | Çıkış | Program kapatılır. |

## Yönetici İşlemleri
Uygulama tek kullanıcılıdır; yönetici hesabı veya paneli yoktur.

## Kullanılan Teknolojiler
| Teknoloji | Kullanım Amacı |
|---|---|
| Python 3 | Programlama dili |
| `json` modülü | Dosyaya kaydetme ve okuma |
| `datetime` modülü | Günün tarihini alma |
| Anthropic Claude | Yapay zeka desteği |

## Kurulum ve Çalıştırma
1. Python 3 kurulu olmalıdır. Ek kütüphane gerekmez.
2. Proje dosyalarını bir klasöre indirin.
3. Klasörde terminal açıp çalıştırın:

```
python kitap_takip.py
```

## Örnek Kullanım
```
--- KİTAP OKUMA TAKİP ---
1) Ekle  2) Listele  3) Sil  4) Özet  5) Çıkış
Seçiminiz: 1
Kitap adı: Çalıkuşu
Yazar: Reşat Nuri Güntekin
1 - Roman
2 - Hikaye
3 - Şiir
4 - Bilim
5 - Tarih
6 - Diğer
Tür numarası: 1
Sayfa sayısı: 400
Kitap eklendi.
```

## Kodun Çalışma Mantığı
| Fonksiyon | Görevi |
|---|---|
| `yukle()` | Kayıtlı kitapları okur. |
| `kaydet()` | Listeyi dosyaya yazar. |
| `numara_al()` | Geçerli bir tam sayı alana kadar sorar. |
| `ekle()` | Yeni kitap ekler. |
| `listele()` | Kitapları yazdırır. |
| `sil()` | Seçilen kitabı siler. |
| `ozet()` | Tür dağılımını ve toplamları hesaplar. |
| `menu()` | Çıkış seçilene kadar menüyü tekrarlar. |

Her kitap bir sözlük, bütün kitaplar ise bir liste olarak tutulur.

## Hata Yönetimi
| Durum | Davranış |
|---|---|
| Sayı yerine harf | Uyarı verip tekrar sorar. |
| Aralık dışı numara (sayfa için 1-10000) | Uyarı verip tekrar sorar. |
| Boş kitap adı veya yazar | Ana menüye döner. |
| Kayıt dosyası yok | Boş listeyle başlar. |
| Kayıt dosyası bozuk | Uyarı verip kapanır. |

## Projenin Sınırları ve Geliştirme Fikirleri
Kayıt düzenleme, kitap arama, kitaba puan verme ve grafik arayüz henüz yoktur.

## Yapay Zeka Kullanımı
Kodun ilk sürümü ve README, Anthropic Claude desteğiyle hazırlanmıştır.
