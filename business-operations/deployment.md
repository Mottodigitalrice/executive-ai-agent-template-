# Deployment Reference

> How code gets to production. Updated during Setup Mode.

## VPS
- **IP:** `{VPS_IP}`
- **SSH:** `ssh root@{VPS_IP}`
- **App directory:** `{APP_DIR}`

## Services
| Service | Port | Management |
|---------|------|------------|
| API | {API_PORT} | PM2 |
| Caddy | 80/443 | Docker |
| n8n | 5678 | Docker |

## Deploy Process
<!-- Updated during setup -->
