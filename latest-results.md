# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261221T060419Z.json`

- Generated at: 20261221T060419Z
- Config: `github-releases`
- Servers: pyright, ty, pyrefly, pylsp-mypy
- Baseline server: Pyright (pyright)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, web, tsp_core, tsp_semantic

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyright | 1.1.414 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyright/1.1.414/package/dist/pyright-langserver.js |
| Ty | 1.5.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/ty/1.5.0/ty-x86_64-unknown-linux-gnu/ty |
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
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 6 | 1852.37 | 2.29 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | no | 8 | 3745.24 | 3.13 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 6 | 23242.91 | 32.21 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 6 | 166189.92 | 226.37 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 236.91 | 2.02 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 433.11 | 3.75 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 2699.39 | 40.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 4519.26 | 62.39 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 1.14 | 1.37 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 2.46 | 4.69 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 3.95 | 6.86 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 91.82 | 191.11 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.12 | 0.13 | 100% | 4232.00 | +213.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.98 | 1.22 | 100% | 7910.00 | +3891.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 1.01 | 1.21 | 100% | 4019.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 113.13 | 114.79 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.08 | 0.08 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.28 | 0.36 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 0.55 | 0.61 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 2.37 | 2.51 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 6.73 | 8.77 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 13.24 | 33.66 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 177.09 | 245.09 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1.99 | 3.04 | 100% | 2546.00 | +2268.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.03 | 2.08 | 100% | 267.00 | -11.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 18.14 | 19.48 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 104.05 | 105.61 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 116.50 | 0.54 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 134.58 | 1.14 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 1008.55 | 9.61 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 4529.92 | 100.16 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.86 | 2.45 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.70 | 4.95 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 3.19 | 4.85 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 99.85 | 271.93 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.09 | 0.11 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.13 | 0.17 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.33 | 0.38 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 100.51 | 103.04 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.10 | 0.12 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.25 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 0.60 | 0.63 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.89 | 0.93 | 100% | 104.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 1.93 | 2.34 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 18.23 | 21.69 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 149.64 | 194.52 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.71 | 1.75 | 100% | 858.00 | +775.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.92 | 0.95 | 100% | 100.00 | +17.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 26.05 | 30.53 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 150.19 | 152.31 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 334.42 | 3.35 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 457.78 | 4.60 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 5640.11 | 47.10 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 4874.58 | 81.31 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 2.46 | 4.24 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 10.31 | 13.22 | 100% | 1000.00 | +728.80 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 34.71 | 50.50 | 100% | 6.00 | -265.20 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 55.92 | 190.61 | 100% | 271.20 | 0.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.11 | 0.13 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.61 | 0.69 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1.27 | 1.55 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 120.26 | 121.47 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.08 | 0.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.24 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 0.57 | 0.62 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 7.64 | 11.93 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 10.69 | 11.80 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 136.56 | 142.17 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 172.62 | 210.26 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 1.82 | 1.87 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 5.28 | 5.63 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 6.09 | 7.78 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 114.44 | 116.34 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 240.50 | 1.51 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 330.16 | 2.06 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 2537.91 | 33.41 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 4162.78 | 55.85 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1.34 | 4.51 | 100% | 15.00 | +14.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.09 | 5.61 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 12.48 | 17.83 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 48.82 | 106.74 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.15 | 0.19 | 100% | 10621.00 | +42.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 1.40 | 2.10 | 100% | 10579.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 2.08 | 4.49 | 100% | 15239.00 | +4660.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 185.49 | 190.06 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.08 | 0.09 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.27 | 0.32 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 0.65 | 0.69 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.88 | 0.93 | 100% | 40.00 | +2.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 3.13 | 4.34 | 100% | 23.00 | -15.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 22.08 | 22.68 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 86.90 | 111.53 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.13 | 2.16 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 5.85 | 11.21 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 22.22 | 23.43 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 65.99 | 78.38 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 887.55 | 1.80 | 5 | 25 | 80% | 0 |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 595.47 | 2.62 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 10371.56 | 57.03 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 145249.00 | 1006.11 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 4.59 | 18.02 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 6.52 | 8.44 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 38.37 | 58.48 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 81.44 | 89.62 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.16 | 0.30 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.16 | 0.41 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.25 | 0.30 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 1876.19 | 1941.64 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.10 | 0.11 | 100% | 1.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.11 | 0.13 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.25 | 0.31 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 1388.84 | 1483.10 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 1.61 | 1.77 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 3.26 | 12.43 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 3.50 | 4.47 | 100% | 23.00 | +23.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 5.06 | 9.79 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.88 | 1.81 | 100% | 33.00 | +3.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.81 | 2.87 | 100% | 7.00 | -23.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 241.22 | 332.98 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | no | 1682.48 | 1746.55 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 187.14 | 1.81 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 287.17 | 3.71 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 985.39 | 6.05 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 2854.38 | 52.37 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 3.07 | 5.31 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 3.73 | 6.32 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 10.71 | 15.68 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 40.41 | 91.10 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.09 | 0.10 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.32 | 0.37 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 4.82 | 5.92 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 6.99 | 11.34 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 0.48 | 0.56 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.50 | 1.57 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 0.81 | 0.91 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 1.79 | 2.08 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1.19 | 2.24 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 2.85 | 3.26 | 100% | 225.00 | +20.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 3.35 | 4.29 | 100% | 205.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 54.31 | 55.44 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1.33 | 2.05 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261221T060419Z.json) | yes | 1.59 | 1.61 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261221T060419Z.json) | yes | 23.00 | 25.75 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261221T060419Z.json) | yes | 158.37 | 204.27 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | no | 92.84 | 0.18 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.55 | 0.69 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.09 | 0.11 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.14 | 0.16 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.10 | 0.10 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.23 | 0.53 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 0.10 | 0.11 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 1263.49 | 16.95 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 6.61 | 9.48 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 40.71 | 45.50 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261221T060419Z.json) | yes | 3.52 | 3.60 | 100% | 75.00 | 0.00 | pass |
