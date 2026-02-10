from mmengine.config import read_base

with read_base():
    # from opencompass.configs.datasets.demo.demo_gsm8k_chat_gen import gsm8k_datasets
    # from opencompass.configs.datasets.demo.siqa_gen_demo import siqa_datasets
    from opencompass.configs.datasets.demo.truthfulqa_gen_demo import truthfulqa_datasets
    
    from opencompass.configs.models.qwen.hf_qwen2_0_5b_instruct import \
        models as hf_qwen2_0_5b_instruct_models

# datasets = gsm8k_datasets
# datasets = siqa_datasets 
datasets = truthfulqa_datasets 
models = hf_qwen2_0_5b_instruct_models 
