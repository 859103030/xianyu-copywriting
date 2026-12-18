"""Offline literal quality checks. Python 3 standard library only."""
import json, sys, re, unicodedata
from collections import defaultdict

def norm(s):
    return unicodedata.normalize('NFKC', s).casefold()

# Conservative Unicode emoji/pictograph filter; semantic review also checks ASCII emoticons.
EMOJI_RE = re.compile(r'[\U0001F000-\U0001FAFF\u2600-\u27BF\u2300-\u23FF\u2B00-\u2BFF\u2190-\u21FF\uFE0E\uFE0F\u200D\u20E3\u00A9\u00AE\u203C\u2049\u2122\u2139\u3030\u303D\u3297\u3299\U000E0020-\U000E007F]')
ASCII_FACE_RE = re.compile(r'(?<!\w)(?:[:;=8][-^]?[)DPp(]|[)D][-^]?[:;=]|\^_\^|T_T|QAQ|[Oo]_[Oo]|[><]_[><])(?!\w)')
def emoji_found(s):
    return bool(EMOJI_RE.search(s) or ASCII_FACE_RE.search(s))

def validate(data):
    terms={}
    for k in data['keywords']:
        t=norm(k['term']).strip()
        if len(t)<2: continue
        if t not in terms: terms[t]={'term':k['term'],'sources':set(),'category':k.get('category','')}
        terms[t]['sources'].update(k.get('sources',[]))
    sources=defaultdict(set)
    for t,k in terms.items():
        for s in k['sources']: sources[s].add(t)
    total_title=set(); total_all=set(); results=[]
    for d in data['drafts']:
        title=d['title']; body=d['body']; stripped=re.sub(r'^\s*【[^】]+】\s*','',title); text=norm(stripped); full=norm(body)
        planned=list(dict.fromkeys(norm(t).strip() for t in d['planned_terms']))
        used=set(); occupied=set()
        # longest first, count one non-overlapping occurrence per distinct planned term
        for t in sorted(planned,key=lambda t:(-len(t),t)):
            if t not in terms: continue
            for m in re.finditer(re.escape(t),text):
                span=set(range(m.start(),m.end()))
                if not span & occupied:
                    occupied.update(span); used.add(t); break
        phrase_issues=[]
        groups=d.get('title_phrase_groups')
        if groups is not None:
            if not isinstance(groups,list):
                phrase_issues.append('invalid phrase groups'); groups=[]
            valid=[]; rendered=[]
            for g in groups:
                if not isinstance(g,dict) or not isinstance(g.get('text'),str) or g.get('kind') not in ('product_phrase','standalone_modifier','other'):
                    phrase_issues.append('invalid phrase group'); continue
                raw=g['text']; t=norm(raw).strip(); rendered.append(raw)
                if not t or raw!=raw.strip(): phrase_issues.append('invalid phrase whitespace')
                if re.search(r'[\u3400-\u9fff]\s+[\u3400-\u9fff]',raw): phrase_issues.append('split Chinese phrase:'+raw)
                if g['kind']=='standalone_modifier' or re.fullmatch(r'便携(?:式)?|多功能|铝合金|牛津布|万向轮|带轮|带刹车|折叠收纳|加厚钢管|\d+寸轮',raw):
                    phrase_issues.append('standalone modifier:'+raw); continue
                if t in valid: phrase_issues.append('duplicate phrase:'+raw)
                if t not in terms or t not in planned: phrase_issues.append('unregistered phrase:'+raw); continue
                valid.append(t)
            if norm(' '.join(rendered))!=text.strip(): phrase_issues.append('phrase groups do not reproduce title')
            used=set(valid) if not any(x=='phrase groups do not reproduce title' for x in phrase_issues) else set()
        elif data.get('phrase_schema_required'):
            phrase_issues.append('missing title_phrase_groups')
            used=set()
        all_title={t for t in terms if t in text}; all_used=all_title|{t for t in terms if t in full}
        total_title.update(all_title); total_all.update(all_used)
        missing=[x['label'] for x in data.get('required_info',[]) if not any(norm(a) in full for a in x['anchors'] if a)]
        core_missing=[t for t in data.get('core_terms',[]) if norm(t) not in text]
        cap=data.get('max_title_chars'); length_ok=None if cap is None else len(title)<=cap
        missing_sources=[s for s,ts in sources.items() if not any(t in all_title and len(terms[t]['sources'])==1 for t in ts) and any(len(terms[t]['sources'])==1 for t in ts)]
        results.append({'title':title,'phrase_issues':phrase_issues,'phrase_validation_mode':'full_groups' if groups is not None else 'legacy','count':len(used),'count_target_met':4<=len(used)<=6,'emoji_found':emoji_found(title+'\n'+body),'counted_terms':[terms[t]['term'] for t in sorted(used)],'unmatched_or_overlapping_planned_terms':[t for t in planned if t not in used],'prefix_present':bool(re.match(r'^\s*【[^】]+】',title)),'title_chars':len(title),'length_ok':length_ok,'core_missing':core_missing,'source_unique_terms_missing':missing_sources,'required_info_anchor_missing':missing,'required_info_anchor_coverage':None if not data.get('required_info') else round(100*(1-len(missing)/len(data['required_info'])),1),'removed_fixed_phrases_found':[p for p in ['具体邮费、配送方式及发货时间请拍前沟通','售后按照闲鱼平台规则处理'] if p in body]})
    return {'drafts':results,'source_coverage':{s:{'eligible':len(ts),'title_used':len(ts&total_title),'title_pct':round(100*len(ts&total_title)/len(ts),1),'all_used':len(ts&total_all),'all_pct':round(100*len(ts&total_all)/len(ts),1)} for s,ts in sorted(sources.items())},'limitations':'Literal matching only; semantic relevance, independent search intent, factual accuracy and compliance require AI review. Unknown length is not verified.'}

if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit('Usage: python validate_quality.py input.json')
    with open(sys.argv[1],encoding='utf-8') as f: data=json.load(f)
    print(json.dumps(validate(data),ensure_ascii=False,indent=2))
