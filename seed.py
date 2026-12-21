import os
import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
DATABASE_PATH = Path(
    os.environ.get(
        "DATABASE_PATH", ROOT_DIR / "instance" / "arslan_turizm.sqlite3"
    )
)

TOURS = (
    {
        "route": "Bartın - Ankara",
        "description": "Başkent'in tarihini, müzelerini ve şehir yaşamını keşfedin.",
        "info": "Anıtkabir, müzeler ve şehir merkezi için serbest gezi zamanı.",
        "base_price": 2600,
        "student_price": 1690,
        "campaign_price": 2400,
        "capacity": 30,
    },
    {
        "route": "Bartın - İstanbul",
        "description": "Boğazın iki yakasında kültür, tarih ve şehir manzaraları.",
        "info": "Tarihi yarımada ve Boğaz çevresinde rehberli gezi.",
        "base_price": 3200,
        "student_price": 2080,
        "campaign_price": 3000,
        "capacity": 35,
    },
    {
        "route": "Bartın - Çanakkale",
        "description": "Tarihin izlerini ve Çanakkale Boğazı'nı yakından görün.",
        "info": "Şehitlikler ve tarihi alanlar için planlı ziyaret.",
        "base_price": 3600,
        "student_price": 2340,
        "campaign_price": 3400,
        "capacity": 25,
    },
    {
        "route": "Bartın - İzmir",
        "description": "Ege'nin sahil havası ve İzmir'in canlı kent kültürü.",
        "info": "Konak, Kordon ve şehir merkezinde gezi zamanı.",
        "base_price": 4100,
        "student_price": 2665,
        "campaign_price": 3900,
        "capacity": 30,
    },
    {
        "route": "Bartın - Muğla",
        "description": "Muğla'nın sahil rotaları ve Ege'nin doğal güzellikleri.",
        "info": "Şehir ve sahil çevresinde günübirlik gezi programı.",
        "base_price": 4500,
        "student_price": 2925,
        "campaign_price": 4300,
        "capacity": 25,
    },
    {
        "route": "Bartın - Antalya",
        "description": "Akdeniz kıyıları, tarihi sokaklar ve güneşli bir rota.",
        "info": "Kaleiçi ve şehir sahilinde planlı serbest zaman.",
        "base_price": 4300,
        "student_price": 2795,
        "campaign_price": 4100,
        "capacity": 35,
    },
    {
        "route": "Bartın - Gaziantep",
        "description": "Gastronomi, müzeler ve köklü kent kültürü bir arada.",
        "info": "Şehir merkezi ve kültür durakları için gezi programı.",
        "base_price": 4800,
        "student_price": 3120,
        "campaign_price": 4600,
        "capacity": 20,
    },
    {
        "route": "Bartın - Mardin",
        "description": "Taş mimarisi ve farklı kültürlerin buluştuğu özel bir rota.",
        "info": "Tarihi Mardin sokaklarında rehberli şehir gezisi.",
        "base_price": 5000,
        "student_price": 3250,
        "campaign_price": 4800,
        "capacity": 20,
    },
    {
        "route": "Bartın - Samsun",
        "description": "Karadeniz kıyısında tarih ve şehir manzaraları.",
        "info": "Sahil, Bandırma Vapuru ve şehir merkezi ziyaretleri.",
        "base_price": 2300,
        "student_price": 1495,
        "campaign_price": 2100,
        "capacity": 40,
    },
    {
        "route": "Bartın - Trabzon",
        "description": "Karadeniz'in doğasında kültür ve şehir keşfi.",
        "info": "Şehir merkezinde ve yakın çevrede planlı gezi.",
        "base_price": 3900,
        "student_price": 2535,
        "campaign_price": 3700,
        "capacity": 30,
    },
)


def seed_db(connection):
    connection.executemany(
        """
        INSERT INTO icerikler (
            baslik, aciklama, bilgi, tur_yeri, baz_fiyat, ogrenci_fiyati,
            kampanya_fiyati, kontenjan, min_yas, max_yas
        )
        VALUES (
            :route, :description, :info, :route, :base_price, :student_price,
            :campaign_price, :capacity, 18, 55
        )
        ON CONFLICT(tur_yeri) DO NOTHING
        """,
        TOURS,
    )


def seed_database(database_path=DATABASE_PATH):
    database_path = str(database_path)
    if database_path != ":memory:":
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        schema = (ROOT_DIR / "schema.sql").read_text(encoding="utf-8")
        connection.executescript(schema)
        seed_db(connection)
        connection.commit()
    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()
    print(f"Başlangıç içerikleri hazır: {DATABASE_PATH}")
