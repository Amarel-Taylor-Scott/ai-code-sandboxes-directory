"""AI Code Sandboxes Directory — curated registry.

A catalog of tools for running untrusted/AI-generated code safely: agent code-
interpreter sandboxes, microVM/isolation runtimes, cloud development
environments, and serverless/on-demand compute. Entries are public
projects/products catalogued with links — no third-party code is vendored here.

Each entry records: name, vendor, category, whether it is open-source, license,
a short note, and a link. Specs reflect public info at time of writing — verify
against the source. Curation is best-effort and community-correctable via PRs;
if a license is uncertain, the entry is omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    code_interpreter = "code_interpreter"
    microvm_isolation = "microvm_isolation"
    dev_env = "dev_env"
    serverless = "serverless"

    @property
    def label(self) -> str:
        return {
            "code_interpreter": "Code Interpreter / Agent Sandboxes",
            "microvm_isolation": "MicroVM / Isolation Runtimes",
            "dev_env": "Cloud Development Environments",
            "serverless": "Serverless / On-Demand Compute",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    vendor: str
    category: Category
    license: str               # "proprietary" for closed services
    open_source: bool = False
    note: str = ""
    repo: str = ""
    homepage: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public code-sandbox tools (links only; no code vendored).
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Code interpreter / agent sandboxes ---
    Tool("E2B", "E2B", Category.code_interpreter, "Apache-2.0",
         open_source=True, repo="https://github.com/e2b-dev/E2B",
         note="Open-source secure sandboxes for running AI-generated code.",
         tags=("agents", "sandbox", "popular")),
    Tool("Modal", "Modal", Category.code_interpreter, "proprietary",
         note="Serverless compute with a Sandboxes API for arbitrary code.",
         homepage="https://modal.com", tags=("serverless", "gpu")),
    Tool("Runloop", "Runloop", Category.code_interpreter, "proprietary",
         note="Devboxes/sandboxes purpose-built for coding agents.",
         homepage="https://www.runloop.ai", tags=("agents", "devbox")),
    Tool("Northflank", "Northflank", Category.code_interpreter, "proprietary",
         note="Sandboxes + compute for running untrusted/agent workloads.",
         homepage="https://northflank.com", tags=("compute", "sandbox")),
    Tool("Judge0", "Judge0", Category.code_interpreter, "GPL-3.0",
         open_source=True, repo="https://github.com/judge0/judge0",
         note="Open-source online code execution system (many languages).",
         tags=("execution", "self-host")),
    Tool("Piston", "EngineerMan", Category.code_interpreter, "MIT",
         open_source=True, repo="https://github.com/engineer-man/piston",
         note="High-performance, sandboxed multi-language code executor.",
         tags=("execution", "many-langs")),
    Tool("Jupyter Kernel Gateway", "Project Jupyter", Category.code_interpreter, "BSD-3-Clause",
         open_source=True, repo="https://github.com/jupyter-server/kernel_gateway",
         note="Headless gateway to run code against Jupyter kernels via API.",
         tags=("jupyter", "kernels")),
    Tool("Pyodide", "Pyodide", Category.code_interpreter, "MPL-2.0",
         open_source=True, repo="https://github.com/pyodide/pyodide",
         note="CPython + scientific stack compiled to WebAssembly (in-browser).",
         tags=("wasm", "browser", "python")),
    Tool("WebContainers", "StackBlitz", Category.code_interpreter, "proprietary",
         note="Run Node.js fully in the browser via WebAssembly.",
         homepage="https://webcontainers.io", tags=("wasm", "browser", "node")),

    # --- MicroVM / isolation runtimes ---
    Tool("Firecracker", "AWS", Category.microvm_isolation, "Apache-2.0",
         open_source=True, repo="https://github.com/firecracker-microvm/firecracker",
         note="Lightweight microVMs for secure, fast multi-tenant workloads.",
         tags=("microvm", "kvm")),
    Tool("gVisor", "Google", Category.microvm_isolation, "Apache-2.0",
         open_source=True, repo="https://github.com/google/gvisor",
         note="Application kernel/sandbox that intercepts syscalls in userspace.",
         tags=("sandbox", "container-runtime")),
    Tool("Kata Containers", "Kata Containers (OpenInfra)", Category.microvm_isolation, "Apache-2.0",
         open_source=True, repo="https://github.com/kata-containers/kata-containers",
         note="Secure container runtime using lightweight VMs.",
         tags=("vm-containers", "oci")),
    Tool("Cloud Hypervisor", "Cloud Hypervisor", Category.microvm_isolation, "Apache-2.0",
         open_source=True, repo="https://github.com/cloud-hypervisor/cloud-hypervisor",
         note="Rust VMM focused on modern cloud workloads.",
         tags=("vmm", "rust")),
    Tool("nsjail", "Google", Category.microvm_isolation, "Apache-2.0",
         open_source=True, repo="https://github.com/google/nsjail",
         note="Process isolation using Linux namespaces, seccomp, and cgroups.",
         tags=("namespaces", "seccomp")),
    Tool("Bubblewrap", "Containers / Flatpak", Category.microvm_isolation, "LGPL-2.1",
         open_source=True, repo="https://github.com/containers/bubblewrap",
         note="Unprivileged sandboxing tool (the engine behind Flatpak).",
         tags=("unprivileged", "namespaces")),

    # --- Cloud development environments ---
    Tool("Coder", "Coder", Category.dev_env, "AGPL-3.0",
         open_source=True, repo="https://github.com/coder/coder",
         note="Self-hosted cloud development environments on your infra.",
         tags=("self-host", "workspaces")),
    Tool("Gitpod", "Gitpod", Category.dev_env, "AGPL-3.0",
         open_source=True, repo="https://github.com/gitpod-io/gitpod",
         note="Automated, ephemeral developer environments.",
         tags=("ephemeral", "devcontainers")),
    Tool("GitHub Codespaces", "GitHub", Category.dev_env, "proprietary",
         note="Managed cloud dev environments integrated with GitHub.",
         homepage="https://github.com/features/codespaces", tags=("managed", "vscode")),
    Tool("DevPod", "Loft Labs", Category.dev_env, "MPL-2.0",
         open_source=True, repo="https://github.com/loft-sh/devpod",
         note="Client-only, open-source dev environments on any backend.",
         tags=("client-only", "devcontainers")),
    Tool("code-server", "Coder", Category.dev_env, "MIT",
         open_source=True, repo="https://github.com/coder/code-server",
         note="Run VS Code on a remote server, accessed in the browser.",
         tags=("vscode", "remote")),

    # --- Serverless / on-demand compute ---
    Tool("Fly.io Machines", "Fly.io", Category.serverless, "proprietary",
         note="Fast-booting microVMs (Firecracker) you can start on demand.",
         homepage="https://fly.io/docs/machines", tags=("microvm", "edge")),
    Tool("Cloudflare Workers", "Cloudflare", Category.serverless, "proprietary",
         note="Serverless isolates at the edge (incl. sandboxed code patterns).",
         homepage="https://workers.cloudflare.com", tags=("edge", "isolates")),
]
