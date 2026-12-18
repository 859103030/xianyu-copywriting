"""Validate literal structure and supplied semantic review, not actual conversion or compliance."""
import json, sys, re
from validate_quality import validate, norm
WEIGHTS=dict(search=20,audience=10,opening=10,benefits=15,objections=15,selection=10,consultation=10,natural=5,diversity=5)
GATES='fabricated_facts fabricated_social_proof price_variant irrelevant_brand false_promotion platform_violation unconfirmed_promise unfair_after_sales missing_specific_cta mechanical_duplicates'.split()

def check(data):
    old=validate(data); product=data['product']; drafts=data['drafts']; results=[]
    for i,(d,q) in enumerate(zip(drafts,old['drafts'])):
        issues=[]; unknown=[]; scores=d.get('score',{}); gates=d.get('gates',{}); body=d['body']; total=0
        for k,cap in WEIGHTS.items():
            x=scores.get(k,{}); v=x.get('points'); e=x.get('evidence')
            if type(v)!=int or not 0<=v<=cap or not isinstance(e,str) or not e.strip(): issues.append('invalid score:'+k)
            else: total+=v
        for k in GATES:
            x=gates.get(k,{}); status=x.get('status'); e=x.get('evidence')
            if status not in ('clear','fail','unknown') or not isinstance(e,str) or not e.strip(): issues.append('invalid gate:'+k)
            elif status=='fail': issues.append('semantic fail:'+k)
            elif status=='unknown': unknown.append(k)
        for k in ('opening','consultation'):
            x=d.get(k,'');
            if not x or x not in body: issues.append('missing actual '+k)
        if not d.get('consultation_reason','').strip(): issues.append('missing consultation reason')
        if not d.get('strategy','').strip(): issues.append('missing strategy')
        heads=re.findall(r'^【([^】]+)】\s*$',body,re.M)
        if len(heads)!=3 or not re.match(r'产品特点',heads[0]) or not re.search(r'款式|规格|资料内容',heads[1]) or not re.search(r'购买.*须知',heads[2]): issues.append('five-part structure')
        if d.get('title_phrase_groups') is None: issues.append('missing title_phrase_groups')
        if q.get('phrase_issues'): issues.extend('title phrase:'+x for x in q['phrase_issues'])
        if q['removed_fixed_phrases_found']: issues.append('removed fixed phrases')
        if not q['prefix_present'] or q['core_missing']: issues.append('prefix/core')
        if q['required_info_anchor_missing']: issues.append('missing literal fact anchors')
        if q['length_ok'] is False: issues.append('actual title exceeds known limit')
        if q['emoji_found']: issues.append('emoji or emoticon in listing')
        if q['count']>6: issues.append('keyword target exceeds six')
        if q['count']<4 and not d.get('title_exception','').strip(): issues.append('keyword target missed without reason')
        if q['source_unique_terms_missing'] and not d.get('source_exception','').strip(): issues.append('source coverage gap without reason')
        if '859103030' in d['title']+body: issues.append('support contact in listing')
        if product['delivery']=='courier' and not (('验货' in body or '检查' in body) and '签收' in body and ('拍照' in body or '录像' in body) and ('联系' in body or '沟通' in body)): issues.append('courier inspection anchors')
        if product['delivery']=='pickup' and not ('当面' in body and ('检查' in body or '核对' in body)): issues.append('pickup inspection anchors')
        if product['kind']=='digital' and re.search(r'快递|签收|拒收',body): issues.append('physical delivery language in digital listing')
        if product.get('measured_dimensions') and not ('测量' in body and '误差' in body): issues.append('measurement note missing')
        if total<85: issues.append('supplied semantic score below 85')
        if len(drafts)>1:
            for j,o in enumerate(drafts):
                if j!=i and (norm(body)==norm(o['body']) or norm(d.get('opening',''))==norm(o.get('opening','')) or norm(d.get('consultation_reason',''))==norm(o.get('consultation_reason',''))): issues.append('exact duplicate opening/body/consultation reason'); break
        if len(drafts)==3 and len({x.get('strategy') for x in drafts})!=3: issues.append('three strategy labels not distinct')
        results.append(dict(index=i+1,score_from_supplied_review=total,issues=issues,unknown_semantic_gates=unknown,structural_review_status='needs_revision' if issues else 'needs_verification' if unknown else 'no_listed_structural_issue',title_count=q['count'],title_chars=q['title_chars'],length_ok=q['length_ok']))
    return dict(drafts=results,legacy=old,limitations='Checks literals, structure and supplied review only. Scores and semantic gates are not independently inferred. No market, platform or legal verification.')
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as f: print(json.dumps(check(json.load(f)),ensure_ascii=False,indent=2))
