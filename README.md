<div align="center">

<img src="banner.svg" alt="CYBER//ARSENAL — Signal & Evidence Command Center" width="100%">

# CYBER//ARSENAL — Signal & Evidence Command Center

**A research-oriented, local-first Linux toolkit maintained by Abhishek Jyant**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-111A13?style=for-the-badge&logo=linux&logoColor=9AFF2D)](https://kernel.org/)
[![MIT](https://img.shields.io/badge/License-MIT-00B85A?style=for-the-badge)](LICENSE)
[![Modules](https://img.shields.io/badge/Modules-4-83FF23?style=for-the-badge)](#tool-directory)

[Overview](#overview) · [Architecture](#architecture) · [Quick start](#quick-start) · [Commands](#command-reference) · [Tool directory](#tool-directory) · [Research](#research-publications) · [License](#license)

</div>

---

## Overview

CYBER//ARSENAL is a single-clone Linux command center for reviewing local evidence, documenting cybersecurity research and experimenting with educational image steganography. Its dark terminal aesthetic, original Linux screenshots and distinct module identities connect the individual repositories into one coherent portfolio.

The consolidated version intentionally emphasizes saved local data and deterministic demonstrations. The report modules do not make external network requests or automatically perform live assessments.

## At a glance

| Module | Purpose | Input | Output |
|---|---|---|---|
| **Scorpion-X** — Evidence Ledger | Local HTML reference inventory | Saved HTML | JSON evidence inventory |
| **XSSleuth++** — Reflection Lens | Literal marker observation | Saved HTML + plain marker | Console / optional JSON |
| **ReconSpectre** — Signal Atlas | Existing research report review | Local JSON | Console summary |
| **ImageEncodeX** — PixelVault | Educational image steganography | Local image / message / demo key | Lossless image or recovered text |

## Architecture

```mermaid
flowchart TD
  A[bash run.sh] --> B[arsenal.py CLI dispatcher]
  B --> C[Scorpion local HTML inventory]
  B --> D[XSSleuth local marker review]
  B --> E[ReconSpectre JSON report viewer]
  B --> F[ImageEncodeX local demonstration]
  C --> G[Structured JSON evidence]
  D --> G
  E --> H[Human report review]
  F --> I[Local image output]
```

The menu starts a selected local module using the active Python interpreter. It does not chain reconnaissance or initiate external network scanning. Each module also supports direct invocation through the same launcher.

## Quick start

**Supported setup:** Linux with Bash, Python 3.9+, Git and virtual-environment support.

```bash
sudo apt update
sudo apt install -y git python3 python3-venv
git clone https://github.com/2002ABHISHEK/cyber-arsenal.git
cd cyber-arsenal
bash install.sh
bash run.sh
```

The installer creates `.venv` locally and installs Pillow. If the virtual environment is absent, `run.sh` initializes it. The project does not execute sudo itself. Authenticate to GitHub first while the repository is private.

## Command center

```text
╔══════════════════════════════════════════════════════════╗
║              C Y B E R  / /  A R S E N A L              ║
║                     ABHISHEK JYANT                      ║
╚══════════════════════════════════════════════════════════╝

 [1] Scorpion-X      — Evidence Ledger
 [2] XSSleuth++      — Reflection Lens
 [3] ReconSpectre    — Signal Atlas
 [4] ImageEncodeX    — PixelVault
 [5] Command reference
 [0] Exit
```

The actual program uses the original CLI module captions; this schematic illustrates the menu and project identities.

## Command reference

| Command | Description |
|---|---|
| `bash run.sh --help` | List launcher choices. |
| `bash run.sh scorpion sample.html --json-output scorpion-report.json` | Export a local HTML inventory. |
| `bash run.sh xssleuth sample.html --marker REVIEW_MARKER --json-output reflection.json` | Review the harmless marker in saved HTML. |
| `bash run.sh reconspectre sample-report.json` | Summarize an existing local JSON report. |
| `bash run.sh imageencodex` | Open the educational image encode/decode menu. |

The bundled sample files contain synthetic inputs, not real findings or private contact data.

## Tool directory

### SCORPION-X — Evidence Ledger

<img src="scorpion-x-banner.svg" width="100%" alt="SCORPION-X project banner">

Local HTML inventory · Structured JSON evidence.

[Full module guide](SCORPION_X.md) · [Individual repository](https://github.com/2002ABHISHEK/scorpion-x)

<details><summary>View terminal / attribution preview</summary>

![SCORPION-X interface](scorpion-maintainer.svg)

</details>

### XSSLEUTH++ — Reflection Lens

<img src="xssleuth-x-banner.svg" width="100%" alt="XSSLEUTH++ project banner">

Offline marker analysis · Human-led security review.

[Full module guide](XSSLEUTH_X.md) · [Individual repository](https://github.com/2002ABHISHEK/xssleuth-x)


### RECONSPECTRE — Signal Atlas

<img src="reconspectre-banner.svg" width="100%" alt="RECONSPECTRE project banner">

Research documentation · Local report interpretation.

[Full module guide](RECONSPECTRE.md) · [Individual repository](https://github.com/2002ABHISHEK/reconspectre)

<details><summary>View terminal / attribution preview</summary>

![RECONSPECTRE interface](recon-banner.webp)

</details>

### IMAGEENCODEX — PixelVault

<img src="pixelcipher-x-banner.svg" width="100%" alt="IMAGEENCODEX project banner">

Image steganography · Educational encode / decode.

[Full module guide](PIXELCIPHER_X.md) · [Individual repository](https://github.com/2002ABHISHEK/pixelcipher-x)

<details><summary>View terminal / attribution preview</summary>

![IMAGEENCODEX interface](imageencodex-terminal.webp)

</details>


## Worked local exercises

1. **Evidence handling:** run the Scorpion sample, open its JSON and inspect the named fields.
2. **Reflection interpretation:** locate the plain marker in the provided sample HTML. Compare a positive and negative marker result without drawing a vulnerability conclusion.
3. **Research review:** open the synthetic JSON report and distinguish fields, scalar observations and collection counts.
4. **Image demonstration:** open ImageEncodeX, use the synthetic local `sample-cover.png`, encode harmless text and recover it with the same demonstration key.

## Repository structure

| File or group | Purpose |
|---|---|
| `arsenal.py` | CLI menu and local module dispatcher. |
| `install.sh`, `run.sh` | Linux setup and launcher. |
| `scorpion_report.py` | Local HTML-to-JSON inventory. |
| `XSSleuth.py` | Local plain-marker review. |
| `recon_report.py` | Existing JSON report viewer. |
| `pixelcipher.py` | Educational image encode/decode demo. |
| `sample.html`, `sample-report.json`, `sample-cover.png` | Synthetic input fixtures. |
| `SCORPION_X.md`, `XSSLEUTH_X.md`, `RECONSPECTRE.md`, `PIXELCIPHER_X.md` | Detailed module manuals. |
| `*.svg`, `*.webp` | Custom banners and original interface screenshots. |
| `LICENSE`, `NOTICE.md`, `ATTRIBUTION.md` | License and provenance. |
| `index.html` | Static documentation preview. |

## Research publications

- [ReconSpectre journal publication: A Research-Integrated Hybrid Reconnaissance Framework for Empirical Attack-Surface Measurement](https://www.ijset.in/reconspectre-a-research-integrated-hybrid-reconnaissance-framework-for-empirical-attack-surface-measurement/)
- [ReconSpectre DOI: 10.5281/zenodo.18139609](https://doi.org/10.5281/zenodo.18139609)
- [Additional supplied journal PDF](https://csjournals.com/IJITKM/PDF%2017-2/1.%20Abhi.pdf) — project attribution has not been independently verified.

## Troubleshooting

| Issue | Resolution |
|---|---|
| Private repository clone fails | Verify GitHub authentication and repository permissions. |
| Missing virtual environment support | Install `python3-venv`. |
| Pillow import error | Run `bash install.sh`. |
| Missing input file | Run from the repository or supply an absolute path. |
| JSON parse failure | Check the supplied input with `python3 -m json.tool FILE.json`. |
| Message recovery fails | Use an unchanged lossless PNG and the same demonstration key. |

## Engineering and interpretation notes

- Repository screenshots capture historical user-provided interfaces; not every historical capability is available from the consolidated local launcher.
- Reflection is not equivalent to confirmed XSS.
- The original image-steganography algorithm uses educational repeating-key XOR, not authenticated encryption.
- A local reference inventory does not prove link reachability or contact validity.
- Do not share real personal information, secrets or unredacted research data.

## Roadmap

- Add deterministic tests for the local parsers and image workflow.
- Support validated, privacy-conscious JSON report formats.
- Add local evidence visualizations and improved comparison of saved observations.
- Continue aligning research documentation with the exact software version.

## Maintainer and attribution

**Abhishek Jyant** — cybersecurity researcher and repository maintainer. [GitHub profile](https://github.com/2002ABHISHEK).

Original Scorpion source and screenshot credit SANTOSHI. Those credits are retained; see [ATTRIBUTION.md](ATTRIBUTION.md) and [NOTICE.md](NOTICE.md).

## License

**MIT License** — see [LICENSE](LICENSE). MIT applies to code for which the licensor holds rights. Original materials remain subject to their original credits and conditions.

<div align="center">

**Document carefully. Interpret evidence responsibly. Build reproducibly.**

</div>
