# Entrevista DevOps / SRE / Cloud (Jr–SSr)

- Qué es CI/CD; describí un pipeline que hayas armado (etapas, tests, deploy).
- Docker: imagen vs contenedor; cómo achicás una imagen (multi-stage, alpine/distroless); qué hace un volumen.
- Kubernetes: pod, deployment, service, ingress. Un pod está en CrashLoopBackOff: cómo lo investigás (describe, logs --previous, eventos).
- Terraform: qué es el state, por qué remoto con lock; plan vs apply; qué hacés si alguien cambió algo a mano (drift).
- GitOps con Argo CD: ventajas frente a kubectl apply desde el pipeline.
- Cómo manejás secretos (no en el repo: Vault, Sealed Secrets, secretos del proveedor cloud).
- Observabilidad: métricas, logs y trazas; qué alertarías de un servicio web (latencia, errores, tráfico, saturación).
- Blue/green vs canary.
- Un deploy rompió producción: pasos (rollback, comunicar, postmortem sin culpas).
