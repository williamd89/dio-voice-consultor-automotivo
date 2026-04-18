# 🚗 DIO | Consultor Automotivo por Voz com IA

## 📌 Contexto

Este projeto é uma evolução de um consultor automotivo baseado em texto, agora incorporando interação por voz.

A solução integra tecnologias de **Speech-to-Text**, **IA generativa** e **Text-to-Speech**, permitindo que o usuário faça perguntas por áudio e receba respostas faladas de forma inteligente e personalizada.

---

## 🎯 Objetivo

Desenvolver um assistente por voz capaz de:

* Converter fala em texto (Speech-to-Text)
* Processar a pergunta com IA
* Gerar recomendações automotivas inteligentes
* Converter respostas em áudio (Text-to-Speech)

---

## ⚙️ Tecnologias Utilizadas

* Python
* Whisper (Speech-to-Text)
* OpenAI API (ChatGPT)
* gTTS (Google Text-to-Speech)
* python-dotenv (gerenciamento de variáveis de ambiente)

---

## 🧠 Funcionamento

O sistema segue o fluxo:

1. 🎙️ Usuário fornece um áudio
2. 📝 O áudio é transcrito (Whisper)
3. 🤖 A transcrição é enviada para a IA
4. 💬 A IA gera uma resposta especializada
5. 🔊 A resposta é convertida em áudio

---

## 🔄 Fluxo do Sistema

Áudio → Transcrição → IA → Resposta → Áudio

---

## 💻 Exemplo de Uso

Pergunta:

> "Qual o melhor carro para se comprar até 100 mil para uma família?"

Resposta:

> Sugestões de veículos considerando custo-benefício, consumo, espaço e confiabilidade, com recomendação final...

## 📸 Demonstração Prática

Os exemplos abaixo mostram a execução real do sistema, incluindo transcrição, processamento pela IA e geração da resposta em áudio.
![Interação](./images/interacao001.png)

---

## 📂 Estrutura do Projeto

```
dio-consultor-automotivo-voice/
│
├── .env
├── .gitignore
├── README.md
│
├── app/
│   └── speech-automotive.py
│
├── audio/
│   └── pergunta.wav
│
├── output/ 
│ └── 2026-04-17_153045_resposta.mp3 
│ 
└── images/ 
    └── interacao001.png
```

---

## ▶️ Como Executar

### 1. Clonar o repositório

```
git clone <url-do-repositorio>
```

---

### 2. Instalar dependências

```
pip install -r requirements.txt
```

---

### 3. Configurar variável de ambiente

Crie um arquivo `.env` na raiz:

```
OPENAI_API_KEY=sua-chave-aqui
```

---

### 4. Adicionar áudio de entrada

Coloque o arquivo em:

```
/audio/pergunta.wav
```

---

### 5. Executar

```
cd app
python speech-automotive.py
```

---

## 🔊 Resultado

O sistema irá:

* Transcrever o áudio
* Gerar resposta com IA
* Criar um arquivo de áudio em:

```
/output/AAAA-MM-DD_HHMMSS_resposta.mp3
```

---

## ⚠️ Requisitos Importantes

* É necessário possuir **créditos ativos na API da OpenAI**
* É necessário ter o **ffmpeg instalado e configurado no PATH**

---

## 🚀 Diferenciais

* Integração completa de voz + IA
* Aplicação prática no contexto automotivo
* Geração de resposta personalizada
* Histórico de respostas com timestamp
* Uso de boas práticas (.env e .gitignore)

---

## 🧠 Aprendizados

* Integração de múltiplas tecnologias de IA
* Processamento de áudio
* Engenharia de prompts aplicada
* Estruturação de projetos reais com Python

---

## 📎 Entrega

Projeto desenvolvido como parte do desafio da DIO, demonstrando a aplicação de IA em sistemas de interação por voz no contexto automotivo.
