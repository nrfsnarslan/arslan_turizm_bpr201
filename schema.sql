CREATE TABLE IF NOT EXISTS icerikler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL CHECK (length(trim(baslik)) BETWEEN 1 AND 200),
    aciklama TEXT NOT NULL DEFAULT '',
    bilgi TEXT NOT NULL DEFAULT '',
    olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tur_yeri TEXT UNIQUE CHECK (
        tur_yeri IS NULL OR tur_yeri IN (
            'Bartın - Ankara',
            'Bartın - İstanbul',
            'Bartın - Çanakkale',
            'Bartın - İzmir',
            'Bartın - Muğla',
            'Bartın - Antalya',
            'Bartın - Gaziantep',
            'Bartın - Mardin',
            'Bartın - Samsun',
            'Bartın - Trabzon'
        )
    ),
    baz_fiyat INTEGER CHECK (baz_fiyat BETWEEN 1300 AND 5000),
    ogrenci_fiyati INTEGER CHECK (
        ogrenci_fiyati = baz_fiyat * 65 / 100
    ),
    kampanya_fiyati INTEGER CHECK (
        kampanya_fiyati > 0 AND kampanya_fiyati < baz_fiyat
    ),
    kontenjan INTEGER CHECK (kontenjan BETWEEN 15 AND 50),
    min_yas INTEGER CHECK (min_yas = 18),
    max_yas INTEGER CHECK (max_yas = 55),
    CHECK (
        (tur_yeri IS NULL AND baz_fiyat IS NULL AND ogrenci_fiyati IS NULL
            AND kampanya_fiyati IS NULL AND kontenjan IS NULL
            AND min_yas IS NULL AND max_yas IS NULL)
        OR
        (tur_yeri IS NOT NULL AND baz_fiyat IS NOT NULL
            AND ogrenci_fiyati IS NOT NULL AND kampanya_fiyati IS NOT NULL
            AND kontenjan IS NOT NULL AND min_yas IS NOT NULL
            AND max_yas IS NOT NULL)
    )
);

CREATE TABLE IF NOT EXISTS icerik_katilimcilari (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad_soyad TEXT NOT NULL CHECK (length(trim(ad_soyad)) BETWEEN 1 AND 100),
    yas INTEGER NOT NULL CHECK (yas BETWEEN 18 AND 55),
    ogrenci INTEGER NOT NULL CHECK (ogrenci IN (0, 1)),
    icerik_id INTEGER NOT NULL REFERENCES icerikler(id),
    olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_icerik_katilimcilari_icerik_id
    ON icerik_katilimcilari(icerik_id);
