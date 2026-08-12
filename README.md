# 跨会话交接 Skill

这是一个通用的 Codex Skill，用于让不同会话、不同智能体在同一个代码项目中安全、连续地协作。

它不依赖特定项目、框架、数据库或 Orca，可用于任意 Git 仓库。

## 解决什么问题

- 防止每次新会话都从头理解项目
- 防止智能体覆盖或误清理已有未提交修改
- 防止交接文档越来越多、互相冲突
- 保留真实测试证据，而不是只记录“已完成”
- 让架构决策可以跨会话追溯

## 安装

将整个仓库复制到 Codex 的 Skills 目录，并保持目录名为 `cross-session-handover`：

```text
<CODEX_HOME>/skills/cross-session-handover
```

如果没有设置 `CODEX_HOME`，请复制到当前 Codex 环境默认的用户 Skills 目录。

安装后，Codex 会自动发现这个 Skill。无需复制任何项目历史文件，也不需要提供密钥。

## 初始化新项目

在 Skill 目录中执行：

```text
python scripts/init_handover.py /path/to/your/repository --project-name "项目名称"
```

脚本只会创建不存在的文件：

- `docs/HANDOVER.md`：唯一的当前交接入口
- `docs/handover/archive-index.md`：历史交接冷索引
- `docs/decisions/README.md`：架构决策记录说明

如果目标文件已经存在，脚本会拒绝覆盖并退出。

## 检查交接结构

```text
python scripts/check_handover.py /path/to/your/repository
```

检查器只读扫描，不修改文件，检查：

- 是否存在重复的 Recent handovers 区块
- 热索引是否超过 15 条
- 是否有未被索引的编号交接文件
- 是否有重复 ADR 编号
- 归档索引和当前索引是否能覆盖现有交接文件

## 推荐目录结构

```text
docs/
├── HANDOVER.md                    # 唯一当前入口
├── handover/
│   ├── 00-handover-specification.md
│   ├── 01-topic.md
│   └── archive-index.md            # 历史索引
└── decisions/
    ├── README.md
    └── ADR-001-topic.md            # 追加式决策记录
```

## 工作原则

1. `HANDOVER.md` 是唯一当前状态入口，不创建第二个 `CURRENT.md`。
2. 交接文档只记录增量事实，不复制完整聊天记录。
3. 每个完成结论必须附真实命令和结果。
4. 架构决策使用追加式 ADR；已接受决策只能由新 ADR 取代。
5. 热索引保持约 10–15 条，旧条目移入冷索引，不默认移动历史文件。
6. 修改前先检查 `git status --short` 和重叠 diff。
7. 禁止未经授权的 reset、clean、checkout、覆盖和批量暂存。
8. 提案、审查、实施、验证角色分离。

## 交接输出格式

每次会话结束时，使用以下字段：

```text
ROLE: proposal | supervisory-review | implementation | verification
STATUS: completed | blocked | pending
SCOPE: 实际检查或修改的文件和行为
RESULT: 有证据支持的结果
FILES: 修改文件，或 none
VERIFICATION: 实际执行的命令和关键结果
RISKS: 未解决风险或外部阻塞
NEXT: 一个明确的下一步动作
DO_NOT_REPEAT: 已证实无效或禁止重复的做法
```

## 适用范围

适用于个人项目、团队项目、单智能体、多智能体、Codex、Claude Code、Cursor 等场景。
它只规范项目连续性和证据记录，不替代项目自身的编码规范、测试规范或安全策略。
