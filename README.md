# Hello Agents 学习记录

记录我在 Hello Agents 第 1–6 章的学习进度。仓库包含课程示例、本地练习和实验脚本。目前已学完第 1–6 章。

- 第 1 章：初识智能体，练习天气查询、工具调用和第一个智能体。
- 第 2 章：ELIZA 规则匹配示例。
- 第 3 章：Bigram、BPE、词嵌入、Transformer 和 Qwen3 采样实验。
- 第 4 章：大模型流式输出、SerpApi 工具、ReAct、Plan-and-Solve 和 Reflection。第 1 章入门智能体和第 4 章客户端已接入 DeepSeek 官方 API。
- 第 5 章：用扣子搭建每日 AI 简报，配置 RSS、GitHub 和 arXiv 插件的数据输入，并为虎嗅 RSS 设置超时回退。
- 第 6 章（已完成）：实践 AutoGen 软件开发团队、AgentScope 三国狼人杀、CAMEL 双角色协作写作和 LangGraph 搜索助手。四个示例都接入 DeepSeek 官方 API。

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

## 来源和许可

课程代码来自 [Datawhale《Hello Agents》](https://github.com/datawhalechina/hello-agents/tree/main/code)。此仓库保留了课程示例和本地学习改动。发布副本将脚本中的硬编码凭据改为读取环境变量，并清除了 Notebook 的执行输出。

课程内容沿用上游 CC BY-NC-SA 4.0 许可，详见 [LICENSE.txt](LICENSE.txt)。
