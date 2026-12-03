# Projeto Integrador 4 - LLM - Análise de Criminalidade

> **Aviso de versões (C2 x C3):** Este repositório contém a versão anterior do projeto (**Entrega C2**), baseada em **Streamlit** e integração com **LLM via N8N**, na raiz do repositório. Para o **MVP da C3** (**Rota Segura** — API em FastAPI, interface em Next.js/export estático e integração com LLM via Groq), acesse as pastas [`final-project/`](./final-project/) e [`frontend-next/`](./frontend-next/) e consulte seus respectivos `README.md` ([`final-project/README.md`](./final-project/README.md) e [`frontend-next/README.md`](./frontend-next/README.md)).

Sistema desenvolvido para a disciplina de **Projeto Integrador IV**, no qual os dados de criminalidade pública brasileira são processados através de um pipeline ETL, armazenados em um banco de dados relacional PostgreSQL, disponibilizados em um dashboard interativo e integrados a um LLM para análises e recomendações personalizadas de segurança.

---

## 👥 Grupo
- Estevão Matos de Souza
- Gabriel Ferreira Paulo
- João Pereira Paes Henriques
- Lorena Moreira de Nadai
- Pedro de Oliveira Guimarães
- Thaís Peroni Custodio Lino

**Tema:** Análise de Criminalidade  
**Disciplina:** Projeto Integrador IV (2026/2) — FAESA  
**Professor Responsável:** Howard Cruz Roatti

---

## 📊 Análise de Impacto Social e IA Responsável (Entrega C3)

Dando continuidade ao escopo e aos indicadores definidos na **C1**, o **Rota Segura** busca democratizar o acesso a estatísticas públicas de segurança, transformando dados históricos em orientações contextualizadas para deslocamentos e apoiando a leitura de indicadores por cidadãos, viajantes e gestores.

- **Comunidade impactada:** Cidadãos, moradores, viajantes e turistas em deslocamento, além de gestores de segurança pública e ONGs que consultam indicadores regionais.
- **Indicadores acompanhados:** Volume e cobertura dos dados históricos consultáveis, desempenho/latência com cache, qualidade e fidelidade das respostas nos *evals* da IA e disponibilidade contínua via *fallback* baseado nos dados oficiais.
- **IA Responsável (LGPD, Segurança, Ética e Custo):** Uso de dados públicos agregados sem identificação pessoal, validação de entradas e sanitização de saída, atenção a vieses e caráter orientativo das recomendações, além de uso de cache e camada gratuita para sustentabilidade e baixo custo.

📄 **Documento completo:** Consulte a análise detalhada em [`docs/analise_impacto.md`](./docs/analise_impacto.md).

---

## 🔗 URL Pública do Deploy (Entrega C3)

O deploy do MVP do projeto foi realizando utilizando do Vercel:

https://projeto-integrador-rota-segura.vercel.app

---

## 🎬 Vídeo do Protótipo (Entrega C2)

Vídeo publicado no YouTube com a apresentação do protótipo da aplicação, demonstrando a viabilidade técnica da solução:

https://youtu.be/oeBOw0o7HhY

---

## 🎬 Vídeo do MVP (Entrega C3)

Vídeo publicado no YouTube com a apresentação do MVP do sistema, chamado Rota Segura, demonstrando o sistema em funcionamento:

https://youtu.be/taxAnhlzsW8

---

## 📁 Estrutura de Pastas e Arquivos

```text
projeto_integrador_4_llm_analise_de_criminalidade/
├── database/                                                       # [Versão C2] Módulos de conexão e modelo PostgreSQL
│   ├── main.py                                                     # Script para validação isolada de conexão e payloads
│   ├── models.py                                                   # Configuração SQLAlchemy, criação de tabelas e índices
│   └── queries.py                                                  # Consultas analíticas reutilizáveis em SQL
├── docs/                                                           # Documentos PDF e Markdown exigidos no edital
│   ├── Analise_de_criminalidade_Projeto_Integrador_4_Relatorio.pdf # [C1] Relatório entregue na C1
│   └── analise_impacto.md                                          # [MVP C3 - Rota Segura] Análise de Impacto da C3  
├── etl/                                                            # [Versão C2] Pipeline de Extração, Transformação e Carga (ETL)
│   ├── carregamento.py                                             # Carga otimizada via COPY para PostgreSQL
│   ├── extracao_dados.py                                           # Download dos arquivos fonte (SINESP)
│   ├── orquestrador_etl.py                                         # Orquestrador do pipeline de dados
│   └── transformacao_dados.py                                      # Tratamento e padronização dos dados brutos
├── evals/                                                          # [Versão C2] Avaliações do sistema
│   ├── avaliacao_ia.py                                             # Código com a avaliação manual da resposta da IA
│   └── resultado_avaliacao.md                                      # Relatório e as limitações identificadas nos testes e avaliação atual
├── final-project/                                                  # [MVP C3 - Rota Segura] Backend FastAPI + UI estática publicada (ver README.md)
├── frontend-next/                                                  # [MVP C3 - Rota Segura] Interface em desenvolvimento Next.js (ver README.md)
├── services/                                                       # [Versão C2] Serviços de integração externa
│   └── n8n_client.py                                               # Cliente de comunicação Webhook com o fluxo LLM do N8N
├── tests/                                                          # [Versão C2] Testes do sistema
│   └── test_n8n_client.py                                          # Código com os testes do sistema para rodar no terminal
├── views/                                                          # [Versão C2] Módulos das abas de visualização do Streamlit
│   ├── aba_geral.py                                                # 1. Análises Gerais de Crimes
│   ├── aba_genero.py                                               # 2. Vítimas por Gênero
│   ├── aba_armas.py                                                # 3. Armas Apreendidas
│   ├── aba_agentes.py                                              # 4. Morte de Agentes do Estado
│   ├── aba_drogas.py                                               # 5. Drogas Apreendidas
│   └── aba_analise_ia.py                                           # 6. Análise com Inteligência Artificial (LLM)
├── .env                                                            # Variáveis de ambiente (conexão do banco e URL do N8N)
├── app.py                                                          # [Versão C2] Aplicação principal e entrada do Streamlit
├── requirements.txt                                                # [Versão C2] Dependências e bibliotecas Python do projeto
└── README.md                                                       # Documentação técnica do projeto
```

---

## 🚀 Como Executar o Projeto Localmente

## MVP da C3 — Rota Segura (`final-project/` e `frontend-next/`)
Para rodar o sistema atual do MVP da C3:
- **Backend + UI publicada (FastAPI em processo único):** siga as instruções em final-project/README.md (python run.py na pasta final-project/).
- **Desenvolvimento da interface (Next.js):** siga as instruções em frontend-next/README.md.

## Versão Anterior — Entrega C2 (Streamlit + N8N)
### Pré-requisitos
- **Python 3.10+** instalado
- **Docker** e **Docker Compose** (opcional, para subir o PostgreSQL em container)

---

### 1. Clonar o Repositório e Instalar Dependências

No terminal da máquina local, execute:

```bash
pip install -r requirements.txt
```

---

### 2. Configurar o Banco de Dados PostgreSQL

#### Opção A: Subir via docker para rodar localmente (Recomendado)
Para criar e iniciar uma instância do PostgreSQL via Docker

##### 2.1 Criar o Postgres no docker
```bash
docker run --name postgres-pic4 -e POSTGRES_PASSWORD=suasenha -p 5432:5432 -d postgres:15
```

##### 2.2 Configuração da Variável de Ambiente (`.env`)
Crie um arquivo chamado `.env` na raiz do projeto com a URL de conexão do PostgreSQL:

```env
DATABASE_URL=postgresql://postgres:suasenha@localhost:5432/postgres
```

##### 2.3 Executar o Pipeline ETL
Para baixar, tratar e carregar a base de dados histórica para o banco de dados PostgreSQL, execute:

```bash
python -m etl.orquestrador_etl
```

> **Nota:** O script criará a tabela `ocorrencias_criminalidade`, baixará as bases e criará os índices de busca otimizados no PostgreSQL.

#### Opção B: Configuração da Variável de Ambiente (`.env`) para rodar com a nuvem
Crie um arquivo chamado `.env` na raiz do projeto com a URL de conexão do PostgreSQL

---

### 3. Iniciar o Dashboard Interativo (Streamlit)

Após o término da execução do ETL, inicie o aplicativo web:

```bash
streamlit run app.py
```

O dashboard abrirá automaticamente no navegador no endereço `http://localhost:8501`.

---

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.10+
- **Interface Web:** Streamlit
- **Integração LLM / IA:** N8N Webhook & Agentic Workflow
- **Visualização de Dados:** Plotly Express / Plotly Graph Objects
- **Banco de Dados:** PostgreSQL & SQLAlchemy
- **Machine Learning & Regressão:** Scikit-Learn, XGBoost, Random Forest
- **Processamento de Dados:** Pandas & NumPy


## 🧪 Testes Unitários e Avaliação da IA

> **Entrega C3 (MVP — Rota Segura):** Os testes e *evals* da C3 encontram-se em [`final-project/tests`](./final-project/tests). A explicação de como executá-los e os resultados obtidos estão documentados em [`final-project/README.md`](./final-project/README.md).

### Versão Anterior — Entrega C2 (Streamlit + N8N)

### Como executar os testes unitários

**1.** Abra o projeto no VS Code e abra um terminal na pasta principal do repositório.

**2.** Instale o pytest, caso ainda não esteja instalado:

```bash
python -m pip install pytest==8.3.5
```

**3.** Execute os três testes unitários:

```bash
python -m pytest tests/test_n8n_client.py -v
```

O pytest executará automaticamente os seguintes testes:

- `test_uf_obrigatoria`: verifica se uma UF vazia gera erro.
- `test_municipio_obrigatorio`: verifica se um município vazio gera erro.
- `test_resposta_sucesso_n8n`: simula uma resposta válida do n8n e verifica se ela é retornada corretamente.

**Resultado esperado:** `3 passed`.

Os testes utilizam simulação da requisição HTTP, portanto não precisam que o servidor n8n esteja disponível.

### Como executar a avaliação manual da IA

**1.** No terminal, estando na pasta principal do projeto, execute:

```bash
python evals/avaliacao_ia.py
```

**2.** O programa exibirá a mensagem:

```text
Cole aqui a resposta da IA:
```

Cole uma resposta textual gerada pela IA e pressione **Enter**. A resposta deve estar em uma única linha para esse script.

**3.** O programa exibirá quatro critérios, um de cada vez:

- **Transporte:** a resposta considera os cuidados relacionados ao meio de transporte?
- **Acompanhantes:** a resposta oferece recomendações adequadas para os acompanhantes?
- **Período:** a resposta considera o horário da viagem?
- **Objetivo:** a resposta apresenta orientações relacionadas ao objetivo da viagem?

**4.** Para cada critério, digite uma nota e pressione **Enter**:

| Nota | Significado |
|---|---|
| `0` | Não atendeu ao critério |
| `1` | Atendeu parcialmente |
| `2` | Atendeu ao critério |

**5.** Após as quatro notas, o programa mostrará a pontuação total, de **0 a 8 pontos**.

**Exemplo de avaliação realizada na C2:**

| Critério | Nota |
|---|---:|
| Transporte | 2 |
| Acompanhantes | 1 |
| Período | 2 |
| Objetivo | 1 |
| **Total** | **6/8 (75%)** |

**Observações importantes:**

- A avaliação é **manual**: o script não chama o n8n nem gera uma resposta automaticamente.
- A pontuação depende da análise da pessoa que está avaliando.
- O resultado de 6/8 foi obtido com um trecho resumido de uma resposta real da IA, não com a resposta completa.
- O arquivo `evals/resultado_avaliacao.md` contém o relatório e as limitações identificadas.
