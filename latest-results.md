# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261211T060357Z.json`

- Generated at: 20261211T060357Z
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
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 6 | 3126.69 | 3.82 | 150 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | no | 8 | 5697.09 | 5.25 | 205 | 97% | 2 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 6 | 39207.34 | 75.59 | 150 | 97% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 6 | 259851.01 | 357.06 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 376.27 | 3.63 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 651.05 | 5.30 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 5010.97 | 86.68 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 7536.35 | 105.34 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 1.79 | 2.08 | 100% | 223.00 | +22.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.35 | 5.04 | 100% | 250.00 | +49.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 7.32 | 13.15 | 100% | 201.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 189.59 | 312.56 | 100% | 188.00 | -13.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.27 | 0.29 | 100% | 4232.00 | +213.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 1.14 | 1.40 | 100% | 4019.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.42 | 3.12 | 100% | 7910.00 | +3891.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 172.66 | 174.51 | 100% | 4134.00 | +115.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.40 | 0.47 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 1.06 | 1.09 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 4.57 | 5.11 | 0% | 0.00 | -168.00 | fail (10) |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 11.86 | 13.63 | 100% | 168.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 17.27 | 37.62 | 100% | 168.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 388.89 | 525.67 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 4.07 | 4.12 | 100% | 267.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 4.27 | 4.36 | 100% | 2546.00 | +2268.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 35.63 | 43.43 | 100% | 278.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 158.82 | 160.20 | 100% | 5662.00 | +5384.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 201.00, 223.00, 250.00).
- dataframe describe hover: result differences detected (4019.00, 4134.00, 4232.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 267.00, 278.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 221.82 | 1.99 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 193.27 | 2.13 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 1461.95 | 14.09 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 7282.86 | 161.70 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 3.14 | 4.37 | 100% | 15.00 | +5.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 4.42 | 7.60 | 100% | 262.00 | +252.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 4.75 | 7.75 | 100% | 10.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 181.38 | 520.73 | 100% | 2.00 | -8.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.18 | 0.19 | 100% | 46.00 | -11.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.43 | 0.83 | 100% | 298.00 | +241.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.54 | 0.61 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 150.44 | 153.81 | 100% | 57.00 | 0.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.16 | 0.17 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.35 | 0.42 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.55 | 1.01 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 1.07 | 1.09 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 3.36 | 3.60 | 100% | 104.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 3.69 | 4.46 | 100% | 104.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 25.65 | 28.72 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 240.84 | 274.68 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 1.83 | 1.86 | 100% | 100.00 | +17.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.84 | 3.64 | 100% | 858.00 | +775.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 39.14 | 45.74 | 100% | 83.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 234.75 | 235.97 | 100% | 71.00 | -12.00 | pass |

### Result Differences

- queryset completion: result differences detected (10.00, 15.00, 2.00, 262.00).
- queryset filter hover: result differences detected (298.00, 46.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (100.00, 71.00, 83.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 523.57 | 5.44 | 5 | 25 | 100% | 0 |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 713.66 | 7.75 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 7488.90 | 138.40 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 11154.37 | 180.29 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 3.56 | 6.04 | 100% | 16.00 | -255.20 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 18.10 | 22.03 | 100% | 1000.00 | +728.80 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 83.85 | 276.75 | 100% | 271.20 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 110.06 | 281.69 | 100% | 6.00 | -265.20 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.24 | 0.27 | 100% | 329.00 | -21.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.75 | 0.84 | 100% | 350.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 4.60 | 5.91 | 100% | 2759.00 | +2409.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 190.50 | 194.30 | 100% | 301.00 | -49.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.17 | 0.18 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.45 | 0.51 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 1.04 | 1.09 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.71 | 2.94 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 8.94 | 9.37 | 100% | 274.00 | -166.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 16.42 | 17.43 | 100% | 448.00 | +8.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 215.38 | 217.17 | 100% | 441.00 | +1.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 801.00 | 1244.12 | 100% | 440.00 | 0.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 3.85 | 4.01 | 100% | 4441.00 | +149.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 7.38 | 12.28 | 100% | 943.00 | -3349.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 15.38 | 19.04 | 100% | 4292.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 175.00 | 181.33 | 100% | 232.00 | -4060.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (1000.00, 16.00, 271.20, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00, 329.00, 350.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 440.00, 441.00, 448.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 4292.00, 4441.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 340.37 | 2.56 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 508.06 | 3.76 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 3846.70 | 52.45 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 6794.82 | 93.14 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 3.05 | 8.06 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 3.86 | 6.72 | 100% | 15.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 18.04 | 21.81 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 91.06 | 166.03 | 100% | 1.00 | 0.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.37 | 0.39 | 100% | 10621.00 | +42.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 1.24 | 1.31 | 100% | 15239.00 | +4660.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 1.47 | 1.93 | 100% | 10579.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 299.20 | 304.22 | 100% | 10498.00 | -81.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.19 | 0.20 | 100% | 2.00 | +1.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.29 | 0.30 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.41 | 0.45 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 1.11 | 1.27 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 5.10 | 5.75 | 100% | 23.00 | -15.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 5.70 | 10.39 | 100% | 40.00 | +2.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 37.57 | 38.97 | 0% | 0.00 | -38.00 | fail (10) |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 138.67 | 177.03 | 100% | 38.00 | 0.00 | pass |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 4.11 | 4.14 | 100% | 951.00 | +58.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 7.70 | 18.74 | 100% | 2249.00 | +1356.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 36.74 | 37.58 | 0% | 0.00 | -893.00 | fail (10) |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 103.64 | 114.12 | 100% | 893.00 | 0.00 | pass |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 10579.00, 10621.00, 15239.00).
- mapped class definition: result differences detected (1.00, 2.00).
- edit query then complete (edit+completion): result differences detected (0.00, 23.00, 38.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00, 893.00, 951.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 1174.72 | 3.79 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 1407.98 | 4.36 | 5 | 25 | 80% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 16187.78 | 110.81 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 226018.87 | 1542.90 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 6.60 | 25.58 | 100% | 15.00 | -108.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 9.94 | 12.80 | 100% | 788.00 | +665.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 54.08 | 82.99 | 100% | 123.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 143.56 | 154.87 | 100% | 2.00 | -121.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.23 | 0.31 | 100% | 7.00 | -27.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.25 | 0.50 | 100% | 48.00 | +14.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.48 | 0.53 | 100% | 34.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 2883.09 | 2945.48 | 0% | 0.00 | -34.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.19 | 0.21 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.22 | 0.26 | 100% | 1.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.45 | 0.50 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 2082.17 | 2145.74 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 2.64 | 2.91 | 0% | 0.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 4.37 | 5.01 | 100% | 23.00 | +23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 7.43 | 15.74 | 0% | 0.00 | 0.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 7.70 | 9.34 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 4.22 | 4.85 | 100% | 7.00 | -23.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 7.28 | 16.15 | 100% | 33.00 | +3.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 491.33 | 539.95 | 100% | 30.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | no | 2603.03 | 2648.27 | 0% | 0.00 | -30.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (123.00, 15.00, 2.00, 788.00).
- pipeline hover: result differences detected (0.00, 34.00, 48.00, 7.00).
- edit prediction then complete (edit+completion): result differences detected (0.00, 23.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 30.00, 33.00, 7.00).

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 299.85 | 3.18 | 5 | 25 | 100% | 0 |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 421.93 | 5.10 | 5 | 25 | 100% | 0 |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 1545.58 | 9.22 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 4729.22 | 100.91 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 4.60 | 7.98 | 100% | 14.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 6.30 | 9.77 | 100% | 497.00 | +483.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 10.93 | 12.35 | 100% | 276.60 | +262.60 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 68.63 | 115.68 | 100% | 1.00 | -13.00 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 0.17 | 0.19 | 100% | 7.00 | -19.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.51 | 0.57 | 100% | 26.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 4.01 | 6.20 | 100% | 217.00 | +191.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 112.14 | 245.49 | 100% | 359.00 | +333.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 0.81 | 0.95 | 100% | 2.00 | 0.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 1.30 | 1.43 | 100% | 2.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.92 | 3.67 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 4.90 | 6.07 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 4.71 | 6.23 | 100% | 205.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 4.72 | 7.63 | 100% | 57.00 | -148.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 5.15 | 6.44 | 100% | 225.00 | +20.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 90.12 | 95.89 | 100% | 57.00 | -148.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 2.91 | 4.39 | 100% | 2884.00 | +2464.00 | pass |
| [Ty](latest-results/ty-20261211T060357Z.json) | yes | 2.95 | 2.98 | 100% | 1555.00 | +1135.00 | pass |
| [Pyright](latest-results/pyright-20261211T060357Z.json) | yes | 35.50 | 41.52 | 100% | 420.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261211T060357Z.json) | yes | 228.76 | 238.79 | 100% | 880.00 | +460.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 14.00, 276.60, 497.00).
- client session hover: result differences detected (217.00, 26.00, 359.00, 7.00).
- edit response then complete (edit+completion): result differences detected (205.00, 225.00, 57.00).
- edit response then hover (edit+hover): result differences detected (1555.00, 2884.00, 420.00, 880.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | no | 145.25 | 0.29 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.96 | 0.99 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.17 | 0.18 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.20 | 0.21 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.18 | 0.20 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.24 | 0.27 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 0.21 | 0.23 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 1845.98 | 27.57 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 15.31 | 31.12 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 61.06 | 62.82 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyright | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261211T060357Z.json) | yes | 6.32 | 6.41 | 100% | 75.00 | 0.00 | pass |
