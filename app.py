import os
import sqlite3
from pathlib import Path

from flask import Flask, flash, g, jsonify, redirect, render_template, request, url_for

from seed import seed_db


ROOT_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE = ROOT_DIR / "instance" / "arslan_turizm.sqlite3"


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "local-development-key"),
        DATABASE=os.environ.get("DATABASE_PATH", str(DEFAULT_DATABASE)),
    )
    if test_config:
        app.config.update(test_config)

    def connect_db():
        database_path = app.config["DATABASE"]
        if database_path != ":memory:":
            Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def initialize_database():
        connection = connect_db()
        try:
            schema = (ROOT_DIR / "schema.sql").read_text(encoding="utf-8")
            connection.executescript(schema)
            seed_db(connection)
            connection.commit()
        finally:
            connection.close()

    @app.teardown_appcontext
    def close_db(_error=None):
        connection = g.pop("db", None)
        if connection is not None:
            connection.close()

    def get_db():
        if "db" not in g:
            g.db = connect_db()
        return g.db

    def get_icerikler():
        return get_db().execute(
            "SELECT * FROM icerikler ORDER BY id"
        ).fetchall()

    def get_tours():
        return get_db().execute(
            """
            SELECT icerikler.id,
                   icerikler.tur_yeri AS route,
                   icerikler.kampanya_fiyati AS price,
                   icerikler.baz_fiyat,
                   icerikler.ogrenci_fiyati,
                   icerikler.kampanya_fiyati,
                   icerikler.kontenjan AS capacity,
                   icerikler.min_yas AS min_age,
                   icerikler.max_yas AS max_age,
                   icerikler.kontenjan - (
                       SELECT COUNT(*)
                       FROM icerik_katilimcilari
                       WHERE icerik_id = icerikler.id
                   ) AS remaining
            FROM icerikler
            WHERE icerikler.tur_yeri IS NOT NULL
            ORDER BY icerikler.id
            """
        ).fetchall()

    @app.get("/api/icerikler")
    def api_icerikler_list():
        return jsonify([dict(row) for row in get_icerikler()])

    @app.post("/api/icerikler")
    def api_icerikler_create():
        if request.is_json:
            payload = request.get_json(silent=True)
        else:
            payload = request.form
        if not isinstance(payload, dict) and not hasattr(payload, "get"):
            return jsonify(error="İstek gövdesi JSON nesnesi olmalıdır."), 400

        baslik = payload.get("baslik")
        if not isinstance(baslik, str) or not baslik.strip():
            return jsonify(error="Başlık boş bırakılamaz."), 400
        baslik = baslik.strip()
        if len(baslik) > 200:
            return jsonify(error="Başlık en fazla 200 karakter olabilir."), 400

        aciklama = payload.get("aciklama", "")
        bilgi = payload.get("bilgi", "")
        if not isinstance(aciklama, str) or not isinstance(bilgi, str):
            return jsonify(error="Açıklama ve bilgi metin olmalıdır."), 400

        connection = get_db()
        cursor = connection.execute(
            """
            INSERT INTO icerikler (baslik, aciklama, bilgi)
            VALUES (?, ?, ?)
            """,
            (baslik, aciklama.strip(), bilgi.strip()),
        )
        connection.commit()
        created = connection.execute(
            "SELECT * FROM icerikler WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
        return jsonify(dict(created)), 201

    @app.get("/")
    def index():
        return render_template("index.html", tours=get_tours())

    @app.get("/icerikler")
    def icerikler():
        return render_template("icerikler.html", tours=get_tours())

    @app.route("/ekle", methods=["GET", "POST"])
    def ekle():
        tours = get_tours()
        if request.method == "POST":
            full_name = request.form.get("full_name", "").strip()
            tour_id = request.form.get("tour_id", "")
            age_text = request.form.get("age", "")
            is_student = request.form.get("is_student") == "yes"

            if not full_name or len(full_name) > 100:
                flash("Ad soyad boş bırakılamaz ve 100 karakteri aşamaz.", "error")
                return redirect(url_for("ekle"))

            try:
                age = int(age_text)
                selected_tour_id = int(tour_id)
            except (TypeError, ValueError):
                flash("Lütfen geçerli bir yaş ve güzergâh seçin.", "error")
                return redirect(url_for("ekle"))

            if not 18 <= age <= 55:
                flash("Katılım için yaş sınırı 18-55 aralığındadır.", "error")
                return redirect(url_for("ekle"))

            connection = get_db()
            connection.execute("BEGIN IMMEDIATE")
            tour = connection.execute(
                """
                SELECT id, kampanya_fiyati, ogrenci_fiyati, kontenjan
                FROM icerikler
                WHERE id = ? AND tur_yeri IS NOT NULL
                """,
                (selected_tour_id,),
            ).fetchone()
            if tour is None:
                connection.rollback()
                flash("Seçilen güzergâh bulunamadı.", "error")
                return redirect(url_for("ekle"))

            reservation_count = connection.execute(
                """
                SELECT COUNT(*)
                FROM icerik_katilimcilari
                WHERE icerik_id = ?
                """,
                (selected_tour_id,),
            ).fetchone()[0]
            if reservation_count >= tour["kontenjan"]:
                connection.rollback()
                flash("Bu turun kontenjanı dolmuştur.", "error")
                return redirect(url_for("ekle"))

            connection.execute(
                """
                INSERT INTO icerik_katilimcilari
                    (ad_soyad, yas, ogrenci, icerik_id)
                VALUES (?, ?, ?, ?)
                """,
                (full_name, age, int(is_student), selected_tour_id),
            )
            connection.commit()
            payable = (
                tour["ogrenci_fiyati"]
                if is_student
                else tour["kampanya_fiyati"]
            )
            flash(
                f"Kaydınız alındı. Ödenecek ücret: {payable:,} TL.".replace(",", "."),
                "success",
            )
            return redirect(url_for("ekle"))

        return render_template("ekle.html", tours=tours)

    @app.get("/hakkinda")
    def hakkinda():
        return render_template("hakkinda.html")

    initialize_database()
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
