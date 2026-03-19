---
name: vps-management
description: Manage VPS services — check status, view logs, restart PM2/Docker, deploy code, SSH commands. Use when user mentions VPS, server, deploy, PM2, Docker, or server issues.
---

# VPS Management

## VPS Details
- **IP:** {VPS_IP} (RackNerd)
- **OS:** Ubuntu 20.04 x64
- **SSH:** `ssh root@{VPS_IP}` (key-based, no password)

## Services Running

| Service | Port | Management |
|---------|------|------------|
| **Notion API** | 3456 | `su - {SERVICE_USER} -c 'pm2 restart notion-api'` |
| **Caddy Proxy** | 80/443 | `docker restart root-proxy-1` |
| **Slack Bridge** | Socket Mode | `su - {SERVICE_USER} -c 'pm2 restart slack-bridge'` |
| **n8n** | 5678 | `docker restart n8n-n8n-1` |

**IMPORTANT:** PM2 runs under `{SERVICE_USER}` user. Always use `su - {SERVICE_USER} -c '...'` for PM2 commands.

## Quick Commands

```bash
# Check services
ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'pm2 status'"
ssh root@{VPS_IP} "docker ps"

# View logs
ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'pm2 logs notion-api --lines 50 --nostream'"
ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'pm2 logs slack-bridge --lines 50 --nostream'"

# Restart services
ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'pm2 restart all'"
ssh root@{VPS_IP} "docker restart n8n-n8n-1"

# Deploy code updates
ssh root@{VPS_IP} "cd /opt/executive-assistant && git pull && su - {SERVICE_USER} -c 'pm2 restart all'"

# Update Node.js apps
ssh root@{VPS_IP} "cd /opt/executive-assistant && git pull && npm install --prefix api && npm install --prefix slack-bridge && su - {SERVICE_USER} -c 'pm2 restart all'"

# Test API (no SSH needed)
curl -s https://{API_URL}/health
```

## Routing Table

| User Says | Action |
|-----------|--------|
| "Check VPS status" | `pm2 status` + `docker ps` |
| "View VPS logs" | `pm2 logs` for relevant service |
| "Update/install on VPS" | SSH and run commands |
| "VPS is down" | Check logs, restart services |
| "Deploy updates" | `git pull` + restart PM2 |

## Common Tasks

```bash
# Install package
ssh root@{VPS_IP} "apt update && apt install -y PACKAGE_NAME"

# Check disk space
ssh root@{VPS_IP} "df -h"

# Check memory
ssh root@{VPS_IP} "free -h"
```

## Important Paths
- App: `/opt/executive-assistant/`
- Caddyfile: `/root/Caddyfile`
- n8n data: `/var/lib/docker/volumes/n8n_n8n_data/_data/`
- PM2 logs: `/home/{SERVICE_USER}/.pm2/logs/`
- Environment: `/opt/executive-assistant/.env`

## If API Fails
1. `curl https://{API_URL}/health`
2. SSH → `pm2 status` → `pm2 logs notion-api --lines 20 --nostream`
3. `su - {SERVICE_USER} -c 'pm2 restart notion-api'`

## Agent Delegation

> **This skill is the knowledge base for the vps-ops agent.** When the main orchestrator encounters VPS-related tasks, it should delegate to the vps-ops agent rather than executing SSH commands directly.

The vps-ops agent has this skill preloaded and handles all VPS operations in its own context window.

**Main Claude should delegate to vps-ops when:**
- User says "check VPS", "server status", "view logs", "deploy", "restart"
- A skill or workflow requires SSH commands
- API health check fails and diagnosis is needed

**Main Claude should handle directly (no delegation):**
- Simple `curl https://{API_URL}/health` checks (no SSH needed)
- Reporting VPS status back to the founder (just relay the agent's response)
