import collections


# 准备一段非常小的训练语料
corpus = "datawhale agent learns datawhale agent works"

# 按照空格将字符串切分成单词列表
tokens = corpus.split()

# 统计语料中一共有多少个单词
total_tokens = len(tokens)


# ==================================================
# 第一步：计算句子第一个单词 datawhale 出现的概率
# ==================================================

# 统计 datawhale 在语料中出现的次数
count_datawhale = tokens.count("datawhale")

# P(datawhale) = datawhale出现次数 / 单词总数
p_datawhale = count_datawhale / total_tokens

print(
    f"第一步: P(datawhale) = "
    f"{count_datawhale}/{total_tokens} = "
    f"{p_datawhale:.3f}"
)


# ==================================================
# 第二步：计算 P(agent | datawhale)
# ==================================================

# 将相邻单词组合为二元词组
#
# 得到：
# ('datawhale', 'agent')
# ('agent', 'learns')
# ('learns', 'datawhale')
# ('datawhale', 'agent')
# ('agent', 'works')
bigrams = zip(tokens, tokens[1:])

# 统计每种二元词组出现的次数
bigram_counts = collections.Counter(bigrams)

# 统计 datawhale agent 出现的次数
count_datawhale_agent = bigram_counts[
    ("datawhale", "agent")
]

# 条件概率：
# P(agent | datawhale)
# = datawhale agent 出现次数 / datawhale 出现次数
p_agent_given_datawhale = (
    count_datawhale_agent / count_datawhale
)

print(
    f"第二步: P(agent|datawhale) = "
    f"{count_datawhale_agent}/{count_datawhale} = "
    f"{p_agent_given_datawhale:.3f}"
)


# ==================================================
# 第三步：计算 P(learns | agent)
# ==================================================

# 统计 agent learns 出现的次数
count_agent_learns = bigram_counts[
    ("agent", "learns")
]

# 统计单词 agent 出现的总次数
count_agent = tokens.count("agent")

# 条件概率：
# P(learns | agent)
# = agent learns 出现次数 / agent 出现次数
p_learns_given_agent = (
    count_agent_learns / count_agent
)

print(
    f"第三步: P(learns|agent) = "
    f"{count_agent_learns}/{count_agent} = "
    f"{p_learns_given_agent:.3f}"
)


# ==================================================
# 最后：计算整个短句的近似概率
# ==================================================

# 二元模型假设：
# 下一个单词只取决于它前面的一个单词
#
# P(datawhale agent learns)
# ≈ P(datawhale)
# × P(agent | datawhale)
# × P(learns | agent)
p_sentence = (
    p_datawhale
    * p_agent_given_datawhale
    * p_learns_given_agent
)

print(
    f"最后: P('datawhale agent learns') ≈ "
    f"{p_datawhale:.3f} * "
    f"{p_agent_given_datawhale:.3f} * "
    f"{p_learns_given_agent:.3f} = "
    f"{p_sentence:.3f}"
)