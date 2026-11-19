import collections
corpus="datawhale agent learns, datawhale agent works"
tokens=corpus.split()
total_len=len(tokens)
count_agent=tokens.count("agent")
p_agent=count_agent/total_len
print(f"第一步："
      f"p_agent="
      f"{count_agent}/{total_len}="
      f"{p_agent:.3f}"
      )
bigrams=zip(tokens,tokens[1:])
bigram_count=collections.Counter(bigrams)
count_agentworks=bigram_count['agent', 'works']
p_agent_works=count_agentworks/count_agent
print(f"第二步："
      f"p_agent_works="
      f"{count_agentworks}/{count_agent}="
      f"{p_agent_works:.3f}")
p=p_agent*p_agent_works
print(f"第三步："
      f"p="
      f"{p_agent}*{p_agent_works}="
      f"{p:.3f}")