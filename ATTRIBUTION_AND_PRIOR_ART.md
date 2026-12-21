# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party source code, container images, or VM runtimes are copied or vendored into this repository; each catalogued project or service remains governed by its own upstream license and trademark terms.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Lightweight MicroVM & Syscall Isolation Taxonomy | A. Agache et al. (USENIX NSDI 2020); Linux kernel namespaces/seccomp; W3C WebAssembly WG | *Firecracker: Lightweight Virtualization for Serverless Applications*; WebAssembly Core Specification | Categorized registry separating `code_interpreter`, `microvm_isolation`, `dev_env`, and `serverless` in `data.py`. |
| Software License Identification | Linux Foundation / SPDX Workgroup | SPDX License List & OSI Open-Source Definition | Verified open-source vs proprietary license metadata in `data.py` and `report.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Deterministic JSON and RFC 4180 CSV export in `main.py` (`cmd_export`). |

Please report any license metadata correction or attribution request via the repository issue tracker.
