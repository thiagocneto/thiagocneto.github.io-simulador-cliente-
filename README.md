# Simulador Cliente — versão de teste (dados fictícios)

Simulador de **SIT alvo → sell in, estoque e SIT** por cliente × SKU, no estilo de um painel de BI.

> ⚠️ **Todos os dados deste repositório são fictícios**: nomes de clientes, marcas, produtos e valores foram gerados aleatoriamente apenas para teste e demonstração. Nenhum dado real de empresa está nesta versão.

## Como usar
- Abra o link do GitHub Pages deste repositório.
- Passo **1. Sell Out Invoice**: ajuste e salve o sell out (opcional).
- Passo **2. Simulação por SIT**: informe o SIT alvo (dias) e aplique; o sell in é recalculado priorizando clientes/SKUs acima de 45 dias.
- Passo **3. Simulação Sell In Invoice**: ajuste o sell in diretamente e veja o efeito no estoque e no SIT.
- O seletor **Instruções** explica cada passo.

## Arquivos
- `index.html` — o simulador (HTML, CSS e JavaScript em um arquivo).
- `data.json` — base fictícia (1 cenário, 12 meses).
