# En İyi Liseler Merkezi Veri Sistemi

Bu paket, `0` okul kaydını tek JSON dosyasından yönetir.

## Dosyalar

- `data/liseler.json`: Blogger sayfalarının okuyacağı ana veri.
- `data/version.json`: sürüm ve kayıt sayısı.
- `js/veri-servisi.js`: ortak veri yükleme ve filtreleme fonksiyonları.
- `excel_to_json.py`: Excel değiştiğinde JSON'u yeniden üretir.

## GitHub'a yükleme

1. GitHub'da `eniyiliseler-data` adında **public** depo açın.
2. Bu klasördeki dosyaları deponun ana dizinine yükleyin.
3. `js/veri-servisi.js` içindeki `GITHUB_KULLANICI_ADINIZ` alanını değiştirin.
4. Blogger sayfasına şu script etiketini ekleyin:

```html
<script src="https://raw.githack.com/GITHUB_KULLANICI_ADINIZ/eniyiliseler-data/main/js/veri-servisi.js"></script>
```

## Blogger kullanım örneği

```html
<div id="sonuc"></div>
<script>
EnIyiLiselerVeri.ileGore("ANKARA").then(okullar => {
  document.getElementById("sonuc").innerHTML =
    okullar.map(o => `<div>${o.okul_adi} - ${o.yillar["2025"].taban_puan ?? "-"}</div>`).join("");
});
</script>
```

## Güncelleme

Excel'i aynı klasöre koyun ve:

```bash
python excel_to_json.py
```

komutunu çalıştırın. Ardından yeni `data/liseler.json` dosyasını GitHub'a yükleyin.
