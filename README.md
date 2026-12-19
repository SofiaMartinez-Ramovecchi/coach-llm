# coach-llm 🧑‍🏫

**Un LLM local que prepara para conseguir el primer trabajo en IT.** Corre en una notebook sin GPU, con datos que nunca salen de la máquina.

Revisa el CV como un ATS contra las ofertas reales del mercado y simula entrevistas de RRHH y técnicas, con una devolución en cada respuesta. También arma el plan de estudio del día y lee el embudo de postulaciones para decirte, con honestidad, cómo venís.

```
                ┌──────────────────────── tu máquina (nada sale de acá) ────────────────────────┐
                │                                                                                │
  coach cv ─────┤   datos reales            RAG (BM25, stdlib)            LLM local              │
  coach tecnica │  ┌───────────────┐       ┌──────────────────┐       ┌──────────────────────┐  │
  coach ...     │  │ ofertas.db    │──────►│ trozos + índice  │──────►│ Ollama               │  │
                │  │ (pipeline n8n)│       │ top-k por consulta│      │ modelo «coach»       │  │
                │  │ notas Obsidian│       └──────────────────┘       │ = qwen2.5:3b         │  │
                │  │ roadmaps, CVs │                ▲                 │ + Modelfile (SYSTEM, │  │
                │  │ banco de      │   métricas     │                 │   params, num_ctx)   │  │
                │  │ preguntas     │── deterministas┘                 └──────────┬───────────┘  │
                │  └───────────────┘  (ATS, embudo)                              │ streaming    │
                │                                                                ▼              │
                │                                                   terminal / Centro Dev        │
                └────────────────────────────────────────────────────────────────────────────────┘
```

## Qué hace

| Modo | Qué hace | Lo determinista (código) | Lo que pone el LLM |
|---|---|---|---|
| `coach cv [archivo] -a área` | Revisión ATS | Cobertura de palabras clave contra las 20 tecnologías más pedidas a Jr/SSr en ofertas reales del área. Chequea formato: contacto, secciones estándar, largo y logros con números. | Veredicto, las 5 correcciones principales, un perfil reescrito y qué sumar sin mentir |
| `coach recruiter` | Simulacro de RRHH | Banco de preguntas, tus notas de preparación y las ofertas a las que te postulás (RAG) | Pregunta por pregunta: puntaje de 1 a 5, qué faltó, una respuesta mejorada y un resumen final |
| `coach tecnica -a área` | Simulacro técnico | El código elige preguntas del banco del área (`sysadmin`, `devops`, `ai`, `soporte`, `noc`, `seguridad`, `nicho`) y calcula el promedio y el nivel | Evalúa cada respuesta como un mentor exigente: puntaje, nivel Jr/SSr/Sr, qué falta y la respuesta de un Senior |
| `coach estudio` | Qué estudiar hoy | Pendientes del roadmap y demanda real del mercado | Un tema, 3 pasos, un mini lab y cómo contarlo en una entrevista |
| `coach animo` | Cómo venís | Embudo real: enviados → contactos → técnicas → ofertas | Diagnóstico honesto y una acción para hoy |
| `coach chat` | Preguntas libres | RAG sobre todo lo anterior | Respuesta que cita sus fuentes |

**Criterio de diseño:** todo lo que se puede medir lo calcula el código: palabras clave, formato y embudo. El LLM solo escribe la devolución a partir de esos datos. Así un modelo chico de 3B da respuestas útiles y cuesta mucho más que invente números.

## Por qué así (decisiones)

- **Modelo local (Ollama + qwen2.5:3b, cuantizado Q4, ~2 GB):** es privado (CV, notas y búsqueda laboral no salen de la máquina), cuesta $0 y anda sin internet. Qwen2.5 3B es de los modelos chicos con mejor español.
- **Sin fine-tune por ahora:** en una CPU sin GPU no se puede entrenar. RAG + Modelfile + métricas deterministas dan el 80 % del valor. Hay un fine-tune posible en la hoja de ruta.
- **BM25 en vez de embeddings:** evita bajar otro modelo y otra dependencia. Para algunos cientos de trozos en español técnico, con nombres de herramientas y comandos, BM25 es sólido y fácil de explicar.
- **Solo biblioteca estándar de Python:** cero `pip install`. Habla con Ollama por HTTP (`/api/chat` con streaming).
- **Contexto de 4096 tokens y memoria corta en el chat:** lo justo para 13 GB de RAM compartidos con otros servicios.

## Instalación

```bash
sudo pacman -S ollama && sudo systemctl enable --now ollama   # Arch; en otras distros: https://ollama.com/download
ollama pull qwen2.5:3b
git clone <este repo> && cd coach-llm
./coach crear          # crea el modelo «coach» desde el Modelfile
./coach                # menú
```

Variables opcionales: `COACH_MODEL`, `COACH_BASE`, `COACH_URL`, `COACH_OFERTAS_DB`, `COACH_VAULT` (vault de Obsidian) y `COACH_CVS` (carpeta con CVs en `.pdf`, `.md` o `.txt`).

Los datos de ofertas vienen de un pipeline propio de búsqueda laboral (n8n + Python + SQLite, repo privado). Sin esa base, el coach funciona igual con el banco de preguntas y tus notas.

## Tests

```bash
python3 -m unittest discover -s tests -v     # RAG, ATS, embudo; no necesita Ollama
```

## Privacidad

El `.gitignore` excluye CVs, bases, PDFs y sesiones. Las sesiones de práctica se guardan en `~/.local/share/coach/sesiones/` para que veas tu progreso. Este repo solo tiene código, el Modelfile y el banco de preguntas.

## Hoja de ruta

- [ ] **Evaluación:** un set de preguntas con respuestas esperadas, para medir si las respuestas citan fuentes y no inventan, y comparar modelos (qwen2.5:3b, llama3.2:3b, phi).
- [ ] **Fine-tune QLoRA** en una GPU gratis (Kaggle/Colab) con las sesiones de práctica como dataset. Exportar a GGUF y cargar en Ollama con `FROM ./coach.gguf`.
- [ ] Embeddings (`nomic-embed-text`) más búsqueda híbrida con BM25 cuando crezca el corpus.
- [ ] Modo voz para practicar entrevistas habladas (whisper.cpp + TTS local).
