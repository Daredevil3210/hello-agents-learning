"""在本地运行 Qwen3-0.6B，并比较不同采样参数对回答的影响。

首次执行会下载模型文件；模型会缓存在本机，后续执行不需要重复下载。
安装依赖：pip install torch transformers modelscope
运行命令：python Qwen3_sampling_experiment.py
"""

import torch
from modelscope import snapshot_download
from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed


# ModelScope 上的模型名称。snapshot_download 会返回下载到本地缓存的目录。
MODEL_ID = "Qwen/Qwen3-0.6B"

# 固定问题可让每种参数设置在相同条件下比较。
MESSAGES = [
    {"role": "system", "content": "你是一位简洁、准确的中文助手。"},
    {"role": "user", "content": "请用一个生动的比喻解释什么是机器学习。"},
]

# do_sample=False 时，模型每一步总是选择概率最高的 Token，输出最稳定。
# do_sample=True 时，temperature、top_p、top_k 才会参与随机采样。
EXPERIMENTS = [
    {
        "name": "1. 确定性输出（贪心解码）",
        "params": {"do_sample": False},
    },
    {
        "name": "2. 保守采样（temperature=0.3, top_p=0.8）",
        "params": {"do_sample": True, "temperature": 0.3, "top_p": 0.8, "top_k": 20},
    },
    {
        "name": "3. 平衡采样（temperature=0.7, top_p=0.9）",
        "params": {"do_sample": True, "temperature": 0.7, "top_p": 0.9, "top_k": 50},
    },
    {
        "name": "4. 发散采样（temperature=1.2, top_p=0.95）",
        "params": {"do_sample": True, "temperature": 1.2, "top_p": 0.95, "top_k": 100},
    },
]


def generate_response(model, tokenizer, device, parameters):
    """将对话编码、生成，并仅返回模型新生成的回答文本。"""
    prompt = tokenizer.apply_chat_template(
        MESSAGES,
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False,  # 关闭 Qwen3 的思考模式，使比较聚焦于最终回答。
    )
    inputs = tokenizer(prompt, return_tensors="pt").to(device)

    with torch.inference_mode():  # 推理时关闭梯度计算，降低显存占用。
        output_ids = model.generate(
            **inputs,
            max_new_tokens=160,
            pad_token_id=tokenizer.eos_token_id,
            **parameters,
        )

    # generate 返回的序列前半部分是 prompt，后半部分才是新回答。
    new_token_ids = output_ids[:, inputs.input_ids.shape[1]:]
    return tokenizer.batch_decode(new_token_ids, skip_special_tokens=True)[0].strip()


def main():
    # 有可用 NVIDIA GPU 时使用 CUDA，否则使用 CPU（CPU 推理会更慢）。
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"运行设备：{device}")

    print("正在下载或读取本地模型缓存...")
    model_dir = snapshot_download(MODEL_ID)
    tokenizer = AutoTokenizer.from_pretrained(model_dir)
    model = AutoModelForCausalLM.from_pretrained(model_dir, torch_dtype=dtype).to(device)
    model.eval()  # 切换至推理模式，关闭训练专用行为。

    # 固定随机种子，保证同一组随机采样参数多次运行时可复现。
    set_seed(42)

    for experiment in EXPERIMENTS:
        print(f"\n{'=' * 60}\n{experiment['name']}")
        print(f"参数：{experiment['params']}")
        response = generate_response(model, tokenizer, device, experiment["params"])
        print(f"回答：\n{response}")


if __name__ == "__main__":
    main()
