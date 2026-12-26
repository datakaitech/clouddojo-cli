# CloudDojo CLI ⚡

> **Learn DevOps troubleshooting through gamified, story-driven challenges**  
> *“The world isn’t perfect. But it’s there for us, doing the best it can…”* — **Madoka Kaname**


[![PyPI version](https://badge.fury.io/py/clouddojo.svg)](https://badge.fury.io/py/clouddojo)  
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🚀 Quick Start (Because life’s too short to read docs)

```bash
# Install it, because you want to be cool
pip install clouddojo

# Setup prerequisites — or just wait patiently for the magic to happen
clouddojo setup

# Start your journey to DevOps enlightenment
clouddojo dojo

```
## 🌟 What is CloudDojo?
CloudDojo is your gamified dojo where you learn DevOps troubleshooting through stories, sweat, and a dash of *anime spirit*. It’s like leveling up in your favorite RPG — but instead of dragons, you fight container demons.

- **🎮 Story-driven scenarios** — Real company drama, but without the annoying meetings
- **🛤️ Structured learning paths** — Beginner → Intermediate → Pro-level boss fights
- **💡 Progressive hints** — Because nobody likes spoilers, but everyone loves a helping hand
- **🏆 Achievement system** — XP, levels, badges — basically, bragging rights
- **📊 Progress tracking** — Watch your DevOps powers grow like a true shonen hero

## 🎓 Learning Paths

| Path | Level | Focus | Scenarios |
|------|-------|-------|-----------|
| 🐋 **Container Fundamentals** | Beginner | Docker, nginx, configs | 3 |
| ⚓ **Kubernetes Warrior** | Intermediate | Pods, services, networking | 3 |
| 🔥 **Production SRE** | Advanced | System admin, automation | 2 |



## 🎯 What You'll Learn

**Docker troubleshooting** — When containers act like rebellious teenagers

**Kubernetes debugging** — Because clusters love throwing tantrums

**Production scenarios** — Real-world chaos without the screaming bosses (hopefully)        

**Best practices** — The ancient scrolls of DevOps wisdom, passed down so you don’t mess up

## 🤝 Contributing (Join the guild)
Think you can add cool new scenarios or fix stuff? Sweet! Here’s your questline:

**Start here**: CONTRIBUTING.md

**Use our sacred template**: scenario_template.py

**Test your spells**: python tests/test_scenarios.py

**Submit your PR**: Await our wise elders’ approval

## 🤖 AI-Assisted Contributions Welcome!
AI sidekicks like ChatGPT or Copilot are totally legit — just use our AI PR Template so we know you didn’t summon a demon instead.

## 📚 Documentation Scrolls
**CONTRIBUTING.md** — How to add epic scenarios

**ARCHITECTURE.md** — The bones of CloudDojo

**TESTING.md** — How to make sure your code doesn’t explode

**SECURITY.md** — Because safety first, ninja style

## 📋 Prerequisites (Your gear before the battle)
**Python 3.8+**

**Docker** (auto-installed by setup, if you don’t want to wait forever)

**kubectl** (also auto-installed, for your convenience)

**NOTE:**
Auto-install might take a while (because patience is a virtue nobody asked for). We highly recommend installing Docker, Kubernetes, and Minikube yourself first — then run the auto-setup to verify everything didn’t self-destruct.

We’re *“working hard”* on the setup script… but if you want to help, contributions are welcome. No pressure. Seriously.

## 🍎 macOS Installation (Intel & Apple Silicon)

CloudDojo supports macOS on both **Apple Silicon** (`arm64`) and **Intel** (`x86_64`) Macs. The setup script detects your OS and CPU architecture, then downloads the matching native `kubectl` and `minikube` binaries (`darwin/arm64` or `darwin/amd64`). All Python dependencies are pure Python and require no macOS-specific packages.

### Prerequisites
- **Python 3.8+** — `brew install python` (or the [python.org macOS installer](https://www.python.org/downloads/macos/))
- **Homebrew** — used by `clouddojo setup` to install Docker Desktop
  - **Apple Silicon:** Homebrew lives in `/opt/homebrew`; make sure it is on your `PATH`:
    ```bash
    eval "$(/opt/homebrew/bin/brew shellenv)"
    ```
  - **Intel:** Homebrew lives in `/usr/local`
- **Docker runtime** — [Docker Desktop](https://www.docker.com/products/docker-desktop/) (recommended), or Colima/OrbStack. Start it before running scenarios.
- **kubectl & minikube** — installed automatically by `clouddojo setup`, or via Homebrew:
  ```bash
  brew install kubectl minikube
  ```

### Install & Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install clouddojo
clouddojo setup   # choose [1] Auto Install, or install the tools manually first
clouddojo dojo
```

When `clouddojo setup` installs Docker on macOS, it runs `brew install --cask docker`. The cask installs Docker Desktop but does not launch it — open **Docker.app** once (or run `open -a Docker`) and wait until it is running before starting scenarios.

### Docker & Container Notes
- **Apple Silicon:** Docker Desktop runs `arm64` containers natively. The bundled scenario Dockerfiles use `nginx:alpine` and `ubuntu:22.04`, which are published as multi-architecture images and run without emulation. If you use an `amd64`-only image, enable **Settings → General → Use Rosetta for x86_64/amd64 emulation** in Docker Desktop (or pass `--platform linux/amd64`).
- **Intel Macs:** Docker Desktop runs `amd64` containers natively.
- Check which architecture your Docker daemon is using:
  ```bash
  docker info --format '{{.Architecture}}'   # aarch64 on Apple Silicon, x86_64 on Intel
  ```
- **Kubernetes scenarios:** run `minikube start` after Docker is running; it uses Docker Desktop as its driver. If you use Colima or OrbStack, confirm the active Docker context with `docker context ls`.
- **Linux system scenarios:** scenarios such as `cron-job-broken` expect Linux host tooling (`systemd`, the `cron`/`crond` service). On macOS, use the Docker and Kubernetes scenarios.
- If `minikube` or scenario containers fail to start, increase Docker Desktop's memory limit under **Settings → Resources**.

> macOS platform detection, architecture-specific download URLs, and Docker cask handling are covered by unit tests in `tests/test_setup_platform.py` (installer commands are mocked). The Docker scenarios themselves still require a running Docker daemon.

## 🆘 Need Help? (Because even heroes ask for directions)

- **First time?** Run `clouddojo dojo` and choose "Learning Paths"
- **Stuck?** Each scenario has progressive hints
- **Issues?** Check [GitHub Issues](https://github.com/datakaitech/clouddojo-cli/issues)
- **Questions?** Use [GitHub Discussions](https://github.com/datakaitech/clouddojo-cli/discussions)

## 📊 Project Stats

- **8 scenarios** across 3 learning paths
- **10+ achievements** to unlock
- **Cross-platform** (Windows, macOS, Linux)
- **Open source** (MIT License)

## 🌟 Star History

If CloudDojo helped you level up your DevOps skills, please ⭐ **star the repository**!

> *“You should enjoy the little detours. To the fullest. Because that's where you'll find the things more important than what you want.” — Gintama*
---
**Ready to become a DevOps master?** `pip install clouddojo` 🚀
