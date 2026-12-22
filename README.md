# Hello Agents 学习记录

已学完《Hello Agents》第 1–8 章。**第 9 章学习中**，当前学习上下文工程中的 ContextBuilder，包括上下文收集、筛选、结构化与压缩。仓库收录课程示例、个人练习和实验脚本。

- 第 1 章：初识智能体，练习天气查询、工具调用和第一个智能体。
- 第 2 章：ELIZA 规则匹配示例。
- 第 3 章：Bigram、BPE、词嵌入、Transformer 和 Qwen3 采样实验。
- 第 4 章：大模型流式输出、SerpApi 工具、ReAct、Plan-and-Solve 和 Reflection。第 1 章入门智能体和第 4 章客户端已接入 DeepSeek 官方 API。
- 第 5 章：用扣子搭建每日 AI 简报，配置 RSS、GitHub 和 arXiv 插件的数据输入，并为虎嗅 RSS 设置超时回退。
- 第 6 章实践 AutoGen 软件开发团队、AgentScope 三国狼人杀、CAMEL 双角色协作写作和 LangGraph 搜索助手。四个示例都接入 DeepSeek 官方 API。
- [第 7 章](#第-7-章学习索引) 在 HelloAgents 中封装模型客户端，扩展 SimpleAgent 和 ReActAgent，注册计算器与搜索工具，并运行规划执行和反思示例。
- 第 8 章已完成。[记忆系统](#第-8-章记忆系统) 对比四类记忆的检索与整合，[RAG](#第-8-章-rag-检索增强生成) 学习文档处理、向量索引和高级检索，完成 PDF 学习助手实践。
- [第 9 章](#第-9-章上下文工程) 学习中。通过 ContextBuilder 将系统指令、任务、记忆、文档检索结果和对话历史组成上下文。

## 第 4 章学习索引

- [llm_client.py](chapter4/llm_client.py) 从环境变量读取模型配置与密钥，逐块接收并拼接模型回答。
- [tools.py](chapter4/tools.py) 用 SerpApi 搜索网页，提取答案或结果摘要，并通过 `ToolExecutor` 按名称注册和查找工具。
- [ReAct.py](chapter4/ReAct.py) 解析模型输出中的 `Thought` 和 `Action`，执行工具并把结果作为 `Observation` 写入历史，收到 `Finish[...]` 后返回答案。
- [Plan_and_solve.py](chapter4/Plan_and_solve.py) 先生成整份计划，再按顺序执行。每一步都能参考此前步骤的结果。
- [Reflection.py](chapter4/Reflection.py) 生成初版代码，按轮次评审和修改。短期记忆记录生成结果和反馈，最终取出最近一次生成的代码。

## 第 5 章工作流笔记

- 扣子的每日 AI 简报并行调用 RSS、GitHub 和 arXiv 插件，再把各路输出交给大模型汇总。易超时的 RSS 源可配置异常回退。
- 本地还保留 Dify、FastGPT 和 n8n 的工作流案例。原始导出留在本地，避免同步工作流中的凭据引用和实例信息。

## 第 6 章学习索引

- [AutoGen 软件开发团队](chapter6/AutoGenDemo/README.md) 演示产品经理、工程师、代码审查员和用户代理的轮流协作，以及流式输出和对话终止。
- [AgentScope 三国狼人杀](chapter6/AgentScopeDemo/README.md) 演示使用 `MsgHub` 广播队内讨论，通过 `fanout_pipeline` 收集投票，并从消息元数据读取结构化结果。
- [CAMEL 双角色协作写作](chapter6/CAMEL/DigitalBookWriting.py) 让作家与心理学家逐轮协作完成一篇关于拖延心理的电子书，演示如何初始化对话、推进轮次和判断任务结束。
- [LangGraph 搜索助手](chapter6/Langgraph/Dialogue_System.py) 将查询理解、Tavily 搜索和答案生成组成状态图，并用内存检查点保存会话状态。

## 第 7 章学习索引

从 [my_main.py](chapter7/my_main.py) 开始，先看 `MyLLM()` 如何传给 `MySimpleAgent`，再跟着 `stream_run()` 观察回复如何逐块返回并写入对话历史。

| 练习 | 代码和示例 | 观察重点 |
| --- | --- | --- |
| 接入 DeepSeek | [MyLLM](chapter7/my_llm.py) | 子类读取密钥、模型名和服务地址，再由父类初始化客户端。 |
| 基础对话 | [MySimpleAgent](chapter7/my_simple_agent.py) · [运行示例](chapter7/test_simple_agent.py) | 比较普通对话与流式输出，给已有助手添加工具。 |
| 推理与行动 | [MyReActAgent](chapter7/my_react_agent.py) · [运行示例](chapter7/test_react_agent.py) | 解析 `Action`，执行工具，把 `Observation` 加入下一轮提示词，遇到 `Finish` 时返回答案。 |
| 工具注册 | [计算器](chapter7/my_calculator_tool.py) · [计算示例](chapter7/test_my_calculator.py) · [搜索工具](chapter7/my_advanced_search.py) · [搜索示例](chapter7/test_advanced_search.py) | 用 `ToolRegistry` 注册函数，按名称调用。搜索工具依次尝试已配置的搜索源。 |
| 规划与反思 | [PlanAndSolveAgent](chapter7/test_plan_solve_agent.py) · [ReflectionAgent](chapter7/test_reflection_agent.py) | 用框架内置的两个 Agent 分别练习分步解题和根据反馈修改初稿。 |

## 第 8 章记忆系统

**已完成**。第一次运行建议从 [03 工作记忆](chapter8/03_WorkingMemory_Implementation.py) 开始。它只启用工作记忆，可以直接观察容量限制、检索排序和过期清理。[运行步骤](#运行第-8-章记忆示例)

| 示例 | 可以观察什么 |
| --- | --- |
| [01 基础操作](chapter8/01_MemoryTool_Basic_Operations.py) | 写入四类记忆，按关键词、类型和重要性检索，再查看摘要和统计。 |
| [02 记忆系统架构](chapter8/02_MemoryTool_Architecture.py) | 跟踪 `MemoryTool` 如何把操作交给 `MemoryManager`，以及如何选择启用的记忆类型。 |
| [03 工作记忆](chapter8/03_WorkingMemory_Implementation.py) | 改变查询词，观察 TF-IDF、关键词匹配、时间衰减和重要性对结果的影响。 |
| [06 记忆整合](chapter8/06_Memory_Consolidation_Demo.py) | 调整重要性阈值，比较整合前后的工作记忆和情景记忆。 |
| [09 四类记忆](chapter8/09_Memory_Types_Deep_Dive.py) | 分别创建四类记忆，比较检索过程。图像和音频部分使用模拟数据。 |

### 四类记忆如何检索

以“我昨天看过的那张架构图”为例，时间、知识和媒体内容分别提供了不同的检索线索。

| 记忆类型 | 记录示例 | 检索方式 |
| --- | --- | --- |
| 工作记忆 | 正在讨论图里的向量数据库 | 结合 TF-IDF 和关键词匹配，再按时间与重要性调整分数。 |
| 情景记忆 | 昨天在一次学习会话中查看架构图 | SQLite 筛选时间和重要性条件，Qdrant 召回语义相近的记录，再按 ID 和会话条件过滤。 |
| 语义记忆 | Qdrant 用于向量检索，Neo4j 存储实体关系 | 合并向量检索和图检索的结果，按两路得分和记忆重要性排序。 |
| 感知记忆 | 架构图的图像或文字描述 | 按模态选择编码器和向量集合，再结合相似度、时间和重要性排序。文字搜图需要对齐的图文编码器。 |

## 第 8 章 RAG 检索增强生成

**已完成**。涵盖文档入库、MQE 多查询扩展、HyDE 假设性文档嵌入、智能问答、记忆工具集成与 Gradio 文档问答助手。

| 示例 | 可以观察什么 |
| --- | --- |
| [04 MarkItDown 处理管道](chapter8/04_RAGTool_MarkItDown_Pipeline.py) | 将不同格式的文档转为 Markdown，按标题和段落切分，再对文本块进行向量化。 |
| [05 高级检索](chapter8/05_RAGTool_Advanced_Search.py) | 比较基础检索、MQE、HyDE 及两者结合的检索策略。 |
| [07 智能问答](chapter8/07_RAGTool_Intelligent_QA.py) | 从检索结果构建上下文，观察答案、提示词设计和引用。 |
| [08 Agent 工具集成](chapter8/08_Agent_Tool_Integration.py) | 注册 MemoryTool 与 RAGTool，通过 Agent 协调记忆和知识库工具。 |
| [10 完整 RAG 管道](chapter8/10_RAG_Pipeline_Complete.py) | 从文档摄取、分块和索引到高级检索、问答和性能分析。 |
| [11 文档问答助手](chapter8/11_Q%26A_Assistant.py) | Gradio PDF 学习助手，结合文档检索、学习笔记、记忆回顾和报告生成。 |

### RAG 入库与查询

- 文档入库依次完成格式转换、标题与段落切分、带重叠的 Token 分块、Embedding 和 Qdrant 向量索引。文本块的标题路径和字符位置可作为元数据。
- 基础查询以问题向量在 Qdrant 中召回相关片段。
- MQE（Multi-Query Expansion）使用 LLM 生成多种语义等价或互补的查询，分别召回相关片段，合并去重后排序。
- HyDE（Hypothetical Document Embeddings）使用 LLM 生成假设性答案，将它编码为向量以匹配真实文档。实际回答以知识库召回的内容为依据。

8.4 节的 PDF 学习助手另有独立实践仓库，包含完整启动配置、界面截图和兼容依赖版本。[pdf-learning-assistant](https://github.com/Daredevil3210/pdf-learning-assistant)

## 第 9 章上下文工程

**学习中**。当前完成 ContextBuilder 的基础用法以及与 MemoryTool、RAGTool 的联合实验。

| 示例 | 观察重点 |
| --- | --- |
| [01 ContextBuilder 基础](chapter9/01_context_builder_basic.py) | 通过系统指令与对话历史构建结构化上下文，再交给 LLM 生成回答。 |
| [01 ContextBuilder + Memory / RAG](chapter9/01_context_builder_memory_rag.py) | 写入语义记忆和情景记忆，收集记忆、知识库检索结果和历史对话，按预算构建上下文并直接打印。 |

### ContextBuilder 的四个阶段

| 阶段 | 本次学习理解 |
| --- | --- |
| Gather（收集） | 获取任务指令、相关记忆、RAG 文档片段和最近对话。 |
| Select（筛选） | 按查询关键词重合度与新近性排序，结合相关性阈值和 Token 预算选择候选信息。 |
| Structure（结构化） | 将选中的信息整理为角色约束、任务、记忆、证据、对话历史与输出要求。 |
| Compress（压缩） | 当上下文超出预算时，依据本版本的按行截断策略保留可容纳的内容。 |

实验使用最大 3000 Token 和 20% 预留比例，可用上下文预算约 2400 Token。HelloAgents 0.2.9 的 ContextBuilder 使用空格分词计算关键词重合度。中文查询在 `min_relevance=0.2` 时可能过滤掉已召回的记忆或历史信息，调为 `0.0` 可以观察相关性筛选的影响。新示例通过一个兼容子类把 ContextBuilder 调用的 `execute()` 接口转发到 MemoryTool 的 `run()` 方法。

学习快照见 [GitHub Releases](https://github.com/Daredevil3210/hello-agents-learning/releases)。

## 本地配置

第 4 章使用 DeepSeek 时，在本地的 `chapter4/.env` 中设置以下两项。

```dotenv
LLM_MODEL_ID=deepseek-flash
LLM_BASE_URL=https://api.deepseek.com
```

在本机设置环境变量 `DEEPSEEK_API_KEY`。第 1 章的 [FirstAgentTest.py](chapter1/FirstAgentTest.py) 也会读取它。使用其他兼容服务时，第 4 章客户端会根据配置读取 `LLM_API_KEY`。运行搜索示例所需的 `TAVILY_API_KEY` 或 `SERPAPI_API_KEY` 按需配置。

第 6 章的示例都读取 `DEEPSEEK_API_KEY`，默认使用 `deepseek-flash`。可通过 `DEEPSEEK_MODEL` 选用 `deepseek-v4-pro`。AutoGen 和 AgentScope 的启动命令见各自的 README。CAMEL 和 LangGraph 可分别在各自的目录下安装并运行。

CAMEL 固定使用 `camel-ai==0.2.75`，请使用 Python 3.10–3.12。以下用 Windows PowerShell 和 Python 3.11 启动，先从仓库根目录进入 CAMEL 示例目录。

```powershell
Set-Location chapter6/CAMEL
py -3.11 -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt
& ./.venv/Scripts/python.exe DigitalBookWriting.py
```

LangGraph 还需要本地的 `TAVILY_API_KEY`。从仓库根目录进入示例目录，单独安装依赖。

```powershell
Set-Location chapter6/Langgraph
py -3.11 -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt
& ./.venv/Scripts/python.exe Dialogue_System.py
```

### 运行第 7 章

在本机设置环境变量 `DEEPSEEK_API_KEY`，也可以在 `chapter7/.env` 中设置。默认模型为 `deepseek-flash`，可通过 `DEEPSEEK_MODEL` 更改。密钥和本地配置文件请勿提交。

从仓库根目录打开 PowerShell。以下命令使用 Python 3.13 和独立虚拟环境，按 [requirements.txt](chapter7/requirements.txt) 安装本章使用的 `hello-agents==0.1.1`。

```powershell
Set-Location chapter7
py -3.13 -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt
& ./.venv/Scripts/python.exe -X utf8 my_main.py
```

将最后一行的 `my_main.py` 换成表中的示例脚本即可运行对应练习。多个 `test_*.py` 脚本会调用真实模型，可能产生 API 费用。

运行 `test_advanced_search.py` 时，按需安装 `tavily-python` 并设置 `TAVILY_API_KEY`，或安装 `google-search-results` 并设置 `SERPAPI_API_KEY`。基础对话无需搜索密钥。

### 运行第 8 章记忆示例

第 8 章使用 `hello-agents==0.2.9`。从仓库根目录打开 PowerShell，创建本章独立环境，先运行仅使用内存的示例 03。

```powershell
Set-Location chapter8
py -3.13 -m venv .venv
& ./.venv/Scripts/python.exe -m pip install "hello-agents[memory]==0.2.9" "qdrant-client==1.15.1"
& ./.venv/Scripts/python.exe -X utf8 03_WorkingMemory_Implementation.py
```

其余四个示例还会初始化向量存储和图数据库。本地验证使用 Qdrant 1.15.5、Neo4j Community 5.26.35 和 1024 维的 Qwen3-Embedding 0.6B。配置时请让向量集合的维度与模型输出一致。

- 在本机环境变量或 `chapter8/.env` 中设置 `QDRANT_URL`、`NEO4J_URI`、`NEO4J_USERNAME` 和 `NEO4J_PASSWORD`。Qdrant 开启认证时还需设置 `QDRANT_API_KEY`。
- 使用 Ollama 的 OpenAI 兼容接口时，框架 0.2.9 通过 `EMBED_MODEL_TYPE=dashscope` 选择 REST 适配器。将 `EMBED_BASE_URL` 指向本地接口的 `/v1` 地址，`EMBED_MODEL_NAME` 填写本地模型名，`QDRANT_VECTOR_SIZE` 填写实际维度。
- 语义记忆使用 spaCy 提取实体。可在本章环境中安装 `zh_core_web_sm` 和 `en_core_web_sm`。密钥、数据库和服务文件只保存在本机。

### 运行第 8 章 RAG 示例

继续使用本章独立环境。以下命令在前述 chapter8 目录中执行，安装本地 Ollama 嵌入服务方案所需的文档解析依赖与 Gradio。

```powershell
& ./.venv/Scripts/python.exe -m pip install "hello-agents[memory]==0.2.9" "qdrant-client==1.15.1" "markitdown[pdf,docx,pptx,xls,xlsx]==0.1.10" pypdf pdfminer.six "gradio==4.44.1" "gradio-client==1.3.0" "huggingface-hub==0.36.2" "pydantic==2.10.6" "fastapi==0.163.2" "starlette==0.52.1"
& ./.venv/Scripts/python.exe -X utf8 04_RAGTool_MarkItDown_Pipeline.py
& ./.venv/Scripts/python.exe -X utf8 05_RAGTool_Advanced_Search.py
```

在本机 chapter8/.env 中配置 LLM_MODEL_ID（DeepSeek 模型名）、LLM_BASE_URL（DeepSeek API 地址）、LLM_API_KEY（模型密钥），并沿用本章的 Qdrant 与嵌入模型配置。08 和 11 同时使用记忆系统，还需要配置 Neo4j。Embedding 的向量维度必须与 Qdrant 集合维度一致。高级检索和问答调用 LLM 时可能产生 API 费用。如果改用 sentence-transformers 本地嵌入模型，还需安装相应模型依赖。

运行 11 时，使用带引号的文件名。

```powershell
& ./.venv/Scripts/python.exe -X utf8 "11_Q&A_Assistant.py"
```

浏览器访问 http://127.0.0.1:7860 可体验 PDF 问答、笔记与学习报告。上述版本同时解决旧版 Gradio 与新版 Pydantic 的 JSON Schema 兼容问题，以及新版 Starlette 的模板接口兼容问题。知识库目录、上传文件生成的内容和报告仅保存在本机，相关路径已加入 Git 忽略规则。

### 运行第 9 章 ContextBuilder 示例

本章复用第 8 章的 HelloAgents 0.2.9、Qdrant、Neo4j、Ollama 和 DeepSeek 配置。先按第 8 章说明创建虚拟环境与启动服务，在 chapter9 目录自行配置本地 `.env`，沿用第 8 章的模型、数据库与嵌入配置。可设置 `QDRANT_COLLECTION=chapter9_context_vectors` 使记忆向量使用独立集合。示例还会为 RAG 创建专用集合及命名空间。

从仓库根目录打开 PowerShell。

```powershell
Set-Location chapter9
& ../chapter8/.venv/Scripts/python.exe -X utf8 01_context_builder_basic.py
& ../chapter8/.venv/Scripts/python.exe -X utf8 01_context_builder_memory_rag.py
```

第二个示例已验证 Qdrant、Neo4j 和嵌入模型的初始化、两条记忆写入与检索，以及最终的结构化上下文输出。新 RAG 知识库初始为空，添加相关文档后才会检索到文档证据。两份示例均需配置 LLM，RAG 的高级检索也可能产生 API 费用。密钥、知识库和记忆数据库保存在本机。

## 来源和许可

课程代码来自 [Datawhale《Hello Agents》](https://github.com/datawhalechina/hello-agents/tree/main/code)。此仓库保留了课程示例和本地学习改动。发布副本将脚本中的硬编码凭据改为读取环境变量，并清除了 Notebook 的执行输出。

课程内容沿用上游 CC BY-NC-SA 4.0 许可，详见 [LICENSE.txt](LICENSE.txt)。
