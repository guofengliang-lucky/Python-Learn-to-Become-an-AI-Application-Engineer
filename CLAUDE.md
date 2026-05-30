# Python-Learn-to-Become-an-AI-Application-Engineer

**按 Phase 渐进学习** — 每个 Phase 是 `src/` 下的独立包，从 p0 到 p8 逐步构建。

---

## 1. 技术栈

| 层级 | 技术 |
|------|------|
| 语言 | Python 3.11+（type hints 强制） |
| Web | FastAPI + Uvicorn |
| AI 框架 | LangChain 0.3 / LangGraph 0.2 |
| LLM SDK | openai 1.55+（兼容 Ollama） |
| 向量库 | ChromaDB 0.5+ |
| 配置 | pydantic-settings 2.6+ |

---

## 2. 关键命令

```bash
# 激活虚拟环境（Windows Git Bash）
source venv/Scripts/activate

# 安装依赖
pip install -r requirements.txt

# 启动当前 Phase 的服务（以 P0 为例）
uvicorn src.p0_foundation.main:app --reload --port 8080

# 访问
# http://localhost:8080         → 首页
# http://localhost:8080/docs    → Swagger 文档
```

---

## 3. 代码约定

### 导入
```python
# ✅ 用完整包路径
from p0_foundation.config import settings
from p1_llm_api.xxx import yyy
```

### API
- 统一前缀 `/api/`
- 输入输出用 Pydantic 模型

### 配置
```python
# ✅ 从各 Phase 自己的 config.py 读取
# ❌ 不要硬编码或 os.getenv
```

### 日志
```python
import logging
logger = logging.getLogger(__name__)
# ✅ logger.info()
# ❌ print()
```

---

## 4. 文件地图

```
src/
├── p0_foundation/           ← 🔜 当前 Phase（基础搭建）
│   ├── __init__.py
│   ├── main.py              ← FastAPI 入口
│   └── config.py            ← 配置
├── p1_llm_api/              ← ⏳ 大模型 API
├── p2_prompt_engineering/   ← ⏳ 提示词工程
├── p3_langchain/            ← ⏳ LangChain
├── p4_rag/                  ← ⏳ RAG
├── p5_vector_db/            ← ⏳ 向量数据库
├── p6_agent/                ← ⏳ Agent
├── p7_langgraph/            ← ⏳ LangGraph
└── p8_final_project/        ← ⏳ 综合实战
```

> 每个 Phase 独立可运行，依次递进。后一个 Phase 会复用前一个的成果。

---

## 5. 常见陷阱

| 陷阱 | 说明 |
|------|------|
| ❌ print 调试 | 用 `logging` |
| ❌ 硬编码配置 | 从 `config.py` 读取 |
| ❌ 错误路径导入 | 用 `from pX_xxx` 完整路径 |
| ❌ 忽略 type hints | 函数参数和返回值必须标注 |
| ❌ 同步阻塞 | FastAPI 中用 `async def` |
| ❌ .env 提交到 Git | 已在 `.gitignore` 排除 |

---

## 6. 当前进度

- **当前阶段**: P0 — 项目基础搭建
- **下个阶段**: P1 — 大模型 API 调用
- **学习计划**: 详见 `docs/learning-plan.md`

