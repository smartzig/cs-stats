# 🎮 CS 1.6 Stats Dashboard - LAN dos Cotocos

Sistema de estatísticas para a liga de CS 1.6 "LAN dos Cotocos @mansoes".

## 📁 Estrutura do Projeto

```
cs_stats/
├── app.py                    # Dashboard Streamlit
├── process_manual_data.py    # Processador de dados
├── data/
│   └── matches_manual.json   # Banco de dados das partidas
├── extracted_data.json       # Dados processados (gerado)
└── requirements.txt          # Dependências Python

files/
├── to_process/              # ⬅️ COLOQUE NOVAS IMAGENS AQUI
└── processed/               # Imagens já processadas
```

---

## 🚀 Instalação (Primeira Vez)

```bash
# 1. Clonar o repositório
git clone https://github.com/smartzig/cs-stats.git
cd cs-stats

# 2. Instalar dependências
cd cs_stats
pip install -r requirements.txt

# 3. Gerar dados para o dashboard
python process_manual_data.py

# 4. Abrir o dashboard
streamlit run app.py --server.headless true
```

Depois abrir no navegador: **http://localhost:8501**

---

## 🔀 Contribuindo (Git Workflow)

> ⚠️ **NUNCA faça commits diretamente na branch `main`!**

### Criar uma branch para suas alterações:
```bash
# 1. Certifique-se de estar na main atualizada
git checkout main
git pull

# 2. Crie uma nova branch
git checkout -b week5-data       # Para adicionar semana 5
git checkout -b fix/player-name  # Para corrigir dados
git checkout -b feature/xyz      # Para novas funcionalidades

# 3. Faça suas alterações...

# 4. Commit e push
git add -A
git commit -m "Descrição das alterações"
git push -u origin nome-da-branch

# 5. Abra um Pull Request no GitHub
```

### Convenções de nomes de branch:
- `weekX-data` - Adicionar dados de uma nova semana
- `fix/*` - Correções de dados ou bugs
- `feature/*` - Novas funcionalidades

---

# 🤖 PROMPTS PARA O AI ASSISTANT

Copie e cole estes prompts para realizar as tarefas:

---

## 📷 PROCESSAR NOVA SEMANA

> Coloque as imagens dos novos mapas em `files/to_process/` antes de usar este prompt.
> Formato do nome: `WeekX-YYYY-MM-DD-mapname.jpg` (ex: `Week5-2026-02-05-de_dust2.jpg`)

```
Processar nova semana de CS 1.6:
1. Olhe as imagens em files/to_process/
2. Para cada imagem, extraia: mapa, jogadores, kills, deaths, time (T/CT)
3. Me mostre os dados encontrados em formato de tabela
4. Me pergunte se os nomes estão corretos antes de salvar
5. Após minha confirmação, adicione ao data/matches_manual.json
6. Execute process_manual_data.py para atualizar o dashboard
7. Mova as imagens para files/processed/
```

---

## 👤 CADASTRAR NOVO JOGADOR

```
Cadastrar novo jogador na liga CS 1.6:
- Nome: [NOME DO JOGADOR]

Adicione este jogador nas próximas extrações de imagens.
```

---

## 🔍 VERIFICAR NOMES DE JOGADORES

> Use quando houver dúvida sobre nicks nas imagens.

```
Verificar jogadores na imagem:
1. Analise a imagem [NOME_DA_IMAGEM]
2. Liste todos os nicks encontrados
3. Compare com a lista de jogadores conhecidos:
   - ARTHURGUARANI, babul, crets, Ecko, eterno
   - filho do edson e hudson, kamikaze, Netinho, NILLo
   - RAGNAR, RUFUS, sid, tomate, vaneide
   - Vegeta, Vanlenda, vantralha
4. Me pergunte sobre nicks desconhecidos
```

---

## 🌐 ABRIR APLICAÇÃO WEB

```
Abrir o dashboard de CS 1.6 no navegador:
1. Execute: cd cs_stats && streamlit run app.py --server.headless true
2. Abra http://localhost:8501 no navegador
```

---

## 📊 VER ESTATÍSTICAS ATUAIS

```
Mostrar resumo das estatísticas atuais da liga CS 1.6:
- Top 5 jogadores por kills
- Top 5 por K/D ratio
- Mapas mais jogados
- Total de partidas e semanas
```

---

## 🔧 CORRIGIR DADOS

> Use quando encontrar erros nos dados.

```
Corrigir dados da partida:
- Semana: [X]
- Mapa: [de_xxx]
- Correção: [descreva o erro e o valor correto]

Após corrigir, execute process_manual_data.py para atualizar o dashboard.
```

---

## 🔄 ATUALIZAR APÓS PULL

> Use quando baixar atualizações do repositório.

```
Atualizar dashboard após git pull:
1. Execute: cd cs_stats && python process_manual_data.py
2. Reinicie o streamlit se estiver rodando
```

---

# 📋 Lista de Jogadores Conhecidos

| Nome | Observações |
|------|-------------|
| ARTHURGUARANI | Entrou na Week 4 |
| babul | Jogador regular |
| crets | Alto K/D |
| Ecko | Jogador regular |
| eterno | Jogador regular |
| filho do edson e hudson | Nome longo |
| kamikaze | Jogador regular |
| Netinho | Jogador regular |
| NILLo | Jogador regular |
| RAGNAR | Poucas partidas |
| RUFUS | Jogador regular |
| sid | Alto número de partidas |
| tomate | Entrou na Week 4 |
| vaneide | Entrou na Week 4 |
| Vegeta | Jogador regular |
| Vanlenda | Poucas partidas |
| vantralha | Entrou na Week 3 |

---

## 📈 Histórico de Semanas

- **Week 1** (2026-01-08): de_cache, de_dust2, de_nuke
- **Week 2** (2026-01-15): de_inferno, de_mirage, de_nuke, de_vertigo
- **Week 3** (2026-01-22): de_dust2, de_inferno, de_overpass
- **Week 4** (2026-01-29): de_cache, de_mirage, de_nuke, de_vertigo
