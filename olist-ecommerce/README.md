# 📦 Olist E-Commerce Intelligence

> *"Como transformar mais de 100 mil compras online em decisões estratégicas de crescimento, eficiência logística e retenção de clientes?"*

---

## Desafio 

A **Olist** opera como um grande ecossistema de marketplace no Brasil, conectando pequenos e médios comerciantes (*sellers*) a grandes e-commerces. Gerenciar essa operação envolve equilibrar **três pontas críticas**:

1. **A Experiência do Cliente:** Garantir entregas rápidas e preços competitivos de frete.
2. **A Saúde dos Vendedores:** Identificar parceiros estratégicos e combater gargalos de despacho.
3. **A Sustentabilidade Financeira:** Acompanhar o crescimento de vendas mês a mês (MoM) e a retenção da base.

Sem uma visão unificada, gargalos invisíveis de logística estavam afetando a avaliação de satisfação da plataforma, enquanto a receita dependia fortemente de poucas regiões.



##  Visão Geral do Dashboard

###  Visão Executiva
*Monitore vendas, faturamento, inteligência temporal e indicadores gerais da operação.*

![Visão Executiva](./img/aba_principal.png)

---

### Análise Financeira
*Visão detalhada de receita, métricas MoM e meios de pagamento.*

![Financeiro](./img/aba_financeiro.png)

---

### Logística (SLA) & Pedidos
*Acompanhe o tempo médio de entrega, estimativas de prazo e taxa de atraso.*

![Logística e Pedidos](./img/aba_pedidos.png)

---

### Análise de Clientes & Comportamento
*Acompanhe a receita por cliente, taxa de recompra e distribuição geográfica.*

![Análise de Clientes](./img/aba_clientes.png)

---

### Performance de Vendedores (Sellers)
*Identifique parceiros estratégicos, acompanhe o faturamento médio e monitore o tempo de despacho.*

![Performance de Vendedores](./img/aba_vendedores.png)

---

## 💡 Principais Descobertas & Insights de Negócio

| Frente Analítica | Achado Estratégico | Impacto no Negócio |
| :--- | :--- | :--- |
| **Gargalo de Entrega vs Nota** | Quanto menor o tempo de entrega, maior a nota de avaliação do cliente. | O atraso na entrega é o principal vetor de degradação da satisfação na plataforma. |
| **Concentração Geográfica** | O estado de **São Paulo (SP)** concentra cerca de **40% da receita total** da plataforma. | Oportunidade para criação de hubs logísticos estratégicos nas regiões Sul e Nordeste. |
| **Meios de Pagamento** | **Cartão de Crédito** lidera o volume de pedidos, seguido por **Boleto Bancário**. | Foco em otimização de checkout e parcerias com adquirentes para aumentar a conversão. |

---

## Arquitetura de Dados & Modelagem

O projeto foi construído utilizando o modelo **Star Schema (Esquema Estrela)** para garantir alta performance de processamento e relacionamentos limpos sem dependência circular.

![Modelo de Dados](./img/schema.png)

---

## Destaques de DAX

O projeto conta com mais de 50 medidas calculadas em DAX cobrindo Inteligência Temporal, Cálculos de SLA e Rótulos Dinâmicos. 

*(Todas as fórmulas organizadas podem ser consultadas no arquivo [`/dax/medidas.dax`](./dax/medidas.dax)).*

---


