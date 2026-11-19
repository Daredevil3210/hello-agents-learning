# 指定 Hugging Face 镜像站，下载模型时可减少网络连接中断的问题。
import os

os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# 模型在 Hugging Face 上的标识。这里使用 Qwen 1.5 的 0.5B 对话模型。
model_id = "Qwen/Qwen1.5-0.5B-Chat"

# 选择模型运行设备：有可用 NVIDIA GPU 时使用 CUDA，否则使用 CPU。
# GPU 通常生成得更快，但需要安装支持 CUDA 的 PyTorch。
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# 加载分词器。它负责在普通文本与模型所需的 Token ID 之间转换。
# 第一次运行会下载文件，之后通常读取本地缓存。
tokenizer = AutoTokenizer.from_pretrained(model_id)

# 加载因果语言模型的权重，并将模型移动到选定设备。
# 这类模型会根据已有内容逐个预测后续 Token。
model = AutoModelForCausalLM.from_pretrained(model_id).to(device)

print("模型和分词器加载完成！")

# 用角色和内容表示一段对话。
# system 约束助手行为；user 是本次发送给模型的问题。
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "你好，请介绍你自己。"}
]

# 按 Qwen 定义的聊天模板，将对话格式化成模型能理解的提示词。
# tokenize=False：此处只生成字符串，暂不转成 Token。
# add_generation_prompt=True：在末尾加入“轮到助手回答”的标记。
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

# 将提示词编码为 PyTorch 张量，并移动到与模型相同的设备。
# input_ids 是每个 Token 对应的整数编号。
model_inputs = tokenizer([text], return_tensors="pt").to(device)

print("编码后的输入文本：")
print(model_inputs)

# 让模型依据输入自回归生成后续内容。
# max_new_tokens 限制最多新生成 512 个 Token，避免回答无限延长。
# Token 不等同于汉字或单词，一个 Token 可能对应完整词的一部分。
generated_ids = model.generate(
    model_inputs.input_ids,
    max_new_tokens=512
)

# generate 的结果包含“输入提示词 + 新生成的回答”。
# 对每条结果去掉输入的前缀，只保留模型生成的 Token ID。
# zip 写法也支持将来一次输入多条提示词的情况。
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

# 将生成结果的 Token ID 解码为可读文本，并去除特殊控制标记。
# 本例只有一条输入，所以通过 [0] 取出第一条回答。
response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("\n模型的回答：")
print(response)
