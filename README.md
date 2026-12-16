# Citro
This repository holds a collection of skills and configs for an AI agent named *Citro*.
Citro is designed to be an expert collaborator on all 3DS software related projects, including
development of original homebrew applications, modifying firmware code, and reverse engineering
existing titles.

## Usage
The agent config is primarily designed for the
[Hermes harness](https://github.com/NousResearch/hermes-agent) by Nous Research.
However, the `skills` folder should be easy to port to other harnesses. Try cloning the
repo and asking an agent from your harness of choice to copy the skills into itself.

## Licenses
All original contents from this repo are released under the GPL v3. However, some parts
have been sourced or forked from elsewhere and are released under their own licenses.
For the following skills under `skills/reverse-engineering`:

| Skill                    | Source                                                                                        |  License   |
| :----------------------- | :-------------------------------------------------------------------------------------------- | :--------: |
| `ghidra`                 | Forked from [Trail of Bits](https://github.com/trailofbits/skills-curated)' `ghidra-headless` | Apache 2.0 |
| `nintendo-3ds-internals` | Indexes the contents of [3dbrew Wiki](https://www.3dbrew.org)                                 |     ?      |
