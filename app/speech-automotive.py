import os
from datetime import datetime
from openai import OpenAI
import whisper
from gtts import gTTS
from dotenv import load_dotenv

# =========================
# CONFIGURAÇÃO
# =========================

# Carregar variáveis do .env
load_dotenv()

# Inicializar cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Diretório base do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Caminhos de entrada e saída
AUDIO_INPUT = os.path.join(BASE_DIR, "audio", "pergunta.wav")

# Gerar timestamp para o nome do arquivo
timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")

AUDIO_OUTPUT = os.path.join(
    BASE_DIR,
    "output",
    f"{timestamp}_resposta.mp3"
)

# Garantir que a pasta output exista
os.makedirs(os.path.dirname(AUDIO_OUTPUT), exist_ok=True)

# =========================
# 1. TRANSCRIÇÃO (WHISPER)
# =========================
print("🔊 Transcrevendo áudio...")

model = whisper.load_model("base")
result = model.transcribe(AUDIO_INPUT)
texto_usuario = result["text"]

print(f"📝 Você disse: {texto_usuario}")

# =========================
# 2. PROMPT AUTOMOTIVO
# =========================
SYSTEM_PROMPT = """
Você é um especialista em consultoria automotiva no Brasil.

Sua missão é ajudar pessoas a escolher o melhor carro com base no perfil real de uso.

PROCESSO:
1. Analise o que o usuário disse
2. Deduz informações implícitas (ex: família = espaço importante)

CONSIDERE SEMPRE:
- orçamento
- tipo de uso (cidade, estrada, família)
- custo de manutenção
- consumo real
- confiabilidade
- revenda

FORMATO:

🚗 Carro 1:
- Descrição:
- Pontos positivos:
- Pontos de atenção:

🚗 Carro 2:
...

🚗 Carro 3:
...

🏆 Melhor escolha:
Explique qual é o melhor carro e por quê.

REGRAS:
- Seja direto
- Evite termos técnicos excessivos
- Priorize custo-benefício no Brasil
"""

# =========================
# 3. CHAMADA PARA IA
# =========================
print("🤖 Gerando resposta...")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": texto_usuario}
    ]
)

resposta_texto = response.choices[0].message.content

print("\n💬 Resposta:")
print(resposta_texto)

# =========================
# 4. TEXTO → VOZ
# =========================
print("\n🔊 Convertendo resposta em áudio...")

tts = gTTS(resposta_texto, lang="pt")
tts.save(AUDIO_OUTPUT)

print(f"✅ Áudio salvo em: {AUDIO_OUTPUT}")

# =========================
# 5. TOCAR ÁUDIO (WINDOWS)
# =========================
try:
    os.system(f'start "" "{AUDIO_OUTPUT}"')
except:
    pass

print("\n🚀 Processo finalizado!")