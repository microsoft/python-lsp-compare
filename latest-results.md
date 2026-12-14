# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261214T060544Z.json`

- Generated at: 20261214T060544Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.4.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.4.0/ty-x86_64-unknown-linux-gnu/ty |
| Pyrefly | 1.5.3 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
| pylsp-mypy | 1.15.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pylsp-mypy/venv/bin/pylsp |

## Server Notes

- **Pyright**: Requires Node.js to be installed.
- **Pyrefly**: Installed from PyPI into an isolated venv because GitHub release binaries are no longer published.
- **pylsp-mypy**: Uses python-lsp-server (pylsp) with the pylsp-mypy plugin.
- **pylsp-mypy**: LSP features like hover and completion are provided by pylsp/jedi, not mypy.
- **pylsp-mypy**: mypy contributes diagnostics only.


## Overview

| Server | Success | Benchmarks | Wall clock ms | Avg measured ms | Measured requests | Non-empty % | Failed points |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 6 | 2141.06 | 2.58 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | no | 8 | 3740.33 | 3.19 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 6 | 23604.55 | 31.98 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 6 | 161843.27 | 228.97 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 270.20 | 2.50 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 446.01 | 3.86 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 2753.84 | 41.06 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 5596.64 | 62.28 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 1.18 | 1.45 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 2.73 | 7.08 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 4.17 | 6.71 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 83.20 | 209.68 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.14 | 0.15 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.86 | 1.19 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.03 | 1.32 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 118.91 | 122.67 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.29 | 0.33 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 0.63 | 0.67 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 2.48 | 2.75 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 8.68 | 10.25 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 13.71 | 34.44 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 180.14 | 271.79 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.77 | 2.85 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.42 | 2.52 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 19.86 | 23.14 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 106.18 | 111.04 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 115.97 | 0.70 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 148.99 | 1.34 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 992.85 | 9.81 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 4724.91 | 101.86 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.73 | 4.24 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 3.08 | 5.42 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 3.38 | 5.30 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 91.08 | 232.75 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.11 | 0.13 | 100% | 46.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.38 | 0.44 | 100% | 57.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.51 | 1.61 | 100% | 298.00 | +241.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 102.16 | 104.27 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.08 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.26 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 0.60 | 0.65 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.82 | 0.91 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.38 | 2.74 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 17.54 | 19.36 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 157.52 | 198.76 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.36 | 0.41 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 1.05 | 1.09 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 27.50 | 32.87 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 157.93 | 161.29 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 357.49 | 3.77 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 493.46 | 5.23 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 5802.32 | 51.87 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 5061.32 | 85.04 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.13 | 3.81 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 11.65 | 14.55 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 40.16 | 55.35 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 55.38 | 185.18 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.12 | 0.15 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.45 | 0.52 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 3.32 | 5.53 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 125.99 | 127.92 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.09 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.23 | 0.29 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 0.63 | 0.68 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 2.94 | 2.96 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 7.30 | 11.42 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 12.01 | 12.52 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 140.81 | 147.41 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 195.22 | 228.65 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.28 | 2.45 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 4.13 | 5.54 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 8.08 | 13.57 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 117.59 | 126.84 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 308.16 | 1.33 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 236.64 | 1.76 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 2587.74 | 34.91 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 4504.94 | 55.63 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.77 | 6.10 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.26 | 6.05 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 13.70 | 17.46 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 42.06 | 84.62 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.20 | 0.24 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.67 | 0.72 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 1.35 | 2.49 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 190.84 | 193.04 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.10 | 0.11 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.15 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.32 | 0.40 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 0.66 | 0.71 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 2.72 | 4.04 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 3.76 | 5.05 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 22.27 | 22.46 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 93.07 | 119.76 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1.36 | 2.98 | 100% | 2249.00 | +1356.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.48 | 2.53 | 100% | 951.00 | +58.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 22.31 | 22.68 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 66.12 | 77.33 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 789.52 | 2.63 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 928.18 | 2.97 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 10436.59 | 47.89 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 138910.70 | 1011.12 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 5.24 | 20.54 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 7.47 | 9.59 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 36.10 | 56.14 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 84.22 | 88.34 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.11 | 0.12 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.18 | 0.43 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.33 | 0.41 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 1895.75 | 1957.80 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.11 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.26 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 1446.22 | 1612.50 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 1.62 | 1.82 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 3.06 | 3.77 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 5.12 | 7.25 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 7.06 | 16.71 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 2.27 | 6.03 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 2.39 | 2.44 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 197.67 | 216.31 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | no | 1627.79 | 1709.90 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 202.24 | 2.05 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 279.55 | 3.58 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 1031.21 | 6.33 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 3044.76 | 57.92 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 3.07 | 5.18 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 4.22 | 6.83 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 8.25 | 10.59 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 55.21 | 119.82 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | -19.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.15 | 0.18 | 100% | 217.00 | +191.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.35 | 0.41 | 100% | 26.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 20.29 | 41.00 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 0.73 | 1.10 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 0.79 | 0.87 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 3.31 | 4.74 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 14.58 | 26.62 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 2.35 | 4.64 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 3.36 | 3.98 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 3.59 | 4.80 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 50.70 | 55.05 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261214T060544Z.json) | yes | 1.77 | 1.82 | 100% | 1555.00 | +1135.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 3.86 | 11.53 | 100% | 2884.00 | +2464.00 | pass |
| [Pyright](latest-results/pyright-20261214T060544Z.json) | yes | 23.91 | 27.15 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261214T060544Z.json) | yes | 148.82 | 155.97 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | no | 93.81 | 0.18 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.57 | 0.72 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.11 | 0.11 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.10 | 0.10 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.13 | 0.17 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 0.24 | 0.61 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 1211.14 | 16.10 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 5.79 | 6.26 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 38.85 | 42.26 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261214T060544Z.json) | yes | 3.67 | 3.77 | 100% | 75.00 | 0.00 | pass |
