import os
import re
import time
from datetime import datetime
import pandas as pd
from jobspy import scrape_jobs
import requests
import json

TARGET_TITLES = [
    #Analista de Dados & BI
    "Analista de Dados",
    "Data Analyst",
    "Analista BI",
    "Business Intelligence Analyst",
    "Analista de Business Intelligence",
    "BI Analyst",
    "Analista de Inteligência de Dados",
    "Data Intelligence Analyst",
    #Performance & Insights
    "Analista de Performance de Dados",
    "Performance Analyst",
    "Analista de Insights",
    "Insights Analyst",
    #Ciência de Dados
    "Cientista de Dados",
    "Data Scientist",
    #Engenharia de Dados
    "Engenheiro de Dados",
    "Data Engineer",
    "Analytics Engineer",
    "Engenheiro de Analytics",
    #Machine Learning & IA
    "Engenheiro de Machine Learning",
    "Machine Learning Engineer",
    "ML Engineer",
    "Engenheiro de IA",
    "AI Engineer",
    #Arquitetura de Dados
    "Arquiteto de Dados",
    "Data Architect",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
}


def is_valid_data_job(title: str) -> bool:
    """Verifica se o título da vaga corresponde estritamente a um dos cargos da lista de dados."""
    title_lower = str(title).lower().strip()

    flexible_terms = [
        "analista de dados",
        "data analyst",
        "analista bi",
        "business intelligence analyst",
        "analista de business intelligence",
        "bi analyst",
        "analista de inteligência de dados",
        "analista de inteligencia de dados",
        "data intelligence analyst",
        "analista de performance de dados",
        "performance analyst",
        "analista de insights",
        "insights analyst",
        "cientista de dados",
        "data scientist",
        "engenheiro de dados",
        "engenheira de dados",
        "data engineer",
        "analytics engineer",
        "engenheiro de analytics",
        "engenheira de analytics",
        "engenheiro de machine learning",
        "engenheira de machine learning",
        "machine learning engineer",
        "ml engineer",
        "engenheiro de ia",
        "engenheira de ia",
        "ai engineer",
        "arquiteto de dados",
        "arquiteta de dados",
        "data architect",
    ]

    for term in flexible_terms:
        if term in title_lower:
            return True

    return False

def fetch_linkedin_location_detail(job_url: str) -> str:
    """Acessa diretamente a página oficial da vaga no LinkedIn para resgatar Cidade e Estado omitidos na busca."""
    try:
        match = re.search(r"(\d{8,12})", str(job_url))
        if not match:
            return None

        job_id = match.group(1)
        api_url = (
            f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{job_id}"
        )
        res = requests.get(api_url, headers=HEADERS, timeout=6)

        if res.status_code == 200:
            text = res.text

            #Tenta pegar pelo cabeçalho HTML da página (topcard)
            match_topcard = re.search(
                r'class="topcard__flavor topcard__flavor--bullet">\s*([^<]+)\s*</span>',
                text,
            )
            if match_topcard:
                loc = match_topcard.group(1).strip()
                if loc and loc.lower() not in ["brasil", "brazil"]:
                    return loc

            #Tenta pegar pelos dados estruturados JSON-LD
            match_json = re.search(
                r'<script type="application/ld\+json">(.*?)</script>',
                text,
                re.DOTALL,
            )
            if match_json:
                data = json.loads(match_json.group(1))
                job_loc = data.get("jobLocation", {})
                if isinstance(job_loc, dict):
                    addr = job_loc.get("address", {})
                    if isinstance(addr, dict):
                        locality = addr.get("addressLocality", "")
                        region = addr.get("addressRegion", "")
                        country = addr.get("addressCountry", "")
                        parts = [
                            p.strip()
                            for p in [locality, region, country]
                            if p and str(p).strip()
                        ]
                        if parts:
                            return ", ".join(parts)
    except Exception:
        pass
    return None


def enrich_missing_locations(df: pd.DataFrame) -> pd.DataFrame:
    """Varre as vagas do LinkedIn sem localização e preenche com os dados da página oficial da vaga."""
    if "location" not in df.columns or "job_url" not in df.columns:
        return df

    #Identifica vagas sem localização ou apenas marcadas genericamente como "Brazil/Brasil"
    mask_missing = (
        df["location"].isna()
        | (df["location"].astype(str).str.strip() == "")
        | (
            df["location"]
            .astype(str)
            .str.lower()
            .isin(["brazil", "brasil", "nan", "none", "null"])
        )
    )

    missing_count = mask_missing.sum()
    if missing_count == 0:
        return df

    enriched_count = 0
    for idx in df[mask_missing].index:
        site = str(df.loc[idx, "site"]).lower()
        url = df.loc[idx, "job_url"]

        if "linkedin" in site and pd.notna(url):
            new_loc = fetch_linkedin_location_detail(url)
            if new_loc:
                df.loc[idx, "location"] = new_loc
                enriched_count += 1
                time.sleep(0.3)  

    print(
        f"  Localização resgatada com sucesso para {enriched_count} de {missing_count} vagas!"
    )
    return df

def fetch_jobspy_jobs(
    search_terms: list, results_per_term: int = 200
) -> pd.DataFrame:
    all_jobs = []
    sites = ["linkedin", "indeed"]

    for i, term in enumerate(search_terms, start=1):
        
        exact_query = f'"{term}"'
        print(
            f"[{i}/{len(search_terms)}] Extraindo para: {exact_query}..."
        )

        try:
            jobs = scrape_jobs(
                site_name=sites,
                search_term=exact_query,
                location="Brazil",
                country_parsed="Brazil",
                results_wanted=results_per_term,
                hours_old=4320,  #180 dias
                linkedin_fetch_description=True,  #Descrição completa
            )

            if not jobs.empty:
                bruto = len(jobs)
                
                jobs_approved = jobs[
                    jobs["title"].apply(is_valid_data_job)
                ].copy()
                aprovados = len(jobs_approved)

                print(
                    f" Brutas: {bruto} | Aprovadas (Exatas de Dados): {aprovados}"
                )

                if not jobs_approved.empty:
                    all_jobs.append(jobs_approved)

        except Exception as e:
            print(f"Aviso para '{term}': {e}")

        time.sleep(1.5) 

    if all_jobs:
        df_combined = pd.concat(all_jobs, ignore_index=True)

        cols = [
            "site",
            "title",
            "company",
            "location",
            "job_type",
            "date_posted",
            "job_url",
            "min_amount",
            "max_amount",
            "currency",
            "interval",
            "description",
        ]

        df_standard = df_combined[
            [c for c in cols if c in df_combined.columns]
        ].copy()
        return df_standard

    return pd.DataFrame()


def main():
    print("Iniciando Extração de Vagas de Dados...")
    print(
        f"Total de termos de busca: {len(TARGET_TITLES)} | Janela: 180 dias\n"
    )

    df_raw = fetch_jobspy_jobs(
        search_terms=TARGET_TITLES, results_per_term=100
    )

    if df_raw.empty:
        print("Nenhuma vaga exata encontrada.")
        return

    print("\nRemovendo duplicatas por URL...")
    df_raw = df_raw.drop_duplicates(subset=["job_url"]).reset_index(drop=True)
    
    df_raw["extracted_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    output_dir = "data/raw"
    os.makedirs(output_dir, exist_ok=True)
    output_filename = os.path.join(output_dir, "vagas_dados_raw.csv")

    df_raw.to_csv(output_filename, index=False, encoding="utf-8-sig")

    valid_desc = 0
    if "description" in df_raw.columns:
        valid_desc = df_raw["description"].dropna().str.strip().ne("").sum()

    print("Extração Concluída!")
    print(f"Total de Vagas Exclusivas da Área de Dados: {len(df_raw)}")
    print(f"Vagas com Descrição Completa: {valid_desc} de {len(df_raw)}")

if __name__ == "__main__":
    main()