# New Project Setup

## DEVELOPMENT Layout

`DEVELOPMENT/` has two zones:

```text
DEVELOPMENT/
├── templates/
│   ├── mvp-template/
│   ├── demo-template/
│   └── artifact-template/
└── builds/
    ├── apps/
    ├── demos/
    └── artifacts/
```

## Repo Policy By Build Type

| Build Type | Path | Git Policy | Default Hosting |
|------------|------|------------|-----------------|
| App / MVP | `DEVELOPMENT/builds/apps/{slug}` | Nested standalone repo with its own GitHub repo | Vercel or app-specific |
| Demo | `DEVELOPMENT/builds/demos/{slug}` | Nested standalone repo with its own GitHub repo | Vercel or VPS depending on demo |
| Artifact | `DEVELOPMENT/builds/artifacts/{slug}` | Plain folder inside Executive repo by default | VPS-hosted static build |

### Grandfathered Exceptions

Some existing artifact folders already have their own `.git` and GitHub remotes. They are allowed to remain nested standalone repos until a later cleanup. Do not flatten them during ordinary setup work.

## Creating a New App / MVP

```bash
# 1. Scaffold from template
cp -r DEVELOPMENT/templates/mvp-template DEVELOPMENT/builds/apps/project-slug
cd DEVELOPMENT/builds/apps/project-slug

# 2. Create the GitHub repo
gh repo create {GITHUB_ORG}/project-slug --private

# 3. Re-initialize as its own nested standalone repo
rm -rf .git
git init
git branch -m main
git remote add origin https://github.com/{GITHUB_ORG}/project-slug.git
git add -A
git commit -m "Initial commit"
git push -u origin main
```

## Creating a New Demo

```bash
# 1. Scaffold from template
cp -r DEVELOPMENT/templates/demo-template DEVELOPMENT/builds/demos/project-slug
cd DEVELOPMENT/builds/demos/project-slug

# 2. Create the GitHub repo
gh repo create {GITHUB_ORG}/project-slug --private

# 3. Re-initialize as its own nested standalone repo
rm -rf .git
git init
git branch -m main
git remote add origin https://github.com/{GITHUB_ORG}/project-slug.git
git add -A
git commit -m "Initial commit"
git push -u origin main
```

## Creating a New Artifact

```bash
# 1. Scaffold from template
cp -r DEVELOPMENT/templates/artifact-template DEVELOPMENT/builds/artifacts/project-slug
cd DEVELOPMENT/builds/artifacts/project-slug

# 2. Remove template git metadata
rm -rf .git

# 3. Build and deploy from the Executive workspace by default
```

Artifacts do **not** get their own GitHub repo by default. Promote an artifact to a standalone repo only if it becomes a real product, needs independent ownership, or will be handed off to an external developer.

## Verification

After creating a new build, always verify:
- The folder exists in the correct type bucket (`apps`, `demos`, or `artifacts`)
- Apps and demos have their own `origin` remote set correctly
- Artifacts have no `.git` folder unless explicitly grandfathered or promoted
- `git status` at the Executive repo root still looks sane
- `DEVELOPMENT/INDEX.md` is updated with the new entry

## Steps

1. **Create Notion project page** — Use the Projects database, set status to NOT STARTED
2. **Choose build type** — App / MVP, Demo, or Artifact
3. **Create code folder** — Scaffold from the matching template into `DEVELOPMENT/builds/{type-bucket}/{slug}`
4. **Create GitHub repo** — Required for apps and demos, omitted for artifacts by default
5. **Update DEVELOPMENT/INDEX.md** — Add path, repo policy, deployment style, and description
6. **Create project docs folder** — `mkdir -p projects/{slug}/{progress,tasks,context}`
7. **Write overview.md** — Summary, goals, key decisions, link to code folder, reference essential context docs
8. **Create initial tasks** — Break down into actionable tasks in Notion, link to project
9. **Update Notion project page** — Add code path in code block, link to project docs

## Project Doc Structure

See `operating-rules/project-work-protocol.md` for the full protocol on folder structure, what goes where, progress logging, overview maintenance, and task boards. That rule governs ongoing project work.

Setup creates this scaffold:

```text
projects/{slug}/
├── overview.md          # Summary, goals, key decisions, links to key context docs
├── tasks/
│   └── active.md        # Current task board (In Progress / Queued / Blocked)
├── progress/
│   └── YYYY-MM-DD.md    # Dated work session logs
└── context/
    └── (project reference material — PRDs, briefs, research, screenshots)
```

## Naming Conventions
- Project slugs: lowercase, hyphenated (e.g., `mij`, `aios`, `eden-homepage`)
- Code folders: match the slug in `DEVELOPMENT/builds/{apps|demos|artifacts}/`
- Notion project name: Human-readable (e.g., "Made in Japan Marketplace")
