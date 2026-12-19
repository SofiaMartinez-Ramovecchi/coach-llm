# Entrevista AI Engineer / LLM Ops (Jr–SSr, con foco en infraestructura)

## Fundamentos
- Qué es un token, la ventana de contexto y la temperatura. Por qué un modelo "alucina".
- Diferencia entre prompt engineering, RAG y fine-tuning: cuándo usarías cada uno (costo, datos, actualización).
- Qué es la cuantización (Q4, Q8) y qué se pierde. Por qué un modelo de 3B corre en CPU y uno de 70B no.

## RAG
- Pipeline de RAG de punta a punta: ingesta, chunking, embeddings, índice, recuperación, re-ranking, prompt.
- BM25 vs embeddings vs búsqueda híbrida. Cómo elegís el tamaño de los chunks.
- Cómo evaluás un RAG (precisión de la recuperación, fidelidad a las fuentes, set de preguntas de prueba).

## Producción (acá un perfil SysAdmin/DevOps gana)
- Cómo servís un LLM: Ollama, vLLM, llama.cpp; GPU vs CPU; batching; latencia vs throughput.
- Cómo monitoreás un servicio de LLM (latencia por token, errores, costo por request, drift de calidad).
- Seguridad: prompt injection, fuga de datos, secretos en prompts; cómo los mitigás.
- Desplegar un modelo en Kubernetes: recursos, GPU node pools, autoscaling, health checks.

## Agentes
- Qué es un agente y una tool/function call. Riesgos de darle herramientas a un LLM (permisos, sandbox, confirmaciones).
- MCP a grandes rasgos: para qué sirve.

## Práctico
- Contá tu proyecto coach-llm: por qué local, por qué BM25, qué medirías para saber si funciona.
