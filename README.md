# Dashboard de Análise do Spotify

Este projeto consiste em um dashboard interativo construído em Python para analisar e visualizar o histórico de reprodução pessoal do Spotify. Através do processamento do arquivo JSON fornecido pela plataforma, a aplicação extrai métricas de consumo e apresenta o comportamento do usuário em gráficos dinâmicos e elegantes.

---

## Recursos e Funcionalidades

O dashboard está dividido em três seções principais de análise:

* **Métricas Gerais:** Apresenta o consolidado de horas totais ouvidas, quantidade de artistas únicos e número total de músicas distintas reproduzidas no período.
* **Rankings de Consumo:** Exibe gráficos de barras horizontais com os 10 artistas mais escutados e as 10 músicas mais reproduzidas.
* **Análise Temporal:** * Acompanhamento mensal em um gráfico de linhas, mostrando a evolução das horas dedicadas à música mês a mês.
* Mapeamento de hábitos diários através de um gráfico de área, que ilustra o volume de execuções agrupado pelas horas do dia.



---

## Tecnologias Utilizadas

* **Python:** Linguagem principal do projeto.
* **Pandas:** Manipulação, limpeza e agregação dos dados contidos no formato JSON.
* **Streamlit:** Criação da interface web interativa e estruturação do layout em colunas.
* **Plotly Express:** Geração de visualizações de dados avançadas, responsivas e com identidade visual customizada.

---

## Pré-requisitos

Para rodar este projeto na sua máquina, você precisará de:

1. O Python instalado no seu sistema.
2. O arquivo de histórico de dados gerado pelo Spotify (geralmente nomeado como `StreamingHistory_music_0.json`).
3. As bibliotecas dependentes instaladas no seu ambiente virtual. Você pode instalá-las via terminal utilizando o gerenciador de pacotes do Python.

---

## Configuração

Antes de executar a aplicação, é necessário configurar o caminho do arquivo de dados.

Abra o arquivo principal do projeto no seu editor de texto e localize a variável responsável pela leitura do JSON. Substitua o diretório apontado ali pelo caminho exato de onde o seu arquivo exportado do Spotify está salvo no seu computador.

---

## Como Executar

Após configurar o caminho do arquivo e garantir que todas as bibliotecas estão instaladas, abra o terminal no diretório do projeto e inicie a aplicação do Streamlit. Uma aba será aberta automaticamente no seu navegador padrão exibindo o dashboard completo. Caso não abra automaticamente, o terminal fornecerá o endereço local (geralmente `localhost:8501`) para ser acessado manualmente.