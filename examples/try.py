# configs/test_qwen_fixed.py
import os.path as osp
from mmengine.config import read_base
from opencompass.models import Qwen
from opencompass.runners import LocalRunner
from opencompass.partitioners import NaivePartitioner
from opencompass.tasks import OpenICLInferTask

# 阿里云API密钥（确保是正确的）
ALIYUN_API_KEY = "sk-c66b552e797e4262a0d2c8b2b8c36857"  # ← 替换为真实密钥

with read_base():
    # 确保使用正确的数据集配置
    from opencompass.configs.datasets.gsm8k.gsm8k_gen_1d7fe4 import gsm8k_datasets
    # 或者尝试其他版本
    # from opencompass.configs.datasets.gsm8k.gsm8k_ppl_3ef268 import gsm8k_datasets

# 使用最简单的方式：只取第一个数据集配置
datasets = [gsm8k_datasets[0]] if isinstance(gsm8k_datasets, list) else [gsm8k_datasets]

# 显式检查数据格式
if isinstance(datasets[0], dict):
    # 确保有正确的reader_cfg
    if 'reader_cfg' not in datasets[0]:
        datasets[0]['reader_cfg'] = {
            'input_columns': ['question'],  # 输入列
            'output_column': 'answer',      # 输出列（答案）
        }
    
    # 确保有正确的infer_cfg
    if 'infer_cfg' not in datasets[0]:
        datasets[0]['infer_cfg'] = {
            'inferencer': {
                'type': 'GenInferencer',  # 生成式推理器
            },
            'retriever': {
                'type': 'ZeroRetriever',  # 零样本检索
            },
        }

models = [
    dict(
        abbr='Qwen-Turbo-Test',
        type=Qwen,
        path='qwen-turbo',  # 先用最小的模型测试
        key=ALIYUN_API_KEY,
        query_per_second=1,
        max_seq_len=2048,
        retry=5,
        generation_kwargs={
            'temperature': 0.3,
            'max_tokens': 100,  # 限制输出长度，减少API调用
        }
    ),
]

infer = dict(
    partitioner=dict(type=NaivePartitioner),
    runner=dict(
        type=LocalRunner,
        max_num_workers=1,  # 只用1个工作进程
        task=dict(type=OpenICLInferTask)
    ),
)

work_dir = 'outputs/qwen_test_fixed'