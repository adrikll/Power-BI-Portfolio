import os
import sqlite3
import pandas as pd
from sqlalchemy import create_engine

DATA_DIR = "data/processed"
DB_DIR = "database"
DB_PATH = os.path.join(DB_DIR, "job_market.db")

FATO_CSV = os.path.join(DATA_DIR, "vagas_dados_clean.csv")
SKILLS_CSV = os.path.join(DATA_DIR, "vagas_skills.csv")


def reset_and_create_schema(conn: sqlite3.Connection):
    """Recria o esquema do banco de dados garantindo Chaves Primárias, Estrangeiras e Tipos de Dados."""
    cursor = conn.cursor()

    #Ativa o suporte a Foreign Keys no SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")

    #Limpa tabelas antigas se existirem
    cursor.execute("DROP TABLE IF EXISTS dim_vagas_skills;")
    cursor.execute("DROP TABLE IF EXISTS fato_vagas;")

    #Tabela Fato: fato_vagas (vaga_id como Primary Key)
    cursor.execute(
        """
        CREATE TABLE fato_vagas (
            vaga_id INTEGER PRIMARY KEY,
            cargo_padronizado TEXT,
            titulo_original TEXT,
            empresa TEXT,
            fonte TEXT,
            senioridade TEXT,
            modalidade TEXT,
            tipo_contratacao TEXT,
            salario TEXT,
            cidade TEXT,
            estado TEXT,
            pais TEXT,
            data_publicacao TEXT,
            data_coleta TEXT,
            url TEXT,
            descricao_limpa TEXT
        );
    """
    )

    #Tabela Dimensional: dim_vagas_skills (com Foreign Key e novas colunas)
    cursor.execute(
        """
        CREATE TABLE dim_vagas_skills (
            vaga_id INTEGER,
            cargo_padronizado TEXT,
            senioridade TEXT,
            skill TEXT,
            categoria_skill TEXT,
            FOREIGN KEY (vaga_id) REFERENCES fato_vagas (vaga_id)
        );
    """
    )

    conn.commit()


def main():
    print("Iniciando a fase de Carga (Load) para o Banco de Dados SQL...")

    df_fato = pd.read_csv(FATO_CSV)
    df_skills = pd.read_csv(SKILLS_CSV)

    conn = sqlite3.connect(DB_PATH)
    reset_and_create_schema(conn)
    conn.close()

    #Carga via SQLAlchemy usando if_exists='append' (Preserva o DDL criado!)
    engine = create_engine(f"sqlite:///{DB_PATH}")

    print("Gravando dados na tabela 'fato_vagas'...")
    df_fato.to_sql(
        name="fato_vagas",
        con=engine,
        if_exists="append",  
        index=False,
    )

    print("Gravando dados na tabela 'dim_vagas_skills'...")
    df_skills.to_sql(
        name="dim_vagas_skills",
        con=engine,
        if_exists="append", 
        index=False,
    )

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_fato_cargo ON fato_vagas(cargo_padronizado);"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_fato_estado ON fato_vagas(estado);"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_fato_senioridade ON fato_vagas(senioridade);"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_skills_vaga_id ON dim_vagas_skills(vaga_id);"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_skills_skill ON dim_vagas_skills(skill);"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_skills_categoria ON dim_vagas_skills(categoria_skill);"
        )

        # Validação do volume final
        count_fato = cursor.execute(
            "SELECT COUNT(*) FROM fato_vagas;"
        ).fetchone()[0]
        count_skills = cursor.execute(
            "SELECT COUNT(*) FROM dim_vagas_skills;"
        ).fetchone()[0]

    print("Carga concluída!")
    
if __name__ == "__main__":
    main()