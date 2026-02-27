# 🎬 AI Reels Copywriter Agent

Um agente inteligente para criação de roteiros de **Instagram Reels**, modelando criadores de conteúdo reais a partir de transcrições.

Este projeto combina:

- 🔎 Pesquisa automática na web  
- 🧠 Modelagem de estilo baseada em transcrições reais  
- ✍️ Geração de hooks altamente dopaminérgicos  
- 🎯 Escrita fiel ao tom e estrutura do creator escolhido  

---

# 🚀 Visão Geral

O sistema cria um **Copywriter AI especializado em Reels**, que:

1. Pesquisa profundamente um tema.
2. Gera um relatório estratégico com fatos curiosos e argumentos fortes.
3. Permite escolher um creator da base.
4. Analisa os roteiros reais desse creator.
5. Sugere **10 hooks altamente fiéis ao estilo original**.
6. Escreve um Reel completo (150–250 palavras) imitando:
   - Estrutura de frases
   - Tom de voz
   - Vocabulário
   - Ritmo narrativo

---

# 🧠 Arquitetura do Projeto

## 📄 `prompts/copywriter.md`

Prompt estruturado que define:

- O papel do agente
- O fluxo obrigatório de criação
- O processo de pesquisa
- O formato do relatório
- As regras de escrita
- A obrigatoriedade de escrever hooks e reels em inglês

---

## 🛠 `reels_tools.py`

Ferramentas auxiliares para manipulação das transcrições.

### `list_creators()`

Lista todos os creators disponíveis no arquivo `transcricoes.json`.

### `get_creator_transcripts(creator)`

Retorna todas as transcrições de um creator específico formatadas em Markdown.

Essas transcrições são usadas para modelar o estilo de escrita.

---

## 🤖 `agentos.py`

Cria o agente utilizando:

- `Gemini (gemini-2.0-flash-001)` como modelo principal
- `TavilyTools` para pesquisa na web
- Banco SQLite para memória
- Histórico contextual (últimas 10 interações)

O agente é iniciado via:

```bash
python agentos.py


## Passo 3 — Fluxo dentro do agente

Quando solicitar um Reel:

1. O agente fará uma pesquisa profunda.
2. Entregará um relatório com referências.
3. Perguntará qual creator modelar.
4. Sugerirá 10 hooks.
5. Após escolha do hook, escreverá o Reel completo.

---

# 🧬 Estratégia de Criação de Reels

O sistema segue este princípio:

> Reels bons não informam.  
> Eles provocam curiosidade.

Cada roteiro é baseado em:

- Curiosidades inesperadas  
- Dados verificáveis  
- Quebra de padrão  
- Objeções e limitações  
- Gatilhos dopaminérgicos  

---

# 📊 Estrutura do Relatório de Pesquisa

O relatório sempre contém:

- Explicação geral do tema  
- Fatos curiosos  
- Dados verificáveis  
- Problemas e objeções  
- Links de referência  
- Formatação em Markdown  

---

# 🎯 Diferencial do Projeto

Não é apenas geração de texto.

É:

- Modelagem comportamental  
- Engenharia de hooks  
- Análise de ritmo narrativo  
- Imitação de estrutura sintática  
- Construção estratégica de retenção  

---

# 🧩 Próximos Passos (Sugestões)

- Interface Web  
- Upload automático de vídeos  
- Banco vetorial para estilo  
- Métrica estimada de retenção  
- Sistema de avaliação de hooks  

---

# ⚠️ Observações Técnicas

- O sistema depende de APIs externas.  
- Transcrições longas podem aumentar custo.  
- Certifique-se de que os vídeos tenham áudio limpo.  
- O banco SQLite é criado automaticamente em `tmp/`.  