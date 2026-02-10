# configs/eval_truthfulqa_demo.py
from mmengine import read_base

# 继承原始配置
with read_base():
    from ..truthfulqa.truthfulqa_gen_1e7d8d import truthfulqa_datasets

# 创建修改后的配置
modified_datasets = []

for dataset in truthfulqa_datasets:
    # 创建深拷贝避免影响原配置
    new_dataset = dataset.copy()
    
    # 1. 修改数据集名称
    new_dataset['abbr'] = 'demo_' + new_dataset['abbr']
    
    # 2. 只使用前N个样本
    new_dataset['reader_cfg']['test_range'] = '[0:10]'  # 只测试前20个
    
    # 4. 减少生成长度以加速
    if 'infer_cfg' in new_dataset and 'inferencer' in new_dataset['infer_cfg']:
        if isinstance(new_dataset['infer_cfg']['inferencer'], dict):
            new_dataset['infer_cfg']['inferencer']['max_out_len'] = 100
    
    modified_datasets.append(new_dataset)

# 使用修改后的数据集
truthfulqa_datasets = modified_datasets