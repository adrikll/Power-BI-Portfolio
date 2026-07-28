import os
import re
from datetime import datetime
import numpy as np
import pandas as pd

#Skills categorizadas
SKILLS_TAXONOMY = {
    
    "Python": ("Python", r"\bpython\b", "Linguagens de Programação"),
    "SQL": ("SQL", r"\bsql\b", "Linguagens de Programação"),
    "R": (
        "R",
        r"\b(linguagem\s*r|programação\s*r|rstudio|r\s*and\s*python|python\s*and\s*r|python/r|r/python)\b",
        "Linguagens de Programação",
    ),
    
    "JavaScript": (
        "JavaScript",
        r"\b(javascript|js|node\.?js)\b",
        "Linguagens de Programação",
    ),
    "TypeScript": (
        "TypeScript",
        r"\b(typescript|ts)\b",
        "Linguagens de Programação",
    ),
    "C#": ("C#", r"\b(c#|csharp|c\s*sharp)\b", "Linguagens de Programação"),
    "C++": ("C++", r"\b(c\+\+|cpp)\b", "Linguagens de Programação"),
    "C": (
        "C",
        r"\b(linguagem\s*c|programação\s*c)\b",
        "Linguagens de Programação",
    ),
    "Java": ("Java", r"\bjava\b", "Linguagens de Programação"),
    "Scala": ("Scala", r"\bscala\b", "Linguagens de Programação"),
    "Go / Golang": (
        "Go / Golang",
        r"\b(golang|linguagem\s*go)\b",
        "Linguagens de Programação",
    ),
    "Julia": ("Julia", r"\bjulia\b", "Linguagens de Programação"),
    "Rust": ("Rust", r"\brust\b", "Linguagens de Programação"),
    "SAS": ("SAS", r"\bsas\b", "Linguagens de Programação"),
    
    "Power BI": ("Power BI", r"\b(power\s*bi|pbi)\b", "Visualização & BI"),
    "Tableau": ("Tableau", r"\btableau\b", "Visualização & BI"),
    "Excel": ("Excel", r"\bexcel\b", "Visualização & BI"),
    "Looker": ("Looker", r"\blooker\b", "Visualização & BI"),
    "Qlik / QlikSense": (
        "Qlik / QlikSense",
        r"\b(qlik|qliksense|qlikview)\b",
        "Visualização & BI",
    ),
    "Metabase": ("Metabase", r"\bmetabase\b", "Visualização & BI"),

    "MicroStrategy": (
        "MicroStrategy",
        r"\bmicrostrategy\b",
        "Visualização & BI",
    ),
    "Grafana": ("Grafana", r"\bgrafana\b", "Visualização & BI"),
    "Superset": ("Superset", r"\bsuperset\b", "Visualização & BI"),
    "QuickSight": ("QuickSight", r"\bquicksight\b", "Visualização & BI"),
    
    "AWS": (
        "AWS",
        r"\b(aws|amazon\s*web\s*services)\b",
        "Cloud Computing & Warehouses",
    ),
    "Azure": ("Azure", r"\bazure\b", "Cloud Computing & Warehouses"),
    "GCP": (
        "GCP",
        r"\b(gcp|google\s*cloud)\b",
        "Cloud Computing & Warehouses",
    ),
    "Snowflake": ("Snowflake", r"\bsnowflake\b", "Cloud Computing & Warehouses"),
    "Databricks": (
        "Databricks",
        r"\bdatabricks\b",
        "Cloud Computing & Warehouses",
    ),
    "BigQuery": ("BigQuery", r"\bbigquery\b", "Cloud Computing & Warehouses"),
    "Redshift": ("Redshift", r"\bredshift\b", "Cloud Computing & Warehouses"),
   
    "Azure Synapse": (
        "Azure Synapse",
        r"\bsynapse\b",
        "Cloud Computing & Warehouses",
    ),
    
    "Spark / PySpark": (
        "Spark / PySpark",
        r"\b(spark|pyspark)\b",
        "Engenharia de Dados & ETL",
    ),
    "Airflow": ("Airflow", r"\bairflow\b", "Engenharia de Dados & ETL"),
    "dbt": ("dbt", r"\bdbt\b", "Engenharia de Dados & ETL"),
    "ETL / ELT": (
        "ETL / ELT",
        r"\b(etl|elt|pipeline\s*de\s*dados)\b",
        "Engenharia de Dados & ETL",
    ),
    "Kafka": ("Kafka", r"\bkafka\b", "Engenharia de Dados & ETL"),
    "Hadoop / Hive": (
        "Hadoop / Hive",
        r"\b(hadoop|hive)\b",
        "Engenharia de Dados & ETL",
    ),
    "APIs REST / RESTful": (
        "APIs REST / RESTful",
        r"\b(api|apis|rest|restful|webapi|webapis|postman|swagger)\b",
        "Engenharia de Dados & ETL",
    ),
    "FastAPI / Flask": (
        "FastAPI / Flask",
        r"\b(fastapi|flask)\b",
        "Engenharia de Dados & ETL",
    ),
    # Novas adições:
    "Talend": ("Talend", r"\btalend\b", "Engenharia de Dados & ETL"),
    "Pentaho": ("Pentaho", r"\bpentaho\b", "Engenharia de Dados & ETL"),
    "SSIS / Integration Services": (
        "SSIS / Integration Services",
        r"\b(ssis|integration\s*services)\b",
        "Engenharia de Dados & ETL",
    ),
    "AWS Glue": ("AWS Glue", r"\bglue\b", "Engenharia de Dados & ETL"),
    "Apache NiFi": ("Apache NiFi", r"\bnifi\b", "Engenharia de Dados & ETL"),
    "Prefect / Dagster": (
        "Prefect / Dagster",
        r"\b(prefect|dagster)\b",
        "Engenharia de Dados & ETL",
    ),
    
    "PostgreSQL": (
        "PostgreSQL",
        r"\b(postgres|postgresql)\b",
        "Bancos de Dados",
    ),
    "MySQL": ("MySQL", r"\bmysql\b", "Bancos de Dados"),
    "Oracle": ("Oracle", r"\boracle\b", "Bancos de Dados"),
    "SQL Server": (
        "SQL Server",
        r"\b(sql\s*server|tsql|t-sql)\b",
        "Bancos de Dados",
    ),
    "MongoDB / NoSQL": (
        "MongoDB / NoSQL",
        r"\b(mongodb|nosql)\b",
        "Bancos de Dados",
    ),
    
    "Redis": ("Redis", r"\bredis\b", "Bancos de Dados"),
    "Cassandra": ("Cassandra", r"\bcassandra\b", "Bancos de Dados"),
    "DynamoDB": ("DynamoDB", r"\bdynamodb\b", "Bancos de Dados"),
    "Elasticsearch": ("Elasticsearch", r"\belasticsearch\b", "Bancos de Dados"),
    "SQLite": ("SQLite", r"\bsqlite\b", "Bancos de Dados"),
    "MariaDB": ("MariaDB", r"\bmariadb\b", "Bancos de Dados"),
  
    "Pandas / NumPy": (
        "Pandas / NumPy",
        r"\b(pandas|numpy)\b",
        "Bibliotecas de Dados",
    ),
   
    "Polars": ("Polars", r"\bpolars\b", "Bibliotecas de Dados"),
    "DuckDB": ("DuckDB", r"\bduckdb\b", "Bibliotecas de Dados"),
    "SciPy": ("SciPy", r"\bscipy\b", "Bibliotecas de Dados"),
   
    "Machine Learning": (
        "Machine Learning",
        r"\b(machine\s*learning|ml|aprendizado\s*de\s*máquina)\b",
        "Machine Learning & IA",
    ),
    "Deep Learning": (
        "Deep Learning",
        r"\b(deep\s*learning|redes\s*neurais)\b",
        "Machine Learning & IA",
    ),
    "IA Generativa / LLM": (
        "IA Generativa / LLM",
        r"\b(llm|genai|ia\s*generativa|generative\s*ai|chatgpt|openai|prompt\s*engineering)\b",
        "Machine Learning & IA",
    ),
    "PyTorch / TensorFlow": (
        "PyTorch / TensorFlow",
        r"\b(pytorch|tensorflow|keras|scikit-learn|sklearn)\b",
        "Machine Learning & IA",
    ),
    "Estatística": (
        "Estatística",
        r"\b(estatística|estatistica|statistics)\b",
        "Machine Learning & IA",
    ),

    "Scikit-Learn": (
        "Scikit-Learn",
        r"\b(scikit-learn|sklearn)\b",
        "Machine Learning & IA",
    ),
    "XGBoost / LightGBM": (
        "XGBoost / LightGBM",
        r"\b(xgboost|lightgbm)\b",
        "Machine Learning & IA",
    ),
    "LangChain": ("LangChain", r"\blangchain\b", "Machine Learning & IA"),
    "MLflow": ("MLflow", r"\bmlflow\b", "Machine Learning & IA"),
   
    "Docker": ("Docker", r"\bdocker\b", "DevOps & Infraestrutura"),
    "Kubernetes": (
        "Kubernetes",
        r"\b(k8s|kubernetes)\b",
        "DevOps & Infraestrutura",
    ),
    "Git / GitHub": (
        "Git / GitHub",
        r"\b(git|github|gitlab)\b",
        "DevOps & Infraestrutura",
    ),
    "CI/CD": (
        "CI/CD",
        r"\bci/cd\b|\bci\s*/\s*cd\b",
        "DevOps & Infraestrutura",
    ),
    "Linux": ("Linux", r"\blinux\b", "DevOps & Infraestrutura"),
    "Terraform": ("Terraform", r"\bterraform\b", "DevOps & Infraestrutura"),
    "Bash / Shell Script": (
        "Bash / Shell Script",
        r"\b(bash|shell\s*script)\b",
        "DevOps & Infraestrutura",
    ),
}

STATE_MAP = {
    "são paulo": "SP", "sao paulo": "SP", "sp": "SP",
    "rio de janeiro": "RJ", "rj": "RJ",
    "minas gerais": "MG", "mg": "MG",
    "paraná": "PR", "parana": "PR", "pr": "PR",
    "santa catarina": "SC", "sc": "SC",
    "rio grande do sul": "RS", "rs": "RS",
    "bahia": "BA", "ba": "BA",
    "ceará": "CE", "ceara": "CE", "ce": "CE",
    "pernambuco": "PE", "pe": "PE",
    "distrito federal": "DF", "federal district": "DF", "df": "DF", 
    "brasília": "DF", "brasilia": "DF",
    "goiás": "GO", "goias": "GO", "go": "GO",
    "espírito santo": "ES", "espirito santo": "ES", "es": "ES",
    "pará": "PA", "para": "PA", "pa": "PA",
    "amazonas": "AM", "am": "AM",
    "mato grosso": "MT", "mt": "MT",
    "mato grosso do sul": "MS", "ms": "MS",
    "maranhão": "MA", "maranha": "MA", "ma": "MA",
    "paraíba": "PB", "paraiba": "PB", "pb": "PB",
    "rio grande do norte": "RN", "rn": "RN",
    "alagoas": "AL", "al": "AL",
    "sergipe": "SE", "se": "SE",
    "piauí": "PI", "piaui": "PI", "pi": "PI",
    "tocantins": "TO", "to": "TO",
    "rondônia": "RO", "rondonia": "RO", "ro": "RO",
    "acre": "AC", "ac": "AC",
    "amapá": "AP", "amapa": "AP", "ap": "AP",
    "roraima": "RR", "rr": "RR",
}

MAIN_CITIES = {
    "são paulo": ("São Paulo", "SP"), "sao paulo": ("São Paulo", "SP"),
    "rio de janeiro": ("Rio de Janeiro", "RJ"),
    "itatiba": ("Itatiba", "SP"),
    "belo horizonte": ("Belo Horizonte", "MG"),
    "curitiba": ("Curitiba", "PR"),
    "porto alegre": ("Porto Alegre", "RS"),
    "florianópolis": ("Florianópolis", "SC"), "florianopolis": ("Florianópolis", "SC"),
    "brasília": ("Brasília", "DF"), "brasilia": ("Brasília", "DF"), "distrito federal": ("Brasília", "DF"),
    "salvador": ("Salvador", "BA"),
    "recife": ("Recife", "PE"),
    "fortaleza": ("Fortaleza", "CE"),
    "goiânia": ("Goiânia", "GO"), "goiania": ("Goiânia", "GO"),
    "aparecida de goiânia": ("Aparecida de Goiânia", "GO"),
    "são luís de montes belos": ("São Luís de Montes Belos", "GO"),
    "campinas": ("Campinas", "SP"),
    "vitoria": ("Vitória", "ES"), "vitória": ("Vitória", "ES"),
    "serra": ("Serra", "ES"),
    "joinville": ("Joinville", "SC"),
    "blumenau": ("Blumenau", "SC"),
    "santos": ("Santos", "SP"),
    "osasco": ("Osasco", "SP"),
    "barueri": ("Barueri", "SP"),
    "sorocaba": ("Sorocaba", "SP"),
    "ribeirão preto": ("Ribeirão Preto", "SP"), "ribeirao preto": ("Ribeirão Preto", "SP"),
    "são josé dos campos": ("São José dos Campos", "SP"), "sao jose dos campos": ("São José dos Campos", "SP"),
    "londrina": ("Londrina", "PR"),
    "maringá": ("Maringá", "PR"), "maringa": ("Maringá", "PR"),
    "caxias do sul": ("Caxias do Sul", "RS"),
    "manaus": ("Manaus", "AM"),
    "belém": ("Belém", "PA"), "belem": ("Belém", "PA"),
    "palmas": ("Palmas", "TO"),
    "natal": ("Natal", "RN"),
    "uberlândia": ("Uberlândia", "MG"), "uberlandia": ("Uberlândia", "MG"),
    "nova lima": ("Nova Lima", "MG"),
    "macaé": ("Macaé", "RJ"), "macae": ("Macaé", "RJ"),
    "araraquara": ("Araraquara", "SP"),
    "são caetano do sul": ("São Caetano do Sul", "SP"),
    "são bernardo do campo": ("São Bernardo do Campo", "SP"),
    "majé": ("Majé", "RJ"),
    "magé": ("Majé", "RJ"),
    "divinópolis": ("Divinópolis", "MG"),
    "são josé dos pinhais": ("São José dos Pinhais", "PR"),
    "indaia": ("Indaiá", "MG"), "indaiá": ("Indaiá", "MG"),
    "são josé do rio preto": ("São José do Rio Preto", "SP"), "sao jose do rio preto": ("São José do Rio Preto", "SP"),
    "poá": ("Poá", "SP"), "poa": ("Poá", "SP"),
    "palotina": ("Palotina", "PR"),
    "varginha": ("Varginha", "MG"),
    "olimpia": ("Olimpia", "SP"), "olímpia": ("Olimpia", "SP"),
    "morumbi": ("Morumbi", "SP"),
    "cordeiro": ("Cordeiro", "RJ"),
    "santo anastácio": ("Santo Anastácio", "SP"), "santo anastacio": ("Santo Anastácio", "SP"),
    "suzano": ("Suzano", "SP"),
    "jundiaí": ("Jundiaí", "SP"), "jundiai": ("Jundiaí", "SP"),
    "dourados": ("Dourados", "MS"),
    "aracaju": ("Aracaju", "SE"),
    "aruja": ("Arujá", "SP"), "arujá": ("Arujá", "SP"),
    "chapeco": ("Chapecó", "SC"), "chapecó": ("Chapecó", "SC"),
    "maceió": ("Maceió", "AL"), "maceio": ("Maceió", "AL"),
    "toledo": ("Toledo", "PR"),
    "são josé": ("São José", "SC"), "sao jose": ("São José", "SC"),
    "taboão da serra": ("Taboão da Serra", "SP"), "taboao da serra": ("Taboão da Serra", "SP"),
    "praia grande": ("Praia Grande", "SP"),
    "são leopoldo": ("São Leopoldo", "RS"), "sao leopoldo": ("São Leopoldo", "RS"),
    "balneário camboriú": ("Balneário Camboriú", "SC"), "balneario camboriu": ("Balneário Camboriú", "SC"),
    "joaçaba": ("Joaçaba", "SC"), "joacaba": ("Joaçaba", "SC"),
    "petrolina": ("Petrolina", "PE"),
    "barretos": ("Barretos", "SP"),
    "irani": ("Irani", "SC"),
    "cachoeirinha": ("Cachoeirinha", "RS"),
    "pio ix": ("Pio IX", "PI"),
    "santana de parnaíba": ("Santana de Parnaíba", "SP"), "santana de parnaiba": ("Santana de Parnaíba", "SP"),
    "piracicaba": ("Piracicaba", "SP"),
    "boituva": ("Boituva", "SP"),
    "guarulhos": ("Guarulhos", "SP"),
    "são luís": ("São Luís", "MA"), "sao luis": ("São Luís", "MA"),
    "campo grande": ("Campo Grande", "MS"),
    "doutor pedrinho": ("Doutor Pedrinho", "SC"),
    "indaial": ("Indaial", "SC"),
    "simões filho": ("Simões Filho", "BA"), "simoes filho": ("Simões Filho", "BA"),
    "pinhais": ("Pinhais", "PR"),
    "ijuí": ("Ijuí", "RS"), "ijui": ("Ijuí", "RS"),
    "contagem": ("Contagem", "MG"),
    "sarzedo": ("Sarzedo", "MG"),
    "cascavel": ("Cascavel", "PR"),
    "pará de minas": ("Pará de Minas", "MG"), "para de minas": ("Pará de Minas", "MG"),
    "itaquaquecetuba": ("Itaquaquecetuba", "SP"),
    "valinhos": ("Valinhos", "SP"),
    "itajaí": ("Itajaí", "SC"), "itajai": ("Itajaí", "SC"),
    "vargem grande paulista": ("Vargem Grande Paulista", "SP"),
    "itaboraí": ("Itaboraí", "RJ"), "itaborai": ("Itaboraí", "RJ"),
    "casimiro de abreu": ("Casimiro de Abreu", "RJ"),
    "indaiatuba": ("Indaiatuba", "SP"),
    "salto": ("Salto", "SP"),
    "rio do sul": ("Rio do Sul", "SC"),
    "casa branca": ("Casa Branca", "SP"),
    "santo andré": ("Santo André", "SP"), "santo andre": ("Santo André", "SP"),
    "guaramirim": ("Guaramirim", "SC"),
    "espumoso": ("Espumoso", "RS")
}


CITY_TO_STATE_MAP = {
    # São Paulo
    "são paulo": "SP", "sao paulo": "SP", "campinas": "SP", "santos": "SP",
    "osasco": "SP", "barueri": "SP", "sorocaba": "SP", "ribeirão preto": "SP",
    "ribeirao preto": "SP", "são josé dos campos": "SP", "sao jose dos campos": "SP",
    "araraquara": "SP", "são caetano do sul": "SP", "são bernardo do campo": "SP",
    "jaguariúna": "SP", "jaguariuna": "SP", "aguai": "SP", "aguaí": "SP",
    "morumbi": "SP", "são josé do rio preto": "SP", "sao jose do rio preto": "SP",
    "poá": "SP", "poa": "SP", "olimpia": "SP", "olímpia": "SP", "santo anastácio": "SP", "santo anastacio": "SP",
    "suzano": "SP", "jundiaí": "SP", "jundiai": "SP", "aruja": "SP", "arujá": "SP",
    "taboão da serra": "SP", "taboao da serra": "SP", "praia grande": "SP",
    "barretos": "SP", "santana de parnaíba": "SP", "santana de parnaiba": "SP",
    "piracicaba": "SP", "boituva": "SP", "guarulhos": "SP", "itaquaquecetuba": "SP",
    "valinhos": "SP", "vargem grande paulista": "SP", "indaiatuba": "SP", "salto": "SP",
    "casa branca": "SP", "santo andré": "SP", "santo andre": "SP",
    # Rio de Janeiro
    "rio de janeiro": "RJ", "niterói": "RJ", "niteroi": "RJ", "macaé": "RJ", "macae": "RJ",
    "majé": "RJ", "cordeiro": "RJ", "itaboraí": "RJ", "itaborai": "RJ", "casimiro de abreu": "RJ",
    # Minas Gerais
    "belo horizonte": "MG", "uberlândia": "MG", "uberlandia": "MG", "nova lima": "MG",
    "divinópolis": "MG", "indaia": "MG", "indaiá": "MG", "varginha": "MG",
    "contagem": "MG", "sarzedo": "MG", "pará de minas": "MG", "para de minas": "MG",
    # Paraná
    "curitiba": "PR", "londrina": "PR", "maringá": "PR", "maringa": "PR",
    "são josé dos pinhais": "PR", "palotina": "PR", "toledo": "PR",
    "pinhais": "PR", "cascavel": "PR",
    # Santa Catarina
    "florianópolis": "SC", "florianopolis": "SC", "joinville": "SC", "blumenau": "SC", "pomerode": "SC",
    "chapeco": "SC", "chapecó": "SC", "são josé": "SC", "sao jose": "SC",
    "balneário camboriú": "SC", "balneario camboriu": "SC", "joaçaba": "SC", "joacaba": "SC",
    "irani": "SC", "doutor pedrinho": "SC", "indaial": "SC", "itajaí": "SC", "itajai": "SC",
    "rio do sul": "SC", "guaramirim": "SC",
    # Rio Grande do Sul
    "porto alegre": "RS", "caxias do sul": "RS", "montenegro": "RS",
    "são leopoldo": "RS", "sao leopoldo": "RS", "cachoeirinha": "RS",
    "ijuí": "RS", "ijui": "RS", "espumoso": "RS",
    # Nordeste
    "salvador": "BA", "recife": "PE", "fortaleza": "CE", "natal": "RN", "garanhuns": "PE",
    "aracaju": "SE", "maceió": "AL", "maceio": "AL", "petrolina": "PE",
    "pio ix": "PI", "são luís": "MA", "sao luis": "MA", "simões filho": "BA", "simoes filho": "BA",
    # Centro-Oeste / Norte / Outros
    "brasília": "DF", "brasilia": "DF", "distrito federal": "DF",
    "goiânia": "GO", "goiania": "GO", "aparecida de goiânia": "GO", "são luís de montes belos": "GO",
    "manaus": "AM", "belém": "PA", "belem": "PA", "palmas": "TO", "vitória": "ES", "vitoria": "ES",
    "serra": "ES", "dourados": "MS", "campo grande": "MS"
}

US_STATES = [
    "IN",
    "IL",
    "CA",
    "NY",
    "TX",
    "FL",
    "WA",
    "MA",
    "NC",
    "VA",
    "OH",
    "GA",
    "MI",
    "CO",
    "AZ",
    "US",
    "USA",
]

def standardize_job_title(title: str) -> str:
    """Padroniza títulos heterogêneos de vagas em categorias limpas da área de dados."""
    text = str(title).lower()

    if re.search(
        r"\b(machine\s*learning|ml|ia|ai|inteligência\s*artificial|artificial\s*intelligence)\b",
        text,
    ):
        return "Engenheiro de Machine Learning / IA"
    elif re.search(r"\b(arquiteto|architect)\b", text):
        return "Arquiteto de Dados"
    elif re.search(
        r"\b(analytics\s*engineer|engenheiro\s*de\s*analytics)\b", text
    ):
        return "Engenheiro de Analytics"
    elif re.search(r"\b(engenheiro|engineer)\b", text) and re.search(
        r"\b(dados|data)\b", text
    ):
        return "Engenheiro de Dados"
    elif re.search(r"\b(cientista|scientist)\b", text):
        return "Cientista de Dados"
    elif re.search(r"\b(bi|business\s*intelligence)\b", text):
        return "Analista de BI"
    elif re.search(r"\b(performance|insights)\b", text):
        return "Analista de Performance / Insights"
    elif re.search(
        r"\b(inteligência\s*de\s*dados|data\s*intelligence)\b", text
    ):
        return "Analista de Inteligência de Dados"
    elif re.search(
        r"\b(analista|analyst|analytics)\b", text
    ) or "dados" in text or "data" in text:
        return "Analista de Dados"

    return "Outros (Engenharia / TI)"


def extract_seniority(title: str, description: str) -> str:
    """Extrai senioridade da vaga isolando o nível de experiência."""
    full_text = f"{title} {description}".lower()

    if re.search(r"\b(estágio|estag|estagiário|intern|internship)\b", full_text):
        return "Estágio"
    elif re.search(r"\b(júnior|junior|jr)\b", full_text):
        return "Júnior"
    elif re.search(r"\b(pleno|pl)\b", full_text):
        return "Pleno"
    elif re.search(
        r"\b(sênior|senior|sr|especialista|principal)\b", full_text
    ):
        return "Sênior"
    elif re.search(
        r"\b(lead|líder|lider|tech\s*lead|coordenador|coordenadora|gerente|head|director)\b",
        full_text,
    ):
        return "Liderança / Gestão"

    return "Não Especificado"


def extract_work_mode(title: str, description: str, location: str) -> str:
    """Identifica modelo de trabalho (Remoto, Híbrido, Presencial) varrendo Título, Descrição e Localização."""
    
    text = f"{str(title)} {str(description)} {str(location)}".lower()
    
    if re.search(
        r"\b(remoto|home\s*office|100%\s*remoto|teletrabalho|work\s*from\s*home|remote)\b",
        text,
    ):
        return "Remoto"
    elif re.search(
        r"\b(híbrido|hibrido|hybrid|modelo\s*híbrido|presencial/remoto)\b", text
    ):
        return "Híbrido"
    elif re.search(
        r"\b(presencial|on-site|onsite|no\s*escritório|in-office)\b", text
    ):
        return "Presencial"
    return "Não Especificado"


def extract_contract_type(description: str) -> str:
    """Identifica regime contratual (CLT, PJ, Estágio)."""
    text = str(description).upper()
    if re.search(r"\b(CLT|EFETIVO|CARTEIRA\s*ASSINADA)\b", text):
        return "CLT"
    elif re.search(r"\b(PJ|PESSOA\s*JURÍDICA|PRESTADOR|CONTRATANTE)\b", text):
        return "PJ"
    elif re.search(r"\b(ESTÁGIO|ESTAGIÁRIO|INTERN)\b", text):
        return "Estágio"
    return "Não Especificado"


def extract_salary_info(row) -> str:
    """Extrai salários combinando dados oficiais da API e RegEx no texto."""
    min_amt = row.get("min_amount")
    max_amt = row.get("max_amount")
    curr = (
        str(row.get("currency", "BRL")).upper()
        if pd.notna(row.get("currency"))
        else "BRL"
    )
    interval = (
        str(row.get("interval", "")).lower()
        if pd.notna(row.get("interval"))
        else ""
    )

    if pd.notna(min_amt) and min_amt > 0:
        symbol = "R$" if curr in ["BRL", "NAN", "NONE", ""] else f"{curr} $"

        if "hour" in interval:
            return f"{symbol} {min_amt:.0f}/hora"

        if pd.notna(max_amt) and max_amt > min_amt:
            return f"{symbol} {min_amt:,.0f} a {symbol} {max_amt:,.0f}".replace(
                ",", "."
            )
        return f"{symbol} {min_amt:,.0f}".replace(",", ".")

    text = str(row.get("descricao_limpa", row.get("description", "")))

    FORBIDDEN_CONTEXTS = [
        "vr",
        "va",
        "vale",
        "refeição",
        "refeicao",
        "alimentação",
        "alimentacao",
        "auxílio",
        "auxilio",
        "home office",
        "voucher",
        "trilhão",
        "trilhao",
        "bilhão",
        "bilhao",
        "milhão",
        "milhao",
        "faturamento",
        "ativos",
        "plano de saúde",
        "plano de saude",
        "descontado",
    ]

    patterns = [
        r"(?:salário|remuneração|faixa\s*salarial|pretensão)\s*(?:fixo|bruto)?\s*(?:de|até|:\s*)?\s*(R\$\s?\d{1,2}\.\d{3}(?:,\d{2})?)",
        r"(R\$\s?\d{1,2}\.\d{3}\s*(?:a|até|-)\s*R\$\s?\d{1,2}\.\d{3})",
    ]

    for pat in patterns:
        matches = re.finditer(pat, text, re.IGNORECASE)
        for m in matches:
            val_str = m.group(0)
            start = max(0, m.start() - 50)
            end = min(len(text), m.end() + 50)
            context = text[start:end].lower()

            if any(forbidden in context for forbidden in FORBIDDEN_CONTEXTS):
                continue

            salary_match = re.search(
                r"R\$\s?\d{1,2}\.\d{3}(?:\s*(?:a|até|-)\s*R\$\s?\d{1,2}\.\d{3})?",
                val_str,
            )
            if salary_match:
                return salary_match.group(0)

    match_usd = re.search(
        r"(\$\s?\d{1,3}(?:,\d{3})*(?:\s*(?:a|até|-)\s*\$\s?\d{1,3}(?:,\d{3})*)?\s?(?:USD|dólares|/mês)?)",
        text,
        re.IGNORECASE,
    )
    if match_usd:
        val_usd = match_usd.group(0).strip()
        numbers_usd = [int(n) for n in re.findall(r"\d+", val_usd.replace(",", ""))]
        if numbers_usd and max(numbers_usd) >= 500:
            return val_usd

    return "A Combinar / Não Informado"


def extract_location_details(row):
    """Extrai Cidade, Estado (Sigla UF) e País em 3 camadas (API -> Título -> Descrição)."""
    loc_str = str(row.get("location", "")).strip()
    title_str = str(row.get("titulo_original", row.get("title", ""))).strip()
    desc_str = str(row.get("descricao_limpa", row.get("description", ""))).strip()

    if loc_str and loc_str.lower() not in [
        "nan", "none", "null", "brazil", "brasil", "remoto",
    ]:
        parts = [p.strip() for p in re.split(r"[,\-]", loc_str)]

        last_part = parts[-1].upper()
        if last_part in ["US", "USA", "UNITED STATES"]:
            cidade = parts[0]
            estado = parts[1] if len(parts) > 1 else "Não Especificado"
            return cidade, estado, "Estados Unidos"

        if len(parts) >= 3:  # Ex: São Paulo, São Paulo, Brazil
            cidade = parts[0]
            st_key = parts[1].lower()
            estado = STATE_MAP.get(st_key, "Não Especificado")
            return cidade, estado, "Brasil"

        elif len(parts) == 2:  # Ex: São Paulo, Brazil OU Minas Gerais, Brazil
            first = parts[0]
            first_lower = first.lower()
            if first_lower in STATE_MAP:
                return "Não Especificado", STATE_MAP[first_lower], "Brasil"
            elif first_lower in MAIN_CITIES:
                cid, est = MAIN_CITIES[first_lower]
                return cid, est, "Brasil"
            else:
                return first, "Não Especificado", "Brasil"

    title_lower = title_str.lower()

    for city_key, (cid_name, uf_code) in MAIN_CITIES.items():
        if city_key in title_lower:
            return cid_name, uf_code, "Brasil"

    match_uf_isolated = re.search(
        r"[\-\/\|\(\[\s]\s*(AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\b",
        title_str,
        re.IGNORECASE,
    )
    if match_uf_isolated:
        uf_found = match_uf_isolated.group(1).upper()
        return "Não Especificado", uf_found, "Brasil"

    desc_lower = desc_str.lower()

    match_loc = re.search(
        r"(?:localização|localizacao|localizada em|situada em|escritório em|escritorio em)\s*:?\s*([a-zA-ZÀ-ÿ\s]+)(?:-|\/|\,)\s*(AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\b",
        desc_str,
        re.IGNORECASE,
    )
    if match_loc:
        cid_found = match_loc.group(1).strip().title()
        uf_found = match_loc.group(2).upper()
        if len(cid_found) < 30:
            return cid_found, uf_found, "Brasil"

    for city_key, (cid_name, uf_code) in MAIN_CITIES.items():
        if re.search(r"\b" + re.escape(city_key) + r"\b", desc_lower):
            return cid_name, uf_code, "Brasil"

    match_uf_general = re.search(
        r"\b([a-zA-ZÀ-ÿ]{3,20})\s*[\-\/]\s*(AC|AL|AP|AM|BA|CE|DF|ES|GO|MA|MT|MS|MG|PA|PB|PR|PE|PI|RJ|RN|RS|RO|RR|SC|SP|SE|TO)\b",
        desc_str,
    )
    if match_uf_general:
        cid_cand = match_uf_general.group(1).strip().title()
        uf_found = match_uf_general.group(2).upper()
        if cid_cand.lower() not in [
            "analista", "modelo", "trabalho", "regime", "vaga", "nivel", "senior",
            "pleno", "junior", "remoto", "hibrido", "híbrido", "presencial"
        ]:
            return cid_cand, uf_found, "Brasil"

    return "Não Especificado", "Não Especificado", "Brasil"


def enrich_location_cross_imputation(row):
    """Infere o Estado caso a Cidade seja conhecida e o Estado esteja ausente."""
    cidade = str(row["cidade"]).strip()
    estado = str(row["estado"]).strip()
    pais = str(row["pais"]).strip()

    if cidade != "Não Especificado" and estado == "Não Especificado":
        cid_lower = cidade.lower()
        if cid_lower in CITY_TO_STATE_MAP:
            estado = CITY_TO_STATE_MAP[cid_lower]
            
    if estado == "DF" and (cidade == "Não Especificado" or cidade.lower() in ["distrito federal", "df"]):
        cidade = "Brasília"

    return cidade, estado, pais


def extract_skills_tuples(description: str) -> list:
    """Extrai Habilidades e associa à sua Categoria Tecnológica."""
    text = f" {str(description).lower()} "
    found = []
    for skill_key, (skill_name, pattern, category) in SKILLS_TAXONOMY.items():
        if re.search(pattern, text):
            found.append((skill_name, category))
    return found


def main():
    raw_path = "data/raw/vagas_dados_raw.csv"


    print(f"Iniciando transformação'{raw_path}'...")
    df = pd.read_csv(raw_path)

    total_inicial = len(df)
    df = df.dropna(subset=["description"])
    df = df[df["description"].astype(str).str.strip() != ""].copy()
    print(
        f"Vagas sem descrição removidas: {total_inicial - len(df)} (Total restante: {len(df)})"
    )

    # 1. Renomear e Limpar Empresa / Título
    df = df.rename(
        columns={
            "title": "titulo_original",
            "company": "empresa",
            "site": "fonte",
            "job_url": "url",
            "date_posted": "data_publicacao",
            "extracted_at": "data_coleta",
        }
    )
    df["empresa"] = df["empresa"].fillna("Não Especificado").astype(str).str.strip()

    # Tratamento de Datas
    agora_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    agora_data = datetime.now().strftime("%Y-%m-%d")

    if "data_coleta" not in df.columns:
        df["data_coleta"] = agora_str
    else:
        df["data_coleta"] = (
            df["data_coleta"]
            .replace(r"^\s*$", np.nan, regex=True)
            .fillna(agora_str)
        )

    coleta_apenas_data = (
        pd.to_datetime(df["data_coleta"], errors="coerce")
        .dt.strftime("%Y-%m-%d")
        .fillna(agora_data)
    )

    if "data_publicacao" not in df.columns:
        df["data_publicacao"] = coleta_apenas_data
    else:
        df["data_publicacao"] = (
            df["data_publicacao"]
            .replace(r"^\s*$", np.nan, regex=True)
            .fillna(coleta_apenas_data)
        )

    # 2. Limpeza da Descrição
    df["descricao_limpa"] = df["description"].fillna("").astype(str)
    df["descricao_limpa"] = df["descricao_limpa"].apply(
        lambda x: re.sub(r"<[^>]+>", "", x)
    )
    df["descricao_limpa"] = df["descricao_limpa"].apply(
        lambda x: re.sub(r"\s+", " ", x).strip()
    )

    # 3. Mapeamentos Avançados
    print("Padronizando Cargos em PT e isolando Senioridades...")
    df["cargo_padronizado"] = df["titulo_original"].apply(standardize_job_title)
    df["senioridade"] = df.apply(
        lambda r: extract_seniority(r["titulo_original"], r["descricao_limpa"]),
        axis=1,
    )

    print("Extraindo Modalidade, Contratação, Salário e Localização em 3 Camadas...")
    df["modalidade"] = df.apply(
            lambda r: extract_work_mode(r["titulo_original"], r["descricao_limpa"], str(r["location"])),
            axis=1,
        )
    df["tipo_contratacao"] = df["descricao_limpa"].apply(extract_contract_type)
    df["salario"] = df.apply(extract_salary_info, axis=1)

    loc_data = df.apply(extract_location_details, axis=1)
    df["cidade"] = [loc[0] for loc in loc_data]
    df["estado"] = [loc[1] for loc in loc_data]
    df["pais"] = [loc[2] for loc in loc_data]

    loc_enriched = df.apply(enrich_location_cross_imputation, axis=1)
    df["cidade"] = [loc[0] for loc in loc_enriched]
    df["estado"] = [loc[1] for loc in loc_enriched]
    df["pais"] = [loc[2] for loc in loc_enriched]

    # Atribuição de ID único
    df = df.reset_index(drop=True)
    df["vaga_id"] = df.index + 1

    # 4. Mapeamento Dimensional das Skills + Categorias
    print("Extraindo Hard Skills e Mapeando Categorias Tecnológicas...")
    skills_tuples_series = df["descricao_limpa"].apply(extract_skills_tuples)

    skills_expanded = []
    for idx, tuples in enumerate(skills_tuples_series, start=1):
        for skill_name, category in tuples:
            skills_expanded.append(
                {
                    "vaga_id": idx,
                    "skill": skill_name,
                    "categoria_skill": category,
                }
            )

    df_skills = pd.DataFrame(skills_expanded)

    # 5. Seleção e Salvamento
    colunas_fato = [
        "vaga_id",
        "cargo_padronizado",
        "titulo_original",
        "empresa",
        "fonte",
        "senioridade",
        "modalidade",
        "tipo_contratacao",
        "salario",
        "cidade",
        "estado",
        "pais",
        "data_publicacao",
        "data_coleta",
        "url",
        "descricao_limpa",
    ]

    df_fato = df[colunas_fato].copy()

    # Limpeza de quebras de linha para proteger o arquivo CSV final
    string_cols = df_fato.select_dtypes(include=["object", "string"]).columns
    for col in string_cols:
        df_fato[col] = (
            df_fato[col]
            .astype(str)
            .str.replace(r"[\r\n]+", " ", regex=True)
            .str.strip()
        )

    os.makedirs("data/processed", exist_ok=True)
    df_fato.to_csv(
        "data/processed/vagas_dados_clean.csv", index=False, encoding="utf-8-sig"
    )
    df_skills.to_csv(
        "data/processed/vagas_skills.csv", index=False, encoding="utf-8-sig"
    )

    print("Transformação concluída com sucesso!")
    print(f"Total de vagas Tabela Fato: {len(df_fato)}")
    print(
        f"Vagas com Estado Reconhecido: {df_fato['estado'].ne('Não Especificado').sum()} de {len(df_fato)}"
    )

if __name__ == "__main__":
    main()