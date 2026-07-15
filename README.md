# 🐍 Python Mini Challenges

Uma coleção de pequenos desafios práticos para aprender e evoluir em Python por meio da prática.

Este repositório reúne exercícios curtos, projetos simples e experimentos desenvolvidos durante meus estudos. A proposta é transformar cada novo conceito aprendido em um desafio funcional, documentado e fácil de executar.

Os desafios abordam desde fundamentos da linguagem até temas relacionados a automação, APIs, inteligência artificial, processamento de dados e engenharia de IA.

---

## 🎯 Objetivo do projeto

O objetivo deste repositório é registrar minha evolução em Python enquanto construo soluções práticas para problemas reais.

Cada desafio foi criado para reforçar um ou mais conceitos, como:

* Variáveis e tipos de dados
* Funções
* Condicionais e loops
* Listas, dicionários e conjuntos
* Manipulação de strings
* Leitura e escrita de arquivos
* Tratamento de erros
* Programação orientada a objetos
* Consumo de APIs
* Automação de tarefas
* Processamento de dados
* Inteligência artificial
* Modelos de linguagem
* Engenharia de prompts
* Contagem e gerenciamento de tokens

---

## 🗂️ Estrutura do repositório

Cada desafio possui sua própria pasta com o código, as instruções e, quando necessário, as dependências específicas.

```text
python-mini-challenges/
│
├── challenges/
│   ├── 01-token-explorer/
│   │   ├── README.md
│   │   ├── solution.py
│   │   └── requirements.txt
│   │
│   ├── 02-next-challenge/
│   │   ├── README.md
│   │   └── solution.py
│   │
│   └── ...
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚔️ Desafios

| #  | Desafio              | Conceitos                            | Dificuldade | Status      |
| -- | -------------------- | ------------------------------------ | ----------- | ----------- |
| 01 | Explorador de Tokens | Python, `tiktoken`, listas e funções | ⭐☆☆☆☆       | ✅ Concluído |
| 02 | Em breve             | —                                    | —           | ⏳ Planejado |

A lista será atualizada conforme novos desafios forem adicionados.

---

## ⚔️ Desafio 01 — Explorador de Tokens

Crie um script Python que receba uma mesma frase em português e em inglês.

O programa deve:

1. Calcular quantos tokens cada frase consome.
2. Exibir a lista de IDs dos tokens.
3. Decodificar e exibir cada token individualmente.
4. Comparar as duas frases.
5. Informar explicitamente qual idioma utilizou mais tokens.
6. Calcular a diferença percentual entre os idiomas.
7. Utilizar o pacote `tiktoken`.
8. Utilizar o encoding do modelo `gpt-4o-mini`.

Exemplo da configuração utilizada:

```python
import tiktoken

encoding = tiktoken.encoding_for_model("gpt-4o-mini")
```

### Conceitos praticados

* Importação de bibliotecas
* Criação de funções
* Type hints
* List comprehensions
* Manipulação de listas
* Formatação de strings
* Comparações
* Cálculo percentual
* Tokenização de textos
* Uso do pacote `tiktoken`

---

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/python-mini-challenges.git
```

### 2. Entre na pasta do projeto

```bash
cd python-mini-challenges
```

### 3. Crie um ambiente virtual

No macOS ou Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute um desafio

```bash
python challenges/01-token-explorer/solution.py
```

---

## 📦 Dependências

As principais bibliotecas utilizadas no projeto podem variar de acordo com cada desafio.

Para o desafio de tokenização:

```text
tiktoken
```

Instalação manual:

```bash
pip install tiktoken
```

---

## 🧠 Metodologia de aprendizado

Cada desafio segue uma estrutura simples:

### 1. Problema

Uma tarefa prática é apresentada com critérios objetivos.

### 2. Implementação

A solução é construída em Python, priorizando código legível e organizado.

### 3. Testes

O comportamento do programa é validado com diferentes entradas e cenários.

### 4. Revisão

O código é analisado buscando melhorias de clareza, organização, segurança e desempenho.

### 5. Documentação

Os principais aprendizados são registrados dentro da pasta do desafio.

---

## 📈 Níveis de dificuldade

Os desafios podem ser classificados de acordo com a seguinte escala:

| Nível | Dificuldade    | Descrição                                       |
| ----- | -------------- | ----------------------------------------------- |
| ⭐☆☆☆☆ | Iniciante      | Fundamentos e pequenos scripts                  |
| ⭐⭐☆☆☆ | Básico         | Combinação de diferentes conceitos              |
| ⭐⭐⭐☆☆ | Intermediário  | Projetos com bibliotecas e integrações          |
| ⭐⭐⭐⭐☆ | Avançado       | Arquitetura, APIs e problemas complexos         |
| ⭐⭐⭐⭐⭐ | Boss Challenge | Desafios completos e próximos de projetos reais |

---

## 🧪 Executando os testes

Alguns desafios poderão incluir testes automatizados.

Quando houver um arquivo de testes, execute:

```bash
pytest
```

Ou execute apenas um desafio específico:

```bash
pytest challenges/01-token-explorer/
```

---

## 🛠️ Tecnologias utilizadas

* Python 3
* Git
* GitHub
* Visual Studio Code
* `tiktoken`
* APIs de inteligência artificial
* Modelos de linguagem locais e em nuvem

Novas tecnologias serão adicionadas conforme a evolução dos desafios.

---

## 📚 Aprendizados

Este repositório também funciona como um diário técnico.

Entre os principais aprendizados estão:

* Escrever código Python mais legível
* Dividir problemas em funções menores
* Trabalhar com bibliotecas externas
* Criar scripts reutilizáveis
* Tratar entradas inválidas
* Documentar decisões técnicas
* Utilizar Git durante o desenvolvimento
* Entender como textos são convertidos em tokens
* Comparar o consumo de tokens entre idiomas
* Integrar Python com ferramentas de inteligência artificial

---

## 🗺️ Roadmap

Alguns dos próximos desafios poderão incluir:

* Contador de palavras e caracteres
* Comparador de arquivos de texto
* Gerador de senhas
* Organizador automático de arquivos
* Consumidor de API pública
* Analisador de arquivos CSV
* Web scraper básico
* Chatbot com histórico
* Sistema de memória para modelos de linguagem
* Comparador de respostas entre modelos
* Avaliador automático de código
* Sistema de embeddings
* Busca semântica em documentos
* Aplicação simples com RAG
* Agente de IA com ferramentas

---

## 🤝 Contribuições

Este é um projeto de aprendizado, mas sugestões e contribuições são bem-vindas.

Você pode contribuir de diferentes formas:

* Sugerindo novos desafios
* Melhorando a documentação
* Criando testes
* Corrigindo bugs
* Propondo soluções alternativas
* Compartilhando boas práticas de Python

Para contribuir:

1. Faça um fork do projeto.
2. Crie uma branch para sua alteração.
3. Faça o commit das mudanças.
4. Envie um pull request.

---

## ⚠️ Observações

As soluções deste repositório representam meu aprendizado no momento em que cada desafio foi desenvolvido.

Alguns códigos poderão ser refatorados futuramente conforme meu conhecimento evoluir.

A intenção não é apresentar sempre a única solução possível, mas documentar o raciocínio, os erros, os testes e a evolução ao longo do processo.

---

## 👨‍💻 Autor

Projeto desenvolvido por **Landher** como parte dos estudos de Python, inteligência artificial e engenharia de software.

---

## 📄 Licença

Este projeto está disponível para fins de estudo e aprendizado.

Para disponibilizá-lo como código aberto, você pode adicionar uma licença como a MIT License ao repositório.

---

⭐ Caso este projeto seja útil para seus estudos, considere deixar uma estrela no repositório.
