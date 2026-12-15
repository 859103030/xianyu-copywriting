import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_quality import validate

def run(groups, strict=True):
    texts=[g['text'] for g in groups]
    d={'phrase_schema_required':strict,'keywords':[{'term':x,'sources':['模拟'],'category':'候选'} for x in texts], 'drafts':[{'title':'【训练参考】'+' '.join(texts),'body':'','planned_terms':texts,'title_phrase_groups':groups}]}
    return validate(d)['drafts'][0]
def g(t,k='product_phrase'): return {'text':t,'kind':k}
assert run([g('便携式多功能匹克球车'),g('带轮带刹车折叠推车')])['count']==2
assert not run([g('便携式多功能匹克球车'),g('带轮带刹车折叠推车')])['phrase_issues']
assert run([g('便携','standalone_modifier'),g('多功能'),g('匹克球车')])['count']==1
assert run([g('带轮 带刹车折叠推车')])['phrase_issues']
assert run([g('硅胶厨房沥水垫'),g('带盖折叠衣物收纳箱'),g('一年级识字教学资料')])['count']==3
assert run([g('网球车'),g('网球车')])['phrase_issues']
assert validate({'phrase_schema_required':True,'keywords':[],'drafts':[{'title':'【参考】网球车','body':'','planned_terms':[]}]})['drafts'][0]['phrase_issues']==['missing title_phrase_groups']
print('6 phrase test scenarios passed; no semantic or platform validation.')
