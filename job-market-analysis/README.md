# Data Market Intelligence

[![Dashboard Interativo](https://img.shields.io/badge/Dashboard_Interativo-Power_BI-F2C811?style=for-the-badge&logo=powerbi)](https://app.powerbi.com/view?r=eyJrIjoiODZmYzBjODUtNjFhOS00MjU3LTg0MmYtZTg3ZTcxY2E4M2RlIiwidCI6IjhhYjc2NWE4LTVkZTAtNDE5NS1iN2ZhLTI4NjlhYzAxYmNjMiJ9)

## Sobre
Este projeto consiste num pipeline de dados (ETL) e num Dashboard interativo desenvolvido para mapear, analisar e monitorizar o mercado de trabalho para profissionais de dados no Brasil. 

O objetivo principal é extrair vagas de plataformas de emprego, limpar os dados utilizando regras de negócio (como a imputação geográfica e a extração de *hard skills* via RegEx) e disponibilizar essas informações numa base de dados relacional otimizada para consumo no Microsoft Power BI.

---

## Dashboard


### 1. Visão Geral do Mercado
*(KPIs principais, evolução de vagas e distribuição de senioridade)*
![Visão Geral do Dashboard](imgs/panorama_geral.png)

### 2. Skills & Tecnologias
*(Tecnologias mais exigidas por categoria e por cargo)*
![Matriz de Tecnologias](imgs/skills.png)

### 3. Cargos e Perfis
*(Mapa de contratações e modelos de trabalho por região)*
![Cargos e Perfis Geográficos](imgs/cargos.png)


---

## Tecnologias
* **Linguagem:** Python 3
* **Extração (*Scraping*):** `jobspy`, `requests` (Integração com API e JSON-LD do LinkedIn)
* **Transformação:** `pandas`, `re` (Expressões Regulares)
* **Armazenamento (Base de Dados):** SQLite (`sqlite3`, `SQLAlchemy`)
* **Visualização:** Microsoft Power BI

---

## Arquitetura do Pipeline (ETL)

O projeto está dividido em três *scripts* principais que executam as etapas de Extração, Transformação e Carga (Load):

### 1. Extração 
* Pesquisa de vagas da área de dados (ex: *Analista de Dados*, *Engenheiro de Dados*, *Cientista de Dados*) no LinkedIn e Indeed.
* Utiliza um filtro de nomenclatura para evitar "falsos positivos".
* Acessa dinamicamente à página oficial da vaga no LinkedIn para resgatar informações de localização (Cidade/Estado) que são frequentemente omitidas nos resultados de pesquisa gerais, utilizando extração via metadados JSON-LD.

### 2. Transformação
* **Limpeza de Texto:** Remoção de *tags* HTML e caracteres inválidos das descrições das vagas.
* **Padronização:** Categorização de Cargos, Senioridade (Estágio, Júnior, Pleno, Sênior, Liderança) e Modalidade de Trabalho (Remoto, Híbrido, Presencial).
* **Imputação Geográfica em 3 Camadas:** Mapeamento inteligente de Cidades e Estados através de pesquisa na API, cruzamento com o Título da Vaga (para encontrar menções como "Híbrido/SP") e varredura na descrição.
* **Extração de *Hard Skills*:** Varredura avançada por RegEx baseada numa taxonomia rigorosa de dezenas de tecnologias divididas em 8 categorias (Linguagens, Cloud, Dataviz, Bases de Dados, ETL, ML/IA, etc.).
* **Modelação:** Separação dos dados num modelo relacional.

### 3. Carga 
* Criação automatizada de uma base de dados SQLite (`job_market.db`).
* Modelação do tipo *Star Schema* (Esquema em Estrela) com a tabela principal `fato_vagas` e a tabela dimensional `dim_vagas_skills` (relacionadas via `vaga_id`).
* Criação de **Índices de Alta Performance (*Indexes*)** em colunas-chave (cargo, estado, senioridade, skill) para garantir que as consultas e os filtros no Power BI sejam ultrarrápidos.

---