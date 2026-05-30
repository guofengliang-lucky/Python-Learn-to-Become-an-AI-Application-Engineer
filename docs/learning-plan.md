# 📚 AI 应用工程师 — 系统学习计划

> 项目：Python-Learn-to-Become-an-AI-Application-Engineer
> 技术栈：**Python 3.11+** + FastAPI + LangChain + LangGraph + ChromaDB
> 目标：从零开始，系统性地掌握 AI 应用开发的八大核心技能

---

## 🎯 八大核心技能

根据你的规划，我们将依次攻克以下技能：

```
① Python 基础 ───► ② 大模型 API ───► ③ 提示词工程
                              │
                              ▼
                   ④ LangChain 框架
                              │
                  ┌───────────┼───────────┐
                  ▼           ▼           ▼
          ⑤ RAG 检索增强   ⑥ 向量数据库   ⑦ Agent 流程
                                          │
                                          ▼
                                    ⑧ LangGraph
```

---

## 📊 学习路线总览

| Phase | 主题 | 核心内容 | 产出 |
|-------|------|---------|------|
| **P0** | Python 基础 | 虚拟环境、异步编程、类型注解 | 项目运行成功 |
| **P1** | 大模型 API | OpenAI/Ollama 调用、流式响应 | 对话 API |
| **P2** | 提示词工程 | Prompt 设计、COT、结构化输出 | Prompt 模板库 |
| **P3** | LangChain 框架 | Chain、Memory、LCEL | LangChain 集成 |
| **P4** | RAG 检索增强 | 文档加载、文本分割、Embedding | 文档问答系统 |
| **P5** | 向量数据库 | ChromaDB、向量检索、相似度搜索 | 知识库管理 |
| **P6** | Agent 流程 | Function Calling、Tool-use、ReAct | AI Agent |
| **P7** | LangGraph | 图工作流、状态管理、多 Agent | 工作流编排 |
| **P8** | 综合实战 | 以上所有技能整合 | 完整 AI 应用 |

---

## Phase 0：Python 基础与项目启动

### 学习目标
- [ ] 创建 Python 虚拟环境，管理依赖
- [ ] 理解 FastAPI 的基本用法
- [ ] 掌握 Python 异步编程基础（async/await）
- [ ] 熟悉项目目录结构与模块组织

### 实践任务
| 任务 | 说明 |
|------|------|
| 0.1 | 创建 `.venv` 并安装依赖 |
| 0.2 | 启动 FastAPI 服务，验证 health 接口 |
| 0.3 | 理解 `config.py` 的配置加载机制 |
| 0.4 | 运行第一个 LLM 调用测试 |

### 产出物
- [ ] `uvicorn src.ai_engineer.main:app` 启动成功
- [ ] `GET /api/health` 返回 `{"status": "ok"}`
- [ ] `.env` 配置就绪

### 📖 学习资料
- [Python 官方文档](https://docs.python.org/3.11/)
- [FastAPI 教程](https://fastapi.tiangolo.com/zh/tutorial/)
- [虚拟环境指南](https://docs.python.org/3/library/venv.html)

---

## Phase 1：大模型 API 调用

### 学习目标
- [ ] 理解 LLM API 的工作原理（Token、Temperature、Top-p）
- [ ] 掌握 OpenAI SDK 的同步/异步调用
- [ ] 学会流式输出（Streaming）
- [ ] 了解 Ollama 本地部署

### 实践任务
| 任务 | 说明 |
|------|------|
| 1.1 | 申请 OpenAI API Key 并配置到 `.env` |
| 1.2 | 实现基础对话接口 `POST /api/chat` |
| 1.3 | 实现流式对话接口 `POST /api/chat/stream` |
| 1.4 | 接入 Ollama 本地模型（可选） |

### 产出物
- [ ] `POST /api/chat` — 对话接口
- [ ] `POST /api/chat/stream` — SSE 流式对话
- [ ] 支持 OpenAI / Ollama 切换

### 📖 学习资料
- [OpenAI API 文档](https://platform.openai.com/docs/api-reference)
- [Ollama 官方文档](https://ollama.ai/)
- [SSE 协议介绍](https://developer.mozilla.org/zh-CN/docs/Web/API/Server-sent_events)

---

## Phase 2：提示词工程

### 学习目标
- [ ] 掌握 Prompt 设计原则（清晰、具体、分步骤）
- [ ] 学会角色设定、Few-shot、Chain-of-Thought
- [ ] 理解结构化输出（JSON Mode、Function Calling）
- [ ] 学会调试和优化 Prompt

### 实践任务
| 任务 | 说明 |
|------|------|
| 2.1 | 设计角色扮演 Prompt 模板 |
| 2.2 | 实现 COT（思维链）Prompt |
| 2.3 | 实现 Few-shot 示例注入 |
| 2.4 | 实现 JSON 结构化输出 |

### 产出物
- [ ] Prompt 模板库（`core/prompts/`）
- [ ] `POST /api/prompt/chat` — 带 Prompt 模板的对话
- [ ] Prompt 效果对比表

### 📖 学习资料
- [Prompt Engineering Guide](https://www.promptingguide.ai/zh)
- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- 《语言模型的提示工程》— Lilian Weng

---

## Phase 3：LangChain 框架

### 学习目标
- [ ] 理解 LangChain 核心概念：Model I/O、Retrieval、Chain
- [ ] 掌握 LCEL（LangChain Expression Language）
- [ ] 学会使用 ChatMemory 管理对话历史
- [ ] 理解 Chain 的组合与复用

### 实践任务
| 任务 | 说明 |
|------|------|
| 3.1 | 用 LangChain 封装 LLM 调用 |
| 3.2 | 实现 LCEL Chain（Prompt + Model + OutputParser） |
| 3.3 | 实现对话记忆（ConversationBufferMemory） |
| 3.4 | 构建多步骤 Chain（文档摘要 → 翻译 → 格式化） |

### 产出物
- [ ] LangChain 集成代码（`core/langchain_service.py`）
- [ ] 对话记忆 API
- [ ] 可组合的 Chain 示例

### 📖 学习资料
- [LangChain 文档](https://python.langchain.com/docs/get_started/introduction)
- [LCEL 教程](https://python.langchain.com/docs/expression_language/)
- [LangChain 中文教程](https://github.com/liaokongVFX/LangChain-Chinese-Tutorial)

---

## Phase 4：RAG 检索增强生成

### 学习目标
- [ ] 理解 RAG 架构：Indexing → Retrieval → Generation
- [ ] 掌握文档加载器（PDF、Markdown、TXT、DOCX）
- [ ] 掌握文本分割策略（RecursiveCharacterTextSplitter）
- [ ] 理解 Embedding 模型与向量化原理

### 实践任务
| 任务 | 说明 |
|------|------|
| 4.1 | 实现多种格式文档的加载与解析 |
| 4.2 | 实现文本分割（chunk_size、overlap 调优） |
| 4.3 | 集成 Embedding 模型生成向量 |
| 4.4 | 构建完整的 RAG Pipeline |
| 4.5 | 调优检索效果（chunk 策略、Top-K 选择） |

### 产出物
- [ ] `POST /api/rag/upload` — 上传文档
- [ ] `POST /api/rag/ask` — 基于文档提问
- [ ] RAG 配置参数可调

### 📖 学习资料
- [LangChain RAG 教程](https://python.langchain.com/docs/tutorials/rag/)
- [What is RAG? — AWS](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
- [Advanced RAG 技术](https://arxiv.org/abs/2312.10997)

---

## Phase 5：向量数据库

### 学习目标
- [ ] 理解向量数据库的核心概念（Collection、Embedding、相似度度量）
- [ ] 掌握 ChromaDB 的安装与使用
- [ ] 学会向量的增删改查操作
- [ ] 了解其他向量数据库（FAISS、Milvus、Pgvector）

### 实践任务
| 任务 | 说明 |
|------|------|
| 5.1 | 集成 ChromaDB，实现持久化存储 |
| 5.2 | 实现向量添加、检索、删除操作 |
| 5.3 | 对比不同距离度量（cosine、L2、IP） |
| 5.4 | 实现元数据过滤检索 |

### 产出物
- [ ] ChromaDB 封装服务（`vector_store/chroma_service.py`）
- [ ] `POST /api/vector/search` — 向量检索 API
- [ ] `POST /api/vector/add` — 添加文档 API

### 📖 学习资料
- [ChromaDB 文档](https://docs.trychroma.com/)
- [Embedding 模型对比 — MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard)
- [向量数据库对比](https://www.pinecone.io/learn/vector-database/)

---

## Phase 6：AI Agent 流程

### 学习目标
- [ ] 理解 Function Calling 的原理与实现
- [ ] 掌握 Tool 的定义与注册机制
- [ ] 理解 ReAct 循环（Reasoning + Acting）
- [ ] 学会使用 LangChain Agent 框架

### 实践任务
| 任务 | 说明 |
|------|------|
| 6.1 | 实现自定义 Tool（计算器、天气查询、网页搜索） |
| 6.2 | 基于 OpenAI Function Calling 构建 Agent |
| 6.3 | 实现 ReAct Agent（思考 → 行动 → 观察 → 结论） |
| 6.4 | 构建多 Tool Agent：自动选择工具完成任务 |

### 产出物
- [ ] Tool 注册与管理机制
- [ ] `POST /api/agent/run` — 执行 Agent 任务
- [ ] Agent 推理过程可视化的日志

### 📖 学习资料
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)
- [LangChain Agent 教程](https://python.langchain.com/docs/tutorials/agents/)
- [ReAct 论文](https://arxiv.org/abs/2210.03629)

---

## Phase 7：LangGraph 工作流

### 学习目标
- [ ] 理解 LangGraph 的核心概念：StateGraph、Node、Edge
- [ ] 掌握图工作流的定义与执行
- [ ] 学会构建有状态的多步工作流
- [ ] 理解 Human-in-the-Loop 机制

### 实践任务
| 任务 | 说明 |
|------|------|
| 7.1 | 用 LangGraph 构建基础对话流 |
| 7.2 | 构建带条件路由的工作流 |
| 7.3 | 实现多 Agent 协作的 LangGraph |
| 7.4 | 实现 Human-in-the-Loop 审批流程 |

### 产出物
- [ ] LangGraph 工作流引擎（`core/langgraph_workflow.py`）
- [ ] 复杂任务的多步编排演示
- [ ] 工作流可视化（Mermaid 图）

### 📖 学习资料
- [LangGraph 文档](https://langchain-ai.github.io/langgraph/)
- [LangGraph 教程 — Agent 示例](https://langchain-ai.github.io/langgraph/tutorials/introduction/)
- [Multi-Agent 模式](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/)

---

## Phase 8：综合实战项目

### 学习目标
- [ ] 将前面所有技能整合到一个完整应用中
- [ ] 掌握 AI 应用的测试、部署和监控
- [ ] 学会性能优化与成本控制

### 实战项目选项
| 项目 | 说明 |
|------|------|
| 📄 **智能知识库** | RAG + 向量库 + Agent，上传文档后自动问答 |
| 🤖 **AI 客服助手** | Agent + LangGraph，多工具协作解决用户问题 |
| 📊 **数据分析 Agent** | Agent + 代码执行，自然语言查询数据 |

### 产出物
- [ ] 完整的 AI 应用产品
- [ ] 单元测试与集成测试
- [ ] Docker Compose 一键部署
- [ ] API 文档（自动生成）

---

## ✅ 每周节奏建议

| 星期 | 活动 |
|------|------|
| 周一~周三 | 📖 学习理论：读文档、看教程、记笔记 |
| 周四~周五 | 💻 动手实践：写代码、调试、跑通功能 |
| 周六 | 🧪 复习整理：写学习笔记、补缺失 |
| 周日 | 📝 总结复盘：更新进度、规划下周 |

---

## 📂 项目配套笔记

```
docs/
├── learning-plan.md           ← 📄 总计划（当前文件）
├── phase-0-python-basics.md   ← Phase 0
├── phase-1-llm-api.md         ← Phase 1
├── phase-2-prompt.md          ← Phase 2
├── phase-3-langchain.md       ← Phase 3
├── phase-4-rag.md             ← Phase 4
├── phase-5-vector-db.md       ← Phase 5
├── phase-6-agent.md           ← Phase 6
├── phase-7-langgraph.md       ← Phase 7
├── phase-8-final-project.md   ← Phase 8
└── glossary.md                ← AI 术语表（持续更新）
```

---

> **这是我们的学习地图。** 每完成一个 Phase，我们就在对应 checkbox 打勾 ✅。
> 你想什么时候开始都行，我们一步步来，把每个技能都学扎实。一起加油！🚀
