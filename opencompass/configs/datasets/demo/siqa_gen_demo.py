from mmengine import read_base

with read_base():
    from ..siqa.siqa_gen_18632c import siqa_datasets

siqa_datasets[0]['abbr'] = 'demo_' + siqa_datasets[0]['abbr']
siqa_datasets[0]['reader_cfg']['test_range'] = '[0:5]'
