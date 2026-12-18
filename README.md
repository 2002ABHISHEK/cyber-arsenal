<p align="center"><img src="banner.svg" width="100%" alt="CYBER//ARSENAL"></p>

# CYBER//ARSENAL — Signal & Evidence Command Center

![Python](https://img.shields.io/badge/Python-3.9%2B-2ea44f?logo=python)
![Linux](https://img.shields.io/badge/Linux-Kali%20%7C%20Parrot-111111?logo=linux)
![MIT](https://img.shields.io/badge/License-MIT-brightgreen)

One clone. One Linux command center. Four local-first modules.

## Quick start

```bash
sudo apt install -y git python3 python3-venv
git clone https://github.com/2002ABHISHEK/cyber-arsenal.git
cd cyber-arsenal
bash install.sh
bash run.sh
```

Private repositories require authenticated GitHub access. The installer creates a local virtual environment; the scripts do not invoke sudo.

## Command reference

```bash
bash run.sh scorpion sample.html --json-output scorpion-report.json
bash run.sh xssleuth sample.html --marker REVIEW_MARKER --json-output reflection.json
bash run.sh reconspectre sample-report.json
bash run.sh imageencodex
```

The consolidated edition reviews saved local HTML and JSON reports and runs the local image steganography menu. It does not perform external network scans. Synthetic sample files are included.

## Modules and original interfaces

### [SCORPION-X](SCORPION_X.md)

![SCORPION-X custom banner](scorpion-x-banner.svg)

Web reconnaissance & public contact OSINT. [Individual GitHub repository](https://github.com/2002ABHISHEK/scorpion-x).

![Original Scorpion terminal banner](scorpion-terminal.webp)


### [ReconSpectre](RECONSPECTRE.md)

![ReconSpectre custom banner](reconspectre-banner.svg)

Hybrid reconnaissance & attack-surface research. [Individual GitHub repository](https://github.com/2002ABHISHEK/reconspectre).

![Startup banner](recon-banner.webp)


### [ImageEncodeX](PIXELCIPHER_X.md)

![ImageEncodeX custom banner](pixelcipher-x-banner.svg)

Keyed image steganography demo. [Individual GitHub repository](https://github.com/2002ABHISHEK/pixelcipher-x).

![ImageEncodeX menu](imageencodex-terminal.webp)


### [XSSleuth++](XSSLEUTH_X.md)

![XSSleuth++ custom banner](xssleuth-x-banner.svg)

Reflected-XSS research & context hints. [Individual GitHub repository](https://github.com/2002ABHISHEK/xssleuth-x).

Original XSSleuth++ ASCII banner and supplied source are included in the CLI.

## Research

- [ReconSpectre journal publication](https://www.ijset.in/reconspectre-a-research-integrated-hybrid-reconnaissance-framework-for-empirical-attack-surface-measurement/)
- [ReconSpectre DOI](https://doi.org/10.5281/zenodo.18139609)
- [Additional supplied PDF publication](https://csjournals.com/IJITKM/PDF%2017-2/1.%20Abhi.pdf) — project association not independently verified.

## License and authorization

MIT license — [LICENSE](LICENSE). Read [NOTICE.md](NOTICE.md) for provenance, including the original Scorpion attribution. Original screenshots were provided by the author. XSSleuth++ uses reflection heuristics; reports are not confirmed vulnerabilities. ImageEncodeX's repeating-key XOR is educational, not safe for confidential messages. Only assess hosts you own or are explicitly authorized to test.
