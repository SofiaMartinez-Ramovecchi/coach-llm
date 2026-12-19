# Entrevista técnica SysAdmin (Linux / Windows)

## Linux
- El servidor anda lento: ¿qué revisás y en qué orden? (uptime/load, top/htop, free, df -h, iostat, dmesg, journalctl)
- Disco lleno en /var: cómo encontrás qué ocupa y cómo lo liberás sin romper nada (du, ncdu, logrotate, archivos borrados abiertos con lsof +L1).
- Diferencia entre hard link y soft link; qué es un inodo; por qué "No space left" con espacio libre.
- Permisos: qué significa 750, umask 027, setuid, sticky bit.
- Un servicio no levanta: pasos con systemctl status, journalctl -u, revisar el unit file, puertos con ss -tulpn.
- Cron vs systemd timers; cómo verificás que un backup programado corrió.
- SSH: cómo endurecés el acceso (claves, sin root, fail2ban, puertos, AllowUsers).

## Windows / Active Directory
- Qué es un controlador de dominio; FSMO a grandes rasgos; qué pasa si se cae el DNS del dominio.
- Un usuario no puede iniciar sesión: qué revisás (bloqueo, contraseña vencida, replicación, hora del equipo).
- GPO: cómo aplicarías una política solo a un grupo de equipos; gpupdate y gpresult.

## Redes
- Qué pasa desde que escribís una URL hasta que ves la página (DNS, TCP, TLS, HTTP).
- Un equipo no tiene internet: troubleshooting por capas (link, IP, gateway, DNS) con ip a, ping, traceroute, dig.
- Diferencia TCP/UDP; puertos típicos (22, 53, 80, 443, 389, 3389).

## Backup y virtualización
- Regla 3-2-1. ¿Cómo probás que un backup sirve?
- Snapshot vs backup. Qué es vMotion / alta disponibilidad.
