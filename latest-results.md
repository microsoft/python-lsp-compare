# Python LSP Benchmark Comparison

Generated from `results/bench-servers/summary-20261219T060247Z.json`

- Generated at: 20261219T060247Z
- Config: `github-releases`
- Servers: pyrefly, pylsp-mypy
- Baseline server: Pyrefly (pyrefly)
- Benchmarks: data_science, django, pandas, sqlalchemy, transformers, tsp_core, tsp_semantic, web

## Server Versions

| Server | Version | Source |
| --- | --- | --- |
| Pyrefly | 1.5.3 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pyrefly/venv/bin/pyrefly |
| pylsp-mypy | 1.15.0 | /home/runner/work/python-lsp-compare/python-lsp-compare/.python-lsp-compare/servers/pylsp-mypy/venv/bin/pylsp |

## Server Notes

- **Pyrefly**: Installed from PyPI into an isolated venv because GitHub release binaries are no longer published.
- **pylsp-mypy**: Uses python-lsp-server (pylsp) with the pylsp-mypy plugin.
- **pylsp-mypy**: LSP features like hover and completion are provided by pylsp/jedi, not mypy.
- **pylsp-mypy**: mypy contributes diagnostics only.


## Overview

| Server | Success | Benchmarks | Wall clock ms | Avg measured ms | Measured requests | Non-empty % | Failed points |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | no | 8 | 6002.40 | 7.53 | 205 | 97% | 2 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 6 | 200732.78 | 264.04 | 150 | 80% | 5 |

*Wall clock ms includes server startup, warmup iterations, and shutdown — but excludes one-time environment creation and dependency installation.*

## Benchmark: data_science

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 575.69 | 5.18 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 6549.39 | 88.21 | 5 | 25 | 80% | 1 |

### dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 3.76 | 5.93 | 100% | 250.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 134.27 | 285.78 | 100% | 188.00 | -62.00 | pass |

### dataframe describe hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1.60 | 2.39 | 100% | 7910.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 156.13 | 157.08 | 100% | 4134.00 | -3776.00 | pass |

### summarize definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.53 | 1.75 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 0.93 | 1.09 | 100% | 1.00 | 0.00 | pass |

### edit array then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 4.04 | 4.35 | 0% | 0.00 | -168.00 | fail (10) |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 16.77 | 38.41 | 100% | 168.00 | 0.00 | pass |

### edit array then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 3.22 | 4.66 | 100% | 2546.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 145.68 | 146.43 | 100% | 5662.00 | +3116.00 | pass |

### Result Differences

- dataframe completion: result differences detected (188.00, 250.00).
- dataframe describe hover: result differences detected (4134.00, 7910.00).
- edit array then complete (edit+completion): result differences detected (0.00, 168.00).
- edit array then hover (edit+hover): result differences detected (2546.00, 5662.00).

## Benchmark: django

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 183.66 | 2.00 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 6304.66 | 136.31 | 5 | 25 | 100% | 0 |

### queryset completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 3.00 | 5.34 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 127.84 | 339.96 | 100% | 2.00 | -13.00 | pass |

### queryset filter hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.91 | 2.40 | 100% | 298.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 137.04 | 137.78 | 100% | 57.00 | -241.00 | pass |

### model definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.17 | 0.20 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 0.84 | 0.90 | 100% | 1.00 | 0.00 | pass |

### edit queryset then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 2.26 | 5.02 | 100% | 104.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 204.85 | 244.29 | 100% | 143.00 | +39.00 | pass |

### edit queryset then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 3.63 | 3.78 | 100% | 858.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 210.98 | 213.61 | 100% | 71.00 | -787.00 | pass |

### Result Differences

- queryset completion: result differences detected (15.00, 2.00).
- queryset filter hover: result differences detected (298.00, 57.00).
- edit queryset then complete (edit+completion): result differences detected (104.00, 143.00).
- edit queryset then hover (edit+hover): result differences detected (71.00, 858.00).

## Benchmark: pandas

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 484.99 | 5.49 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 6480.07 | 112.17 | 5 | 25 | 100% | 0 |

### report dataframe completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1.72 | 5.64 | 100% | 16.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 51.26 | 69.24 | 100% | 6.00 | -10.00 | pass |

### dataframe groupby hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 3.86 | 4.45 | 100% | 2759.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 162.01 | 163.41 | 100% | 301.00 | -2458.00 | pass |

### build report definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 0.89 | 0.95 | 100% | 1.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 2.31 | 2.94 | 100% | 1.00 | 0.00 | pass |

### edit dataframe then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 15.23 | 25.46 | 100% | 274.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 186.75 | 188.83 | 100% | 441.00 | +167.00 | pass |

### edit dataframe then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 4.34 | 10.43 | 100% | 943.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 159.96 | 160.96 | 100% | 232.00 | -711.00 | pass |

### Result Differences

- report dataframe completion: result differences detected (16.00, 6.00).
- dataframe groupby hover: result differences detected (2759.00, 301.00).
- edit dataframe then complete (edit+completion): result differences detected (274.00, 441.00).
- edit dataframe then hover (edit+hover): result differences detected (232.00, 943.00).

## Benchmark: sqlalchemy

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 448.88 | 2.43 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 5848.71 | 88.71 | 5 | 25 | 60% | 2 |

### query completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1.74 | 6.22 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 115.23 | 224.58 | 100% | 1.00 | -14.00 | pass |

### sessionmaker hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1.08 | 1.15 | 100% | 15239.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 263.51 | 270.36 | 100% | 10498.00 | -4741.00 | pass |

### mapped class definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.24 | 0.28 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 0.82 | 0.85 | 100% | 1.00 | 0.00 | pass |

### edit query then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 6.92 | 18.42 | 100% | 40.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 31.87 | 35.42 | 0% | 0.00 | -40.00 | fail (10) |

### edit session then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 2.16 | 2.83 | 100% | 2249.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 32.11 | 34.56 | 0% | 0.00 | -2249.00 | fail (10) |

### Result Differences

- query completion: result differences detected (1.00, 15.00).
- sessionmaker hover: result differences detected (10498.00, 15239.00).
- edit query then complete (edit+completion): result differences detected (0.00, 40.00).
- edit session then hover (edit+hover): result differences detected (0.00, 2249.00).

## Benchmark: transformers

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1301.59 | 3.26 | 5 | 25 | 80% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 171590.99 | 1076.78 | 5 | 25 | 40% | 2 |

### classifier pipeline completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 6.32 | 24.31 | 100% | 15.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 116.42 | 124.88 | 100% | 2.00 | -13.00 | pass |

### pipeline hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.14 | 0.16 | 100% | 48.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 2077.79 | 2145.58 | 0% | 0.00 | -48.00 | fail (10) |

### auto tokenizer definition

Method: `textDocument/definition`

| Server | Success | Mean ms | P95 ms | Non-empty % | Definitions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.17 | 0.19 | 100% | 1.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 1425.49 | 1545.82 | 100% | 1.00 | 0.00 | pass |

### edit prediction then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 3.02 | 3.38 | 0% | 0.00 | 0.00 | pass |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 7.60 | 27.60 | 0% | 0.00 | 0.00 | pass |

### edit tokenizer then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 2.10 | 7.48 | 100% | 33.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | no | 1761.19 | 1852.97 | 0% | 0.00 | -33.00 | fail (10) |

### Result Differences

- classifier pipeline completion: result differences detected (15.00, 2.00).
- pipeline hover: result differences detected (0.00, 48.00).
- edit tokenizer then hover (edit+hover): result differences detected (0.00, 33.00).

## Benchmark: tsp_core

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | no | 238.11 | 0.28 | 8 | 40 | 100% | 2 |

### builtins semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.89 | 1.02 | 100% | 30.00 | 0.00 | pass |

### builtin int computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.16 | 0.18 | 100% | 7.00 | 0.00 | pass |

### list declared type

Method: `typeServer/getDeclaredType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.21 | 0.27 | 100% | 7.00 | 0.00 | pass |

### generic specialization computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.19 | 0.23 | 100% | 7.00 | 0.00 | pass |

### stdlib path computed type

Method: `typeServer/getComputedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.21 | 0.31 | 100% | 7.00 | 0.00 | pass |

### function argument expected type

Method: `typeServer/getExpectedType`

| Server | Success | Mean ms | P95 ms | Non-empty % | Results found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.23 | 0.25 | 100% | 7.00 | 0.00 | pass |

## Benchmark: tsp_semantic

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 2485.04 | 68.42 | 3 | 15 | 100% | 0 |

### django semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 23.83 | 50.34 | 100% | 126.00 | 0.00 | pass |

### transformers semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 127.82 | 136.20 | 100% | 74.00 | 0.00 | pass |

### stdlib semantic tokens

Method: semantic token impl using typeServer/getComputedType

| Server | Success | Mean ms | P95 ms | Non-empty % | Semantic tokens found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 53.60 | 59.27 | 100% | 75.00 | 0.00 | pass |

## Benchmark: web

| Server | Success | Wall clock ms | Avg measured ms | Points | Measured requests | Non-empty % | Failed points |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 284.44 | 1.90 | 5 | 25 | 100% | 0 |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 3958.95 | 82.06 | 5 | 25 | 100% | 0 |

### request args completion

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 5.80 | 11.27 | 100% | 276.60 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 63.17 | 114.04 | 100% | 1.00 | -275.60 | pass |

### client session hover

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.40 | 1.05 | 100% | 217.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 72.03 | 139.95 | 100% | 359.00 | +142.00 | pass |

### client references

Method: `textDocument/references`

| Server | Success | Mean ms | P95 ms | Non-empty % | References found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.36 | 0.42 | 100% | 2.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 3.37 | 4.21 | 100% | 2.00 | 0.00 | pass |

### edit response then complete (edit+completion)

Method: `textDocument/completion`

| Server | Success | Mean ms | P95 ms | Non-empty % | Completions found | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 1.98 | 4.57 | 100% | 57.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 73.51 | 73.85 | 100% | 57.00 | 0.00 | pass |

### edit response then hover (edit+hover)

Method: `textDocument/hover`

| Server | Success | Mean ms | P95 ms | Non-empty % | Hover length | Delta vs Pyrefly | Validation |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Pyrefly](latest-results/pyrefly-20261219T060247Z.json) | yes | 0.96 | 1.02 | 100% | 2884.00 | 0.00 | pass |
| [pylsp-mypy](latest-results/pylsp-mypy-20261219T060247Z.json) | yes | 198.20 | 198.99 | 100% | 880.00 | -2004.00 | pass |

### Result Differences

- request args completion: result differences detected (1.00, 276.60).
- client session hover: result differences detected (217.00, 359.00).
- edit response then hover (edit+hover): result differences detected (2884.00, 880.00).
