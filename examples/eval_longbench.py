from mmengine.config import read_base

with read_base():
    # from opencompass.configs.datasets.demo.demo_gsm8k_chat_gen import gsm8k_datasets
    from opencompass.configs.datasets.demo.longbench_gen_demo import LongBench_2wikimqa_datasets
    
    from opencompass.configs.models.qwen.hf_qwen2_0_5b_instruct import \
        models as hf_qwen2_0_5b_instruct_models

# datasets = gsm8k_datasets
datasets = LongBench_2wikimqa_datasets
models = hf_qwen2_0_5b_instruct_models 
