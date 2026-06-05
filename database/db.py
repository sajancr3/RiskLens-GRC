import sqlite3

DB_PATH = "database/risklens.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS risks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        risk_title TEXT,
        source TEXT,
        description TEXT,
        owner TEXT,

        likelihood INTEGER,
        impact INTEGER,
        control_effectiveness INTEGER,

        inherent_risk INTEGER,
        residual_risk INTEGER,
        risk_level TEXT,

        mitre TEXT,
        iso27001 TEXT,
        nist_csf TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_risk(risk):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO risks (
        risk_title,
        source,
        description,
        owner,
        likelihood,
        impact,
        control_effectiveness,
        inherent_risk,
        residual_risk,
        risk_level,
        mitre,
        iso27001,
        nist_csf
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        risk["risk_title"],
        risk["source"],
        risk["description"],
        risk["owner"],
        risk["likelihood"],
        risk["impact"],
        risk["control_effectiveness"],
        risk["inherent_risk"],
        risk["residual_risk"],
        risk["risk_level"],
        risk["mitre"],
        risk["iso27001"],
        risk["nist_csf"]
    ))

    conn.commit()
    conn.close()