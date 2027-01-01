# jcheng-scenarios

**简体中文** | [English](README.md)

JCHENG Robotics 生态的声明式场景库。它把机器人应用场景——环境、语义、任务条件、
能力需求、运行约束与评测指标——记录为带版本的 YAML，并用仓库内 JSON Schema 校验。
本仓库属于 SCEN 层，位于运行时依赖图之外：没有 ROS 节点、没有 DDS 域、没有设备访问、
没有任务执行器，也没有通向运动的路径。

> 状态：**实验性**，截至 2026-12-17，v0.1.1；场景目录版本保持 `0.1.0`
> （`CATALOG_VERSION`），与仓库版本解耦。当前有 `ore_sorting`、
> `reagent_transfer`、`merchandise_organizing` 以及草稿场景
> `fixed_cell_transfer` 0.1.0（In progress、Unverified）四个已登记场景；所有参数都是
> 设计声明，不是测量值。没有任何场景匹配到已验证的设备描述、被其他仓库加载
> 或被执行评测。2026-12-01 的实验室台面托盘抓放任务记录在
> `evidence/integration_20261201_reagent_pick_place/` 中关联到
> `reagent_transfer`；它是跨仓库外部证据，不是场景结果，不改变任何声明或
> 消费者状态。2026-12-17 的 `fixed_cell_transfer` 草稿仅声明定位夹具单件搬运；
> 其参数与阈值均为未验证的设计声明，站点标识仍未确认。
> 本文为英文主文档的中文对照；如有歧义，以英文版为准。

## 范围与边界

| 项 | 本仓库 |
|---|---|
| 层 | SCEN——位于 L0–L4 运行时依赖图之外（见 [`.github` `docs/repo-taxonomy.md`](https://github.com/JCHENG-Robotics/.github/blob/main/docs/repo-taxonomy.md)） |
| 输入 | `registry.yaml`、每个场景的 `scenario.yaml` 及其引用的 6 个子 profile、`schemas/` 下的 JSON Schema |
| 输出 | 通过校验的目录、确定性的文本/JSON 校验报告、生成的 `jcheng.scenario_requirements.v1` JSON 文档、只读兼容性报告、进程退出码 |
| 硬件访问 | `none`（`capability.yaml`） |
| 拥有设备 | 无。没有 `/dev/*`、串口、CAN、GPIO 或相机设备。 |
| 运动权限 | `none`；无租约、无控制路径、无运行时面 |
| 禁止 | DDS 或 ROS 2 节点、设备访问、任务执行、控制或意图发布、重复实现 applications/simulation/benchmark 的运行时行为、虚构参数或结果 |

本仓库**不是**运行时能力。没有产品仓库导入它，它不在 `ecosystem.lock.yaml` 中，
也没有通向机器人的路径。它是知识资产：输入文件，输出经过校验的声明。

## v0.1.0 定义的内容

| 组件 | 用途 |
|---|---|
| 场景注册表 | 稳定的场景 ID、版本、路径、交付与验证状态 |
| 场景 Profile | 顶层元数据、provenance、消费方列表与边界声明 |
| 环境 Profile | 坐标系、工位、区域、光照、表面与物理约束 |
| 语义 Profile | 领域类别、可观测属性、关系与禁止推断 |
| 任务规范 | 目标、前置条件、完成条件、失败条件与范围外事项 |
| 能力需求 | 抽象的设备、算法与接口需求；不构成设备声明 |
| 运行约束 | 业务、环境与风险约束，以及安全边界 |
| 评测规范 | 指标、测试层级、数据源类别与报告归属 |

事实来源 ID、内容哈希、生成的 requirements 文档与兼容性规则见
[docs/SOURCE_OF_TRUTH.md](docs/SOURCE_OF_TRUTH.md)。

完整字段模型见 [docs/SCENARIO_MODEL.md](docs/SCENARIO_MODEL.md)。层边界与消费方见
[docs/SCEN_LAYER.md](docs/SCEN_LAYER.md)。

## 仓库结构

```text
jcheng-scenarios/
├── capability.yaml            # 准入清单：SCEN 层，无硬件
├── registry.yaml              # 场景注册表（四个场景）
├── schemas/                   # 8 份带版本的 JSON Schema
├── scenarios/
│   ├── README.md              # 目录规则与候选场景政策
│   └── ore_sorting/           # 参考场景（7 份 YAML）
├── src/jcheng_scenarios/      # 加载器、Schema 校验、注册表、哈希、requirements、兼容性、CLI
├── tests/                     # 契约、Schema、注册表、CLI、内容、兼容性、边界、文档测试
├── docs/                      # 架构、分层、模型、事实来源、审计、依赖
├── evidence/                  # 仅离线脚手架证据
└── scripts/check_repo_gate.sh # 仓库门禁
```

## 环境要求

- Python 3.10 或更新版本（CI 仅针对 3.12，即 Jazzy/Ubuntu 24.04 默认工具链）。
- PyYAML 6.x 与 jsonschema 4.x；测试使用 pytest。
- 不需要 ROS 发行版、DDS 中间件、GPU 或机器人。

## 快速开始

```bash
python3 -m pip install -e '.[test]'
jcheng-scenarios validate --root .
jcheng-scenarios list --root .
jcheng-scenarios show ore_sorting --root .
jcheng-scenarios requirements ore_sorting --root . --output build/requirements.json
jcheng-scenarios compatibility ore_sorting --root . --device-capabilities build/device.json --json
python3 -m pytest -q
bash scripts/check_repo_gate.sh
```

`validate` 在遇到第一个非法文档时以非零码退出，并打印每个问题的代码、
仓库相对路径与 JSON 指针。`--json` 输出确定性报告，可用于 CI 或证据归档。

`requirements` 生成扁平化的消费方文档（标识符、内容哈希、能力 ID 与任务约束）。
`compatibility` 将其与设备能力文档做离线比对；通过不等于部署授权。

## 验证状态

| 声明 | 层级 | 状态 | 证据 |
|---|---|---|---|
| 仓库门禁、Schema 校验与链接检查 | L0 | Verified | [evidence/20261127_scaffold/gate.txt](evidence/20261127_scaffold/gate.txt) |
| 单元、注册表、CLI 与内容测试 | L1 | Verified | [evidence/20261127_scaffold/pytest.txt](evidence/20261127_scaffold/pytest.txt) |
| 三个已登记场景通过校验（3 场景、18 个 profile、0 错误） | L0 | Verified | [evidence/validation_20261129_catalog/](evidence/validation_20261129_catalog/README.md) |
| 四个已登记场景通过校验（4 场景、24 个 profile、0 错误） | L0 | Verified（2026-12-17 本地门禁） | `registry.yaml`；`tests/test_schemas.py`；`scripts/check_repo_gate.sh` |
| 草稿 `fixed_cell_transfer` 0.1.0 声明定位夹具单件搬运，不含设备标识或结果 | L1 | Verified（2026-12-17 本地测试）：所有参数仍为 `Unverified` 设计声明，站点标识未确认 | `scenarios/fixed_cell_transfer/`；`tests/test_catalog_scenarios.py` |
| requirements 文档与离线兼容性匹配 | L1 | Verified | `tests/test_requirements.py`、`tests/test_compatibility.py` |
| 被 applications、simulation 或 benchmark 加载 | L2–L4 | Not applicable | v0.1.0 没有集成 |
| 硬件执行或测量 | L5 | Not applicable | 没有设备或运动路径 |

Schema 通过不等于安全认证、设备兼容性声明或任务验收结果。限制见
[ACCEPTANCE.md](ACCEPTANCE.md)。

## 相关仓库

| 仓库 | 层 | 关系 |
|---|---|---|
| [`jcheng-interfaces`](https://github.com/JCHENG-Robotics/jcheng-interfaces) | L1 | 跨仓库契约。SCEN Schema 是本地 v1，不是契约；其他仓库消费前必须先提案。 |
| [`jcheng-system`](https://github.com/JCHENG-Robotics/jcheng-system) | L2 | 唯一运动权威。场景约束永远不能替代其租约、deadman、限位或停止锁存。 |
| [`jcheng-perception`](https://github.com/JCHENG-Robotics/jcheng-perception) | L3 | 矿石场景理解研究、Scene State Schema 与证据的来源，审计中只读引用。 |
| [`jcheng-applications`](https://github.com/JCHENG-Robotics/jcheng-applications) | L4 | 未来任务规范消费方与编排方。 |
| [`jcheng-simulation`](https://github.com/JCHENG-Robotics/jcheng-simulation) | SIM | 未来环境 Profile 消费方；本仓库不生成仿真资产。 |
| [`jcheng-benchmark`](https://github.com/JCHENG-Robotics/jcheng-benchmark) | BENCH | 未来评测规范消费方与报告归属方。 |
| `jcheng-devices` | L3 | 离线设备库；候选 Profile 与场景能力需求做离线匹配，不产生兼容性声明。 |
| [`.github`](https://github.com/JCHENG-Robotics/.github) | L0 | 治理、文档标准与仓库分类。 |

## 许可证

MIT，见 [LICENSE](LICENSE)。第三方依赖保留各自的许可证，清单见
[LICENSE-REVIEW.md](LICENSE-REVIEW.md)。

## 相关文档

- [架构](docs/ARCHITECTURE.md)
- [SCEN 层](docs/SCEN_LAYER.md)
- [场景模型](docs/SCENARIO_MODEL.md)
- [事实来源](docs/SOURCE_OF_TRUTH.md)
- [平台转向：冻结 ArmPi，转向六轴后继平台](docs/PLATFORM_PIVOT_20261128.md)
- [能力匹配](docs/CAPABILITY_MATCHING.md)
- [评测模型](docs/EVALUATION_MODEL.md)
- [编写指南](docs/AUTHORING.md)
- [资产审计](docs/ASSET_AUDIT_20261127.md)
- [依赖审查](docs/DEPENDENCY_REVIEW.md)
- [路线图](ROADMAP.md)
- [验收](ACCEPTANCE.md)
- [变更记录](CHANGELOG.md)
