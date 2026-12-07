# Ek D. Robot parçalarını 3D yazıcıda basın

Robotun plastik parçaları açık kaynaktır. 3D yazıcınız varsa onları satın almak yerine
basabilirsiniz. Elektronik, motorlar ve bağlantı elemanları yine montaj kitinden veya kendi
kaynaklarınızdan gelir.

## Dosyaları edinin

Dosyaları [makerspet.com/blog/bld-120mm-pack](https://makerspet.com/blog/bld-120mm-pack/)
adresindeki montaj kılavuzunun "Download Files for 3D Printing" bölümünden indirin. O sayfada her
zaman en güncel sürümler bulunur:

- Taban, LiDAR halkaları, LiDAR direkleri, kart direkleri, denge makarası, makara tutucuları ve 2S
  pil tutucu dayanağı için **3MF dosyaları**
- Tekerlekler için **3MF dosyaları**
- Motor kelepçeleri için **3MF dosyaları**
- Tasarımı değiştirmek isterseniz eksiksiz **Autodesk Fusion 360** modeli (`.f3d`)

Taban, Maker's Pet ESP32-E geliştirme kartı modülüne göre tasarlanmıştır.

## Filament

Parçaları **PETG** ile basın. PLA da olur, ancak çok daha düşük bir sıcaklıkta yumuşar: güneşte
veya sıcak bir arabada bırakılan PLA bir robot eğilip bükülebilir ya da eriyebilir.

## Slicer ayarları

Slicer'ınızda **denge makarası** ve **tekerlekler** için **Seam Position** (dikiş konumu) ayarını
**Random** yapın. Dikiş hizalı olursa denge makarası yuvarlanırken ritmik olarak takırdar ve
tekerlekler robotu hafifçe yalpalatır.

## Basmadığınız parçalar

Bölüm 1'deki montaj kiti listesinden şunlar basılmaz:

- BDC-30P sürücü kartı ve Maker's Pet ESP32-E 30 pinli geliştirme kartı modülü
- LDROBOT LD14P LiDAR ve ara kablosu
- Enkoderli iki N20 redüktörlü motor ve iki motor kablosu
- İki lastik ve makaranın metal mili
- 6 adet AA pil için pil kutusu
- M3 vidalar: havşa başlı ve alyan bombe başlı

## İsteğe bağlı: 18650 pil tutucu modifikasyonu

2×18650 modifikasyonu, aynı dosya setinden basılan iki parça kullanır: **pil tutucu dayanağı** ve
**daha geniş LiDAR halkası**. Bölüm 1, şarj edilebilir pillerle ilgili güvenlik uyarılarıyla
birlikte nasıl monte edileceğini gösterir.
