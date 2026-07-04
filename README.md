# 🤖 AI Coding Agent

> 一个基于 LLM 的智能编程 Agent，支持 **Planner + Tool Calling + RAG + 自动执行 + 自动调试**。

通过大语言模型自主规划任务，调用工具完成代码检索、修改、执行和测试，实现完整的软件开发自动化流程。

---

## ✨ Features

- 🧠 **Planner**
  - 自动分析用户需求
  - 多轮规划任务执行流程

- 🔧 **Function Calling**
  - 文件读写
  - Python 代码执行
  - Shell 命令执行
  - 自动工具调用

- 🔍 **RAG（Retrieval-Augmented Generation）**
  - 基于 ChromaDB 建立代码向量库
  - SentenceTransformer 生成 Embedding
  - 自然语言语义搜索整个代码仓库
  - 自动为 LLM 提供相关上下文

- 📌 **代码定位**
  - 搜索函数
  - 搜索类
  - 搜索代码片段
  - 按行读取文件

- ✏️ **自动修改代码**
  - 替换指定代码
  - 插入代码
  - 自动保存文件

- ⚙️ **Shell Tool**
  - pytest
  - pip install
  - npm install
  - npm test
  - git
  - black
  - flake8

- 🔄 **Agent Loop**
  - 自动生成代码
  - 自动运行
  - 自动读取报错
  - 自动修复
  - 直到任务完成

---

# 项目架构

```
                User
                  │
                  ▼
        ┌─────────────────┐
        │      Planner     │
        └─────────────────┘
                  │
                  ▼
          DeepSeek LLM API
                  │
        Function Calling
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
    RAG       Code Tools    Shell
      │           │           │
      ▼           ▼           ▼
 ChromaDB     Read/Write    pytest
 Embedding    Execute       git
 Search       Replace       npm
```

---

# 工作流程

```
用户需求
    │
    ▼
Planner 分析任务
    │
    ▼
RAG 搜索相关代码
    │
    ▼
定位目标代码
    │
    ▼
修改代码
    │
    ▼
运行测试
    │
    ▼
失败？
 ┌────┴─────┐
 │          │
否         是
 │          │
 ▼          ▼
完成     自动修复
```

---

# 技术栈

- Python
- DeepSeek API
- OpenAI SDK
- ChromaDB
- SentenceTransformer
- Function Calling
- JSON
- subprocess

---

# 快速开始

## 1. 克隆项目

```bash
git clone https://github.com/yourname/ai-coding-agent.git

cd ai-coding-agent
```

---

## 2. 安装依赖

```bash
pip install -r requirements.txt
```

主要依赖：

```text
openai
python-dotenv
chromadb
sentence-transformers
torch
```

---

## 3. 配置环境变量

创建 `.env`

```env
DEEPSEEK_API_KEY=你的API_KEY

DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
```

---

## 4. 启动 Agent

```bash
python main.py
```

---

# 首次使用（RAG）

第一次需要建立代码索引。

Agent 会自动调用：

```
rag_index_codebase()
```

建立整个项目的向量数据库。

之后所有代码搜索都会优先走 RAG。

---

# 示例

用户：

```
帮我给登录模块增加JWT认证
```

Agent：

```
① RAG 搜索登录相关代码

↓

② 定位 LoginService

↓

③ 修改代码

↓

④ 自动运行 pytest

↓

⑤ 发现错误

↓

⑥ 自动修复

↓

⑦ 返回最终结果
```

---

# 已支持工具

| Tool | 功能 |
|------|------|
| rag_index_codebase | 建立代码索引 |
| rag_search | 语义搜索 |
| search_code | 搜索代码 |
| find_function | 查找函数 |
| find_class | 查找类 |
| read_file | 读取文件 |
| replace_code | 修改代码 |
| insert_code | 插入代码 |
| write_file | 写文件 |
| execute_code | 执行 Python |
| pytest | 测试 |
| pip | 安装依赖 |
| npm | JS 项目 |
| git | Git 操作 |
| black | 格式化 |
| flake8 | 代码检查 |

---

# 项目特点

✅ Planner + Executor 架构

✅ Function Calling

✅ Tool Use

✅ RAG 检索增强

✅ Code Search

✅ 自动代码修改

✅ 自动测试

✅ 自动 Debug

---

# 后续计划

- [ ] Memory（长期记忆）
- [ ] MCP（Model Context Protocol）
- [ ] 多 Agent 协作
- [ ] GitHub 自动 PR
- [ ] Docker 沙箱执行
- [ ] AST 精准代码修改
- [ ] Web UI
- [ ] VS Code Extension

---

# License

MIT License

---

> 如果这个项目对你有帮助，欢迎 ⭐ Star！
