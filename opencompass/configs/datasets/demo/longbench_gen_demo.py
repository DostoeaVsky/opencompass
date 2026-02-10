from mmengine import read_base

with read_base():
    from ..longbench.longbench2wikimqa.longbench_2wikimqa_gen_6b3efc import LongBench_2wikimqa_datasets

LongBench_2wikimqa_datasets[0]['abbr'] = 'demo_' + LongBench_2wikimqa_datasets[0]['abbr']
LongBench_2wikimqa_datasets[0]['reader_cfg']['test_range'] = '[0:5]'
