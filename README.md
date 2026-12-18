# Hello Agents 学习记录

已学完《Hello Agents》第 1–7 章。仓库收录课程示例、个人练习和实验脚本。第 7 章用 HelloAgents 框架接入 DeepSeek，从流式对话开始，练习工具调用、任务规划和反思。

- 第 1 章：初识智能体，练习天气查询、工具调用和第一个智能体。
- 第 2 章：ELIZA 规则匹配示例。
- 第 3 章：Bigram、BPE、词嵌入、Transformer 和 Qwen3 采样实验。
- 第 4 章：大模型流式输出、SerpApi 工具、ReAct、Plan-and-Solve 和 Reflection。第 1 章入门智能体和第 4 章客户端已接入 DeepSeek 官方 API。
- 第 5 章：用扣子搭建每日 AI 简报，配置 RSS、GitHub 和 arXiv 插件的数据输入，并为虎嗅 RSS 设置超时回退。
- 第 6 章实践 AutoGen 软件开发团队、AgentScope 三国狼人杀、CAMEL 双角色协作写作和 LangGraph 搜索助手。四个示例都接入 DeepSeek 官方 API。
- [第 7 章](#第-7-章学习索引) 在 HelloAgents 中封装模型客户端，扩展 SimpleAgent 和 ReActAgent，注册计算器与搜索工具，并运行规划执行和反思示例。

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

## 来源和许可

课程代码来自 [Datawhale《Hello Agents》](https://github.com/datawhalechina/hello-agents/tree/main/code)。此仓库保留了课程示例和本地学习改动。发布副本将脚本中的硬编码凭据改为读取环境变量，并清除了 Notebook 的执行输出。

课程内容沿用上游 CC BY-NC-SA 4.0 许可，详见 [LICENSE.txt](LICENSE.txt)。
