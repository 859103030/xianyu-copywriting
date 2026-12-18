"""Offline, authored synthetic fixtures; not a live LLM/client integration test."""
import sys,json,copy,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from validate_conversion import check,WEIGHTS,GATES
# Each fixture: name, kind, delivery, multivariant, measured, facts, keywords, 3 openings, 3 consultation hooks, 3 reasons, selection, buyer notice, qualification uncertain
cases=[
('多规格运动器材','physical','courier',True,True,['可折叠支架','底部带轮','50cm小号','90cm大号','小号80元','大号120元'], '网球车 网球捡球车 训练球车 多球训练 网球教学 球场器材 折叠球车 带轮球车 网球收纳 教练用球车 个人练球 球具整理 50cm小号 90cm大号 网球训练器材', ['多球训练时，球集中放在车里，不用每次提着球袋走。','教练在球场来回换位置，带轮球车可以直接推着走。','想在两种高度之间选一个，先看看站着取球和收纳的需求。'], ['平时自己练球还是带课？可以先说一下使用场景，再确认尺寸。','家里收纳位置有多大？拍前可以先核对折叠后的实际占用空间。','习惯站着取球还是坐着整理？可以先确认哪种高度合适。'], ['训练场景','收纳空间','取球高度'], '页面标价对应50cm小号，小号80元；90cm大号，大号120元。常站着取球可考虑大号，收纳空间有限可先核对小号尺寸。手工测量，可能存在少许误差，合理误差范围内请勿仅以此为由申请退换货。', '',False),
('单规格日常用品','physical','courier',False,False,['硅胶沥水垫','灰色','单片装','可水洗','售价15元'], '硅胶沥水垫 水槽垫 厨房沥水垫 台面垫 碗杯沥水 厨房台面 灰色硅胶垫 水洗沥水垫 单片装 洗杯用品 厨房用品 水槽旁收纳 餐具晾放 洗碗辅助 台面整理', ['洗完杯子没地方临时放？水槽旁铺个沥水垫，集中晾放。','厨房台面经常摆着刚洗好的餐具，可以用一块垫子集中放。','只需要一片日常沥水垫的朋友，可以先看材质和包装数量。'], ['水槽旁主要放杯子还是碗？可以先确认摆放需求。','台面可用空间有限的话，拍前可以先核对实际尺寸。','如果在意清洗方式，可以先确认是否适合自己的使用习惯。'], ['餐具用途','台面空间','清洗方式'], '灰色硅胶沥水垫，单片装，售价15元；只有这一款。适合水槽旁有临时晾放餐具需求的人，尺寸未确认，不保证适合所有台面。','',False),
('数码电子配件','physical','courier',False,False,['USB-C转HDMI转接器','支持视频输出的USB-C设备','单个转接器','售价35元','无附赠线材'], 'USB-C转HDMI转接器 Type-C转HDMI 视频转接器 显示器连接 外接屏幕 电脑转接头 投影连接 USB-C配件 HDMI转换头 办公外接屏 笔记本配件 视频输出 单个转接器 转接配件 外接显示', ['办公时想把支持视频输出的USB-C设备接到显示器，可以用这个转接器。','开会接投影前，先确认设备接口具备视频输出能力，避免买错。','不是所有USB-C接口都能输出视频，拍前先看设备型号。'], ['可以发一下设备型号，先确认是否具备视频输出条件。','显示器或投影是什么接口？可以先核对连接需求。','手头是否已有HDMI线材？拍前可以确认所需配件。'], ['设备型号','显示接口','线材配置'], '单个USB-C转HDMI转接器，售价35元，无附赠线材。仅适用于支持视频输出的USB-C设备；分辨率等未确认，不作承诺。','',False),
('家居收纳用品','physical','courier',False,True,['布艺收纳箱','可折叠','40×30×25cm','米色','售价29元'], '布艺收纳箱 折叠收纳箱 衣柜整理箱 家居收纳 换季衣物 衣物整理 米色收纳箱 布艺箱 卧室收纳 衣柜储物 折叠储物箱 家用整理箱 40cm收纳箱 叠放衣物 收纳用品', ['换季衣物零散放在衣柜里，可以集中装进收纳箱。','不常用的箱子放着占空间，这款不用时可以折叠起来。','想放进衣柜格子里，先对照箱子的长宽高。'], ['衣柜格子的长宽高可以先量一下，拍前核对是否放得下。','主要收纳换季衣服还是杂物？可以先确认使用需求。','如果在意颜色搭配，可以先核对米色是否合适。'], ['柜内尺寸','收纳用途','颜色搭配'], '米色布艺收纳箱，售价29元，单款40×30×25cm。手工测量，可能存在少许误差，合理误差范围内请勿仅以此为由申请退换货。先测摆放空间，留出取放余量。','',False),
('二手闲置商品','physical','pickup',False,False,['二手台灯','开关正常','底座有划痕','仅台灯','售价25元'], '二手台灯 桌面照明 学习台灯 书桌台灯 闲置台灯 台灯转让 床头照明 桌灯 二手桌灯 日常照明 书房用品 自提台灯 开关正常 底座划痕 旧台灯', ['书桌需要一盏普通台灯，可以看看这盏二手的，底座有划痕。','如果主要想补一个桌面照明，先看看实际功能状态和瑕疵。','在意成色的朋友先注意底座划痕，这盏灯开关正常。'], ['比较在意底座划痕的，可以先确认具体瑕疵情况。','打算放在书桌还是床头？可以先核对使用位置。','自提前可以确认交接地点和可当面检查的时间。'], ['瑕疵细节','摆放位置','自提交接'], '二手台灯，售价25元，仅台灯；开关正常，底座有划痕。适合接受现有成色且需要普通桌面照明的人，不保证未核实的亮度等参数。','自提时请当面检查外观、开关状态及已说明的划痕，有异常及时沟通。',False),
('教师教学资料','digital','digital',False,False,['自编一年级语文识字练习','PDF','12页','可打印','售价9元'], '一年级语文识字练习 小学语文 识字练习 课堂练习 课后复习 生字巩固 语文资料 PDF练习 可打印资料 低年级语文 识字教学 语文教师 练习册 12页练习 小学识字', ['一年级识字课后想安排一些巩固练习，可以看看这份自编资料。','老师准备课堂练习时，可以先核对练习内容是否符合当前教学进度。','给孩子复习生字前，先看看资料适用年级和文件格式。'], ['不确定是否符合当前教学进度，可以先确认涉及的识字内容。','是课堂练习还是课后巩固？可以先核对用途。','需要打印使用的话，可以先确认PDF格式是否适合。'], ['教学进度','课堂用途','打印格式'], '自编一年级语文识字练习，PDF共12页，可打印，售价9元。单份资料，适合一年级识字练习；不承诺提分，教材版本未确认。','交付方式待核实，收到文件后核对页数、格式及是否可正常打开，异常及时沟通。',True),
('虚拟知识付费商品','digital','digital',False,False,['原创个人记账入门教程','PDF','20页','包含收支分类和月度整理','售价19元'], '个人记账教程 记账入门 收支分类 月度整理 预算记录 财务整理 日常记账 PDF教程 记账方法 新手记账 个人收支 电子教程 20页教程 记账学习 账目整理', ['刚开始记账，不知道怎么给日常支出分类？这份教程从基础整理讲起。','月底想回看收支，可以先了解分类和月度整理方法。','不确定是不是适合新手，可以先看内容范围和文件格式。'], ['如果已经开始记账但分类不清，可以先核对教程内容。','主要想整理日常收支还是做月度回顾？可以先确认章节范围。','如果只接受某种文件格式，可以先核对PDF是否合适。'], ['分类问题','回顾需求','文件格式'], '原创个人记账入门教程，PDF共20页，包含收支分类和月度整理，售价19元。仅提供教程，不承诺收益或代记账服务。','交付方式待核实，收到文件后核对内容、页数及打开情况，有异常及时沟通。',True),
('个性化定制商品','physical','courier',False,False,['定制木质姓名牌','仅定制姓名文字','原木色','单个','售价39元'], '定制木质姓名牌 木质名牌 姓名定制 桌面名牌 原木色名牌 个性姓名牌 桌面摆件 姓名文字定制 木牌 定制桌牌 个人名牌 单个名牌 木质桌牌 桌面装饰 定制礼物', ['桌面需要一个写自己名字的牌子，可以定制姓名文字。','想送一份带名字的小礼物，先确认需要定制的姓名。','只需要文字姓名定制的朋友，可以看看这款原木色木牌。'], ['拍前可以先发需要定制的姓名，核对文字。','如果是送礼用，可以先确认姓名写法是否正确。','有其他图案需求的话可以先问清楚；目前只确认支持姓名文字。'], ['文字核对','送礼姓名','定制范围'], '原木色定制木质姓名牌，单个售价39元，仅定制姓名文字；不承诺图案、尺寸变化或其他定制服务。下单前确认姓名文字。','',False)]
# Real authored benefits, not inferred platform data. Each list serves as the confirmed facts + plausible value mapping.
benefits=[
['可折叠支架，练完可以收起来，减少闲置空间。','底部带轮，球场内换位置不用一直拎球袋。','50cm小号可先按摆放空间选。','90cm大号可按站立取球需求选。','小号80元、大号120元，两个价格分别对应实际款式。'],
['硅胶沥水垫，洗好的杯碗可集中放置。','可水洗，日常清理可以直接用水。','灰色，选购时可以按台面颜色搭配。','单片装，适合只需要一块垫子的场景。','售价15元，买前可直接确认预算。'],
['USB-C转HDMI转接器，用于符合条件的外接显示连接。','支持视频输出的USB-C设备才适用，先确认设备能力。','单个转接器，不会误以为是整套设备。','无附赠线材，手头没有线材需另外准备。','售价35元，价格对应这一个转接器。'],
['布艺收纳箱，换季衣物可集中放。','可折叠，不用时可以收起来。','40×30×25cm，先核对柜内空间。','米色，适合按家中配色考虑。','售价29元，买前可核对预算。'],
['二手台灯，可用于普通桌面照明。','开关正常，交接时可以重点检查开关。','底座有划痕，介意成色的先确认。','仅台灯，避免误以为附送其他物件。','售价25元，按现有状态考虑是否合适。'],
['自编一年级语文识字练习，用于识字巩固。','PDF格式，使用前可先确认设备能打开。','12页，明确资料范围。','可打印，方便安排纸面练习。','售价9元，价格对应这一份资料。'],
['原创个人记账入门教程，可先了解基础记账方法。','包含收支分类和月度整理，分别对应日常分类与月底回顾。','PDF格式，先确认阅读设备。','20页，明确资料范围。','售价19元，价格对应这一份教程，不包含代记账。'],
['定制木质姓名牌，用于展示姓名。','仅定制姓名文字，避免误以为支持图案定制。','原木色，可按摆放风格考虑。','单个，明确数量。','售价39元，价格对应一个姓名牌。']]

def fixture(idx):
    name,kind,delivery,multi,measured,facts,terms,openings,ctas,reasons,selection,notice,unknown=cases[idx]; terms=terms.split()
    if not notice: notice='收到快递后请尽量先验货再签收，检查外观、配件及明显质量问题，有异常及时拍照留证并联系我沟通。'
    # Synthetic source labels explicitly AI only; no pretend real platform collection.
    data={'product':dict(kind=kind,delivery=delivery,multiple_variants=multi,measured_dimensions=measured), 'keywords':[dict(term=t,sources=['AI推导（模拟）'],category='候选词') for t in terms], 'core_terms':[terms[0]], 'required_info':[dict(id=f'F{j}',label=f,anchors=[f]) for j,f in enumerate(facts)],'max_title_chars':None,'phrase_schema_required':True,'drafts':[]}
    for j in range(3):
        # intentionally concise fixtures; not a production LLM generation. Use different openings, reorder benefits, vary CTA.
        b=benefits[idx]; order=[list(range(5)),[1,0,3,2,4],[4,2,3,0,1]][j]
        body=openings[j]+'\n\n【产品特点】\n'+'\n'.join(b[k] for k in order)+'\n\n【'+('资料内容' if kind=='digital' else '款式' if multi else '产品规格')+'】\n'+selection+'\n\n【购买须知】\n1、'+notice+'\n2、'+ctas[j]
        # Test inputs contain model-authored ratings, not measured quality. Conservative rubric, explicit evidence per key.
        pts={'search':13,'audience':9,'opening':9,'benefits':12,'objections':12,'selection':9,'consultation':10,'natural':5,'diversity':4}
        ev={'search':'候选词为模拟推导，未核实搜索热度和平台长度。','audience':openings[j],'opening':openings[j],'benefits':b[order[0]],'objections':selection,'selection':selection,'consultation':ctas[j],'natural':'具体使用表达，未添加虚构个人经历。','diversity':'不同开头、卖点顺序和咨询原因；主体事实保持一致。'}
        gate={k:{'status':'clear','evidence':'仅按本测试给定事实复核；非平台或法律结论。'} for k in GATES}
        # Offline category admission not verified for any fixture; digital also has missing delivery.
        gate['platform_violation']={'status':'unknown','evidence':'未实时核验闲鱼类目及准入规则。'}
        prefix=['用途参考','使用场景','选购参考'][j]
        arranged=([terms[0]]+terms[1+j:]+terms[1:1+j])[:5]
        d=dict(title='【'+prefix+'】'+' '.join(arranged),body=body,planned_terms=arranged,title_phrase_groups=[dict(text=t,kind='product_phrase') for t in arranged],strategy=['精准搜索','痛点需求','顾虑咨询'][j],opening=openings[j],consultation=ctas[j],consultation_reason=reasons[j],score={k:dict(points=v,evidence=ev[k]) for k,v in pts.items()},gates=gate,title_exception='',source_exception='只用模拟AI词，未提供真实跨平台素材。')
        data['drafts'].append(d)
    return data

def run():
    output=[]; folder=ROOT/'tests'/'fixtures'; folder.mkdir(exist_ok=True)
    for i,c in enumerate(cases):
        data=fixture(i); result=check(data); assert all(r['title_count']==5 for r in result['drafts']); assert all(not q['emoji_found'] and q['count_target_met'] for q in result['legacy']['drafts']); (folder/f'{i+1:02d}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)); output.append({'case':c[0],'results':result['drafts']})
    # deliberate regressions: each must produce relevant issue
    tests=[]
    def neg(name,idx,mutate,expected):
        d=fixture(idx); mutate(d); issues=check(d)['drafts'][0]['issues']; tests.append(dict(name=name,expected=expected,detected=expected in issues,issues=issues)); assert expected in issues,(name,issues)
    neg('咨询片段不存在',0,lambda d:d['drafts'][0].update(consultation='不存在的咨询'),'missing actual consultation')
    neg('虚拟误用签收',5,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body']+'快递签收'),'physical delivery language in digital listing')
    neg('标价语义失败',0,lambda d:d['drafts'][0]['gates']['price_variant'].update(status='fail'),'semantic fail:price_variant')
    neg('超长标题',0,lambda d:d.update(max_title_chars=10),'actual title exceeds known limit')
    neg('缺尺寸备注',3,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body'].replace('测量','').replace('误差','')),'measurement note missing')
    neg('恢复旧固定话术',1,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body']+'售后按照闲鱼平台规则处理'),'removed fixed phrases')
    neg('欢迎词微信泄漏',1,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body']+'859103030'),'support contact in listing')
    neg('评分超出范围',1,lambda d:d['drafts'][0]['score']['search'].update(points=21),'invalid score:search')
    neg('重复开头',1,lambda d:d['drafts'][0].update(opening=d['drafts'][1]['opening']),'exact duplicate opening/body/consultation reason')
    neg('关键词缺失无理由',0,lambda d:d['drafts'][0].update(title='【参考】网球车',title_phrase_groups=[dict(text='网球车',kind='product_phrase')],title_exception=''),'keyword target missed without reason')
    neg('关键事实锚点缺失',0,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body'].replace('小号80元','小号价格待定')),'missing literal fact anchors')
    def too_many(d):
        draft=d['drafts'][0]; terms=[k['term'] for k in d['keywords']][:7]
        draft.update(title='【参考】'+' '.join(terms),planned_terms=terms,title_phrase_groups=[dict(text=t,kind='product_phrase') for t in terms],title_exception='不得用理由豁免上限')
    neg('七组标题即使有理由也拒绝',0,too_many,'keyword target exceeds six')
    neg('正文表情',0,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body']+'😀'),'emoji or emoticon in listing')
    neg('标题表情',0,lambda d:d['drafts'][0].update(title=d['drafts'][0]['title']+'✅'),'emoji or emoticon in listing')
    neg('颜文字',0,lambda d:d['drafts'][0].update(body=d['drafts'][0]['body']+' ^_^'),'emoji or emoticon in listing')
    # Positive logic branch with explicitly artificial supplied ratings/gates; not an actual compliance finding.
    d=fixture(0)
    for draft in d['drafts']:
        draft['score']['search']['points']=15
        draft['gates']['platform_violation']={'status':'clear','evidence':'人工构造的测试输入：仅验证分支，不代表真实平台审核。'}
    branch=check(d)['drafts']; assert all(r['structural_review_status']=='no_listed_structural_issue' and r['score_from_supplied_review']==85 for r in branch)
    # Cross-platform source utilization and non-overlap legacy regression
    from validate_quality import validate
    legacy=json.loads((ROOT/'tests'/'legacy-quality-input-v1.5.3.json').read_text()); lr=validate(legacy)
    assert lr['drafts'][0]['count']==16 and not lr['drafts'][0]['count_target_met'] and not lr['drafts'][0]['required_info_anchor_missing']
    assert all(x['title_pct']==100 for x in lr['source_coverage'].values())
    positive={'name':'人为设定85分和全部clear的程序分支','results':branch,'note':'只验证程序分支，不是实际合规或成交通过'}
    result={'positive_branch':positive,'legacy_regression':lr,'note':'离线人工编写模拟文案；未运行外部模型或客户端。评分是示例输入，非程序测得。','cases':output,'negative_tests':tests}
    (ROOT/'tests'/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));(ROOT/'examples'/'conversion-input.json').write_text(json.dumps(fixture(0),ensure_ascii=False,indent=2)); print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':run()
