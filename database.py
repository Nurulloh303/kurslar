import sqlite3

class Database:
    def __init__(self, db_name='main.db'):
        self.database = db_name

    def execute(self, sql, *args, commit=False, fetchone=False, fetchall=False):
        with sqlite3.connect(self.database) as db:
            cursor = db.cursor()
            cursor.execute(sql, args)

            result = None
            if fetchone:
                result = cursor.fetchone()
            elif fetchall:
                result = cursor.fetchall()

            if commit:
                db.commit()

        return result

    def create_table_kurslar(self):
        sql = """CREATE TABLE IF NOT EXISTS kurslar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nomi TEXT NOT NULL UNIQUE
        )"""
        self.execute(sql, commit=True)

    def create_table_darslar(self):
        sql = """CREATE TABLE IF NOT EXISTS darslar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kurs_id INTEGER NOT NULL,
    nomi TEXT NOT NULL,
    matn TEXT NOT NULL,
    FOREIGN KEY (kurs_id) REFERENCES kurslar (id)
)"""
        self.execute(sql, commit=True)

    def insert_kurslar_nomi(self, nomi):
        sql = """INSERT INTO kurslar (nomi) VALUES (?)"""
        self.execute(sql, nomi, commit=True)

    def get_kurs_id_by_name(self, nomi):
        sql = """SELECT id FROM kurslar WHERE nomi = ?"""
        return self.execute(sql, nomi, fetchone=True)

    def get_kurslar(self):
        sql = """SELECT * FROM kurslar"""
        return self.execute(sql, fetchall=True)

    def get_darslar_by_kurslar(self, kurs_id):
        sql = """SELECT id, nomi FROM darslar WHERE kurs_id = ?"""
        return self.execute(sql, kurs_id, fetchall=True)

    def insert_darslar(self, kurs_id, dars_nomi, matn):
        sql = """INSERT INTO darslar (kurs_id, nomi, matn) VALUES (?, ?, ?)"""
        self.execute(sql, kurs_id, dars_nomi, matn, commit=True)


    def get_dars_by_nomi(self, dars_nomi):
        sql = """SELECT matn FROM darslar WHERE nomi = ?"""
        return self.execute(sql, dars_nomi, fetchone=True)

