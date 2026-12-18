# 成交质量门槛（V1.5.0）
在原 quality-gate.md 的程序及语义双检基础上执行。内部评价非市场数据、非实际成交预测。

## 评分（逐篇，满分100）
|字段|满分|满分证据要求|
|---|---:|---|
|search|20|有效词相关、核心词前置、多平台利用、独立词组计数及长度处理|
|audience|10|明确适用人群、匹配主要需求|
|opening|10|开头具体场景痛点与解决方案，自然简短|
|benefits|15|重要事实完整、真实功能转为客户利益|
|objections|15|重要可回答顾虑逐条回应、有依据、未知有边界|
|selection|10|真实规格、标价对应、适用性和选购建议|
|consultation|10|至少一个具体平台内咨询理由，不隐藏必要信息|
|natural|5|自然清楚、无空话与虚构经历|
|diversity|5|同批策略、开头、咨询理由差异明显；单篇按独立结构与策略适配评价并注明|
每项给整数0至满分及具体原文证据/扣分理由；满分不是默认值。部分满足按实际比例扣分，缺乏证据为0。素材限制可注明，但不自动满分。85为内部目标线，低于85先修订。最多三轮；不足则说明，不标通过。

## 强制门槛（语义复核，状态 clear / fail / unknown）
fabricated_facts（参数、功能、成色、经历）、fabricated_social_proof（评价销量）、price_variant（价格款式不清）、irrelevant_brand、false_promotion、platform_violation（商品准入及规则）、unconfirmed_promise（包邮时效质保等）、unfair_after_sales、missing_specific_cta、mechanical_duplicates。每项给实际证据或待核实理由。任何fail不得通过；任何unknown不得标可发布，缺类目资格尤其数字商品仅待核实草稿。禁售停止发布稿。对已删固定话术、尺寸、快递/自提/虚拟验货、五段排版和必要事实额外做原验收。人工/模型检查所有事实和法律语境；不把字符串命中当合规结论。

## 程序接口
先用 scripts/validate_quality.py（旧接口兼容），再调用 `python scripts/validate_conversion.py input.json`。输入沿用 keywords,drafts,core_terms,required_info,max_title_chars，新增 product: {kind: physical/digital, delivery: courier/pickup/digital/unknown, multiple_variants: bool, measured_dimensions: bool}；每篇新增 strategy, opening, consultation, consultation_reason, score（九个键，每键包含 points、evidence）, gates（十个键，每键 status,evidence）, title_exception（如不足或超长时解释）, source_exception（有效来源未使用时说明具体原因）。`opening`、`consultation` 必须是真实正文片段。评分和gate是模型先提供的判断，不是程序推断；程序验证字段、算术、阈值、正文片段、标题/信息锚点、风险提示、差异重复及交付适配。例见 examples/conversion-input.json。无代码时如实标记人工检查。实际平台长度未知应标待核对。程序发现异常应修订后重跑，不能用填写理由掩盖超长正式稿；超长可作为完整组合备选，不是已符合长度标题。程序结果不能作为平台通过凭证。

## V1.5.4 标题组合验收
执行 title-coverage.md 中 V1.5.4 完整词组规则。新版输入每篇必须包含 title_phrase_groups，完整词组计数，不计独立修饰词；程序返回 phrase_issues 时须重组。旧格式仅用于历史回归，不得用于新稿验收。

## V1.5.4 纯文字与标题硬性验收
每篇可复制标题及正文（含小标题、卖点、规格、购买须知、咨询引导）不得包含任何 Emoji、颜文字、图标、装饰性符号或表情序列，即使同行素材含有也须去除。使用纯文字、普通标点及数字编号；后三段用【产品特点】、【款式】（或【产品规格】/【资料内容】）、【购买须知】等纯文字小标题。欢迎词、检测结果等对用户的输出也保持纯文字。标题默认5组完整关键词，允许4–6组，最多6组；不足4组仅限素材、合规或长度确有约束并稿外说明。超过6组或发现表情一律不得通过，自动修订后重检；无代码能力时人工逐组逐字符检查。词库采集、分类、来源记录不缩减。
