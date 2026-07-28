# Data Market Intelligence

[![Dashboard Interativo](https://img.shields.io/badge/Dashboard_Interativo-Power_BI-F2C811?style=for-the-badge&logo=powerbi)](https://app.powerbi.com/view?r=eyJrIjoiODZmYzBjODUtNjFhOS00MjU3LTg0MmYtZTg3ZTcxY2E4M2RlIiwidCI6IjhhYjc2NWE4LTVkZTAtNDE5NS1iN2ZhLTI4NjlhYzAxYmNjMiJ9)

## Sobre
Este projeto consiste num pipeline de dados (ETL) e num Dashboard interativo desenvolvido para mapear, analisar e monitorizar o mercado de trabalho para profissionais de dados no Brasil. 

O objetivo principal é extrair vagas de plataformas de emprego, limpar os dados utilizando regras de negócio e disponibilizar essas informações numa base de dados relacional otimizada para consumo no Microsoft Power BI.

---

## Dashboard

### 1. Visão Geral do Mercado
*(KPIs principais, evolução de vagas e distribuição de senioridade)*
![Visão Geral do Dashboard](imgs/panorama_geral.png)

### 2. Skills & Tecnologias
*(Tecnologias mais exigidas por categoria e por cargo)*
![Matriz de Tecnologias](imgs/skills.png)

### 3. Cargos e Perfis
*(Mapa de contratações e modelos de trabalho)*
![Cargos e Perfis Geográficos](imgs/cargos.png)

---

## Estratégias e Regras de Negócio Implementadas

Para garantir que o Dashboard fornecesse *insights* reais e acionáveis, foi necessário aplicar uma camada de regras de negócio durante o ETL:

### 2. Taxonomia de Skills (Hard Skills)
As tecnologias não foram apenas extraídas, mas mapeadas num dicionário (`SKILLS_TAXONOMY`) contendo dezenas de ferramentas e classificadas em **8 categorias lógicas**. Permitindo análises como "Qual é a ferramenta de BI mais pedida para Cientistas de Dados?". 

As ferramentas incluem:

| Categoria | Ferramentas e Tecnologias |
| :--- | :--- |
|  **Linguagens de Programação** | Python, SQL, R, JavaScript, TypeScript, C#, C++, C, Java, Scala, Go/Golang, Julia, Rust, SAS |
|  **Visualização & BI** | Power BI, Tableau, Excel, Looker, Qlik/QlikSense, Metabase, MicroStrategy, Grafana, Superset, QuickSight |
|  **Cloud Computing & Warehouses** | AWS, Azure, GCP, Snowflake, Databricks, BigQuery, Redshift, Azure Synapse |
|  **Engenharia de Dados & ETL** | Spark/PySpark, Airflow, dbt, Pipeline ETL/ELT, Kafka, Hadoop/Hive, APIs REST/RESTful, FastAPI/Flask, Talend, Pentaho, SSIS, AWS Glue, Apache NiFi, Prefect/Dagster |
|  **Bancos de Dados** | PostgreSQL, MySQL, Oracle, SQL Server, MongoDB/NoSQL, Redis, Cassandra, DynamoDB, Elasticsearch, SQLite, MariaDB |
|  **Bibliotecas de Dados** | Pandas, NumPy, Polars, DuckDB, SciPy |
|  **Machine Learning & IA** | Machine Learning clássico, Deep Learning, IA Generativa/LLM, PyTorch, TensorFlow, Estatística, Scikit-Learn, XGBoost, LightGBM, LangChain, MLflow |
|  **DevOps & Infraestrutura** | Docker, Kubernetes, Git/GitHub, CI/CD, Linux, Terraform, Bash/Shell Script |

### 3. Extração Inteligente de Senioridade e Modalidade
* **Padronização de Cargos:** Vagas com títulos muito específicos, em inglês ou com variações foram unificadas através de um algoritmo de classificação. Foram criados os seguintes "Cargos-Chave" principais, facilitando o agrupamento analítico:
  *  Analista de Dados
  *  Analista de BI
  *  Analista de Performance / Insights
  *  Analista de Inteligência de Dados
  *  Cientista de Dados
  *  Engenheiro de Dados
  *  Engenheiro de Analytics
  *  Engenheiro de Machine Learning / IA
  *  Arquiteto de Dados
  *  *Outros (Engenharia / TI)* - Categoria de fallback.
* **Extração Inteligente de Senioridade e Modalidade:** Em vez de depender apenas de campos estruturados das plataformas, o script analisa o texto completo da descrição da vaga e do título em busca de palavras-chave (ex: "remoto", "home office", "jr", "especialista") para inferir a modalidade (Presencial/Híbrido/Remoto) e o nível da vaga.
* **Extração de Salários com RegEx:** Como muitas vagas não possuem o campo de salário preenchido oficialmente, foi implementada uma busca via Expressões Regulares (`RegEx`) para encontrar menções a faixas salariais no corpo do texto (ex: "R$ 5.000 a R$ 7.000"), aplicando filtros para excluir falsos positivos como benefícios (VR, VA).

---

## Tecnologias
* **Linguagem:** Python 3
* **Extração (*Scraping*):** `jobspy`, `requests` (Integração com API e JSON-LD do LinkedIn)
* **Transformação:** `pandas`, `re`, `numpy`
* **Armazenamento (Base de Dados):** SQLite (`sqlite3`, `SQLAlchemy`)
* **Visualização:** Microsoft Power BI

---

## Arquitetura do Pipeline (ETL)

O projeto está dividido em três *scripts* principais que executam as etapas de Extração, Transformação e Carga (Load):

### 1. Extração (`extractor.py`)
* Pesquisa de vagas da área de dados no LinkedIn e Indeed.
* Utiliza um filtro de nomenclatura estrito para evitar "falsos positivos" (vagas fora do escopo de dados).
* Acessa dinamicamente à página oficial da vaga no LinkedIn para resgatar informações de localização (Cidade/Estado) que são frequentemente omitidas nos resultados de pesquisa gerais, utilizando extração via metadados JSON-LD.

### 2. Transformação (`transform.py`)
* **Limpeza de Texto:** Remoção de *tags* HTML, caracteres inválidos e normalização de espaços nas descrições das vagas.
* **Padronização:** Aplicação das regras de negócio para categorização de Cargos, Senioridade e Modalidade de Trabalho.
* **Imputação Geográfica em 3 Camadas:** Mapeamento inteligente de Cidades e Estados através de: 1. Pesquisa na API estruturada; 2. Cruzamento com o Título da Vaga; 3. Varredura na descrição, complementado por um mapeamento cruzado (inferindo estado pela cidade).
* **Extração de *Hard Skills*:** Varredura avançada utilizando um dicionário rigoroso (`SKILLS_TAXONOMY`) mapeando mais de 50 tecnologias específicas.
* **Modelação:** Separação dos dados tratados num modelo relacional (arquivos CSV limpos).

### 3. Carga (`load_sql.py`)
* Criação automatizada de uma base de dados SQLite (`job_market.db`).
* Modelação do tipo *Star Schema* (Esquema em Estrela) com a tabela principal de fatos (`fato_vagas`) e a tabela dimensional (`dim_vagas_skills`), interligadas via `vaga_id`.
* Criação de **Índices de Alta Performance (*Indexes*)** nas tabelas SQL em colunas-chave (cargo, estado, senioridade, skill) para garantir que as consultas analíticas e o carregamento para o Power BI sejam ultrarrápidos e eficientes.