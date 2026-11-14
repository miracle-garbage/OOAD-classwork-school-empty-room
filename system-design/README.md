# 校园空教室预约管理系统 · 系统分析与系统设计

本目录承接 `../user-case-analysis/` 与 `../class-analysis/`。**系统分析**部分给出逻辑包图、分层依赖规则、接口契约和 4 张核心顺序图，对应报告第 2.3～2.5 节；**系统设计**部分包含核心问题域 OOD（3.1）、人机界面设计（3.2）与控制流设计（3.3）。

## 交付内容

| 内容 | 交付物 |
| --- | --- |
| 包图模型 | `系统设计与包图.md` 第 2 节：逻辑包图、包职责、依赖约束与用况追溯；源文件为 `diagrams/package-diagram.puml` |
| 接口设计 | `接口与顺序图设计.md` 第 1 节：REST 接口、请求 / 响应、错误码、幂等、并发与内部端口 |
| 顺序图 | `接口与顺序图设计.md` 第 2 节；`diagrams/sequence-*.puml` 与已导出的 PNG / SVG |
| 问题域 OOD | `问题域设计.md`：OOD 修改、核心问题域设计类图、类间关系调整与 OOA → OOD 映射表 |
| 人机界面设计 | `人机界面设计.md`：用户任务、导航结构、关键页面线框图、交互状态与反馈、视图 / 接口映射、易用性检查 |
| 控制流设计 | `控制流设计.md`：控制流总览与分类、预约创建控制流、8 状态预约状态机、签到与释放竞争控制、异常重试与降级 |

## 文档与图号

| 编号 | 内容 | 源文件 |
| --- | --- | --- |
| 图 2-7 | 系统逻辑包图 | `diagrams/package-diagram.puml` |
| 图 2-8 | UC-03 提交预约申请 | `diagrams/sequence-uc03-submit-reservation.puml` |
| 图 2-9 | UC-06 审批预约申请 | `diagrams/sequence-uc06-approve-request.puml` |
| 图 2-10 | UC-10 签到核验 | `diagrams/sequence-uc10-check-in.puml` |
| 图 2-11 | UC-11 超时未签到自动释放 | `diagrams/sequence-uc11-auto-release.puml` |
| 图 3-1 | 核心问题域 OOD 设计类图 | `diagrams/class-diagram-ood-domain.puml` |
| 图 3-2 | 界面导航结构图 | `tools/make_wireframes.py` 生成 `diagrams/png/导航图-界面结构.png` |
| 图 3-3 | 用户端 · 空教室查询页线框图 | `tools/make_wireframes.py` 生成 |
| 图 3-4 | 用户端 · 预约申请页线框图 | `tools/make_wireframes.py` 生成 |
| 图 3-5 | 管理端 · 审批工作台线框图 | `tools/make_wireframes.py` 生成 |
| 图 3-6 | 系统控制流总览 | `diagrams/control-flow-overview.puml` |
| 图 3-7 | 预约创建控制流 | `diagrams/activity-reservation-control-flow.puml` |
| 图 3-8 | 预约状态机 | `diagrams/state-reservation.puml` |
| 图 3-9 | 签到与超时释放的竞争控制流 | `diagrams/activity-checkin-release-race.puml` |

建议阅读顺序：先看 `系统设计与包图.md` 的包边界与依赖规则，再看 `接口与顺序图设计.md` 的接口契约和核心交互；随后看 `问题域设计.md`，了解领域类在 OOD 阶段如何收敛职责、补齐设计信息；最后看 `人机界面设计.md` 与 `控制流设计.md`，把页面、接口、事务、状态机和并发控制串起来。

## 重新渲染

在项目根目录执行 PlantUML 部分：

```bash
# 系统分析：包图与顺序图
java -jar class-analysis/tools/plantuml.jar -charset UTF-8 -tpng -o png system-design/diagrams/package-diagram.puml
java -jar class-analysis/tools/plantuml.jar -charset UTF-8 -tsvg -o svg system-design/diagrams/package-diagram.puml
java -jar class-analysis/tools/plantuml.jar -charset UTF-8 -tpng -o png system-design/diagrams/sequence-*.puml
java -jar class-analysis/tools/plantuml.jar -charset UTF-8 -tsvg -o svg system-design/diagrams/sequence-*.puml

# 系统设计：OOD 类图
java -jar class-analysis/tools/plantuml.jar \
  -charset UTF-8 \
  -tpng -o png system-design/diagrams/class-diagram-ood-domain.puml
java -jar class-analysis/tools/plantuml.jar \
  -charset UTF-8 \
  -tsvg -o svg system-design/diagrams/class-diagram-ood-domain.puml

# 系统设计：控制流与状态机
java -jar class-analysis/tools/plantuml.jar \
  -charset UTF-8 -tpng -o png \
  system-design/diagrams/control-flow-overview.puml \
  system-design/diagrams/activity-reservation-control-flow.puml \
  system-design/diagrams/state-reservation.puml \
  system-design/diagrams/activity-checkin-release-race.puml
java -jar class-analysis/tools/plantuml.jar \
  -charset UTF-8 -tsvg -o svg \
  system-design/diagrams/control-flow-overview.puml \
  system-design/diagrams/activity-reservation-control-flow.puml \
  system-design/diagrams/state-reservation.puml \
  system-design/diagrams/activity-checkin-release-race.puml
```

界面图由 Pillow 脚本生成（逻辑坐标 880～980px，2 倍输出）：

```bash
cd system-design
python3 tools/make_wireframes.py
```

图 3-1 使用 Graphviz 的 `dot` 布局和 `skinparam linetype ortho` 正交走线；没有 Graphviz 时可追加 `-Playout=smetana` 作为后备，但布局会不同。顺序图、包图、OOD 类图与控制流图均使用 `Noto Sans CJK SC` 字体，避免中文在 PNG / SVG 中显示为方块；线框图脚本使用同一字体的第 2 号索引（SC）。

## 文件清单

| 文件 | 说明 |
| --- | --- |
| `系统设计与包图.md` | 系统分析模型主文档：包图、分层规则、端口、用况追溯与建模取舍 |
| `接口与顺序图设计.md` | 接口契约、错误码、内部端口和 4 张核心顺序图 |
| `问题域设计.md` | 系统设计 3.1 节：OOD 修改、核心问题域设计类图、关系调整、状态迁移与 OOA → OOD 映射表 |
| `人机界面设计.md` | 系统设计 3.2 节：用户任务、导航、三张线框图、交互状态、视图映射与易用性检查 |
| `控制流设计.md` | 系统设计 3.3 节：控制流总览、分类、预约创建、状态机、竞争控制、异常降级与追溯 |
| `diagrams/package-diagram.puml` | 图 2-7 包图源文件 |
| `diagrams/sequence-*.puml` | 图 2-8～2-11 顺序图源文件 |
| `diagrams/class-diagram-ood-domain.puml` | 图 3-1 核心问题域 OOD 设计类图源文件 |
| `diagrams/control-flow-overview.puml` | 图 3-6 系统控制流总览源文件 |
| `diagrams/activity-reservation-control-flow.puml` | 图 3-7 预约创建控制流源文件 |
| `diagrams/state-reservation.puml` | 图 3-8 预约状态机源文件 |
| `diagrams/activity-checkin-release-race.puml` | 图 3-9 签到与释放竞争控制流源文件 |
| `tools/make_wireframes.py` | 图 3-2～3-5 生成脚本（导航图 + 三张线框图） |
| `diagrams/png/*.png` | 已导出的位图，可直接插入 Word / PPT |
| `diagrams/svg/*.svg` | 已导出的矢量图，排版放大不失真；界面图仅提供 PNG |

## 模型边界

- 图中的包是逻辑模块，不对应仓库目录，也不强制微服务化；当前可采用模块化单体加独立定时任务。
- 表现层只依赖应用层，应用层只依赖领域层与应用端口；领域层不依赖界面、数据库或第三方 SDK。
- 基础设施层实现应用端口并适配外部系统，启动与配置只在运行时完成装配。
- 对外接口采用 `/api/v1` REST/JSON，命令使用幂等键，可变更资源使用版本号与 `If-Match`。
- 同一教室同时段的最终互斥由数据库区间排除约束保证，不依赖前端或“先查后写”。
- 通知通过 Outbox 异步投递；外部消息失败不回滚预约、审批或自动释放结果。
- 界面只负责采集与呈现，不实现预约规则；控制流的事务边界在应用服务，外部调用与通知均在事务外。
- 本目录不包含小组成员姓名、学号等个人信息；正式报告及成员分工位于被 `.gitignore` 排除的 `class-private/`。
