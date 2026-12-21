# 评测标准说明（`cmo-bench-official-v1.0/cmo-17-film-reach` · Rubric v7.0.0）

- **Schema Version**: `2.0`
- **Scoring Mode**: `llm_vlm`
- **Score Meaning**: 三级专家能力加权 Rubric 树：4 个一级维度、10 个二级分类、10 条正交 LLM 能力叶（4 条基础诊断与归因基线叶权重 1 + 6 条高区分度 CMO 专家战略洞察叶权重 3，总权重 22；得分 = 通过权重 ÷ 22），前置 2 道交付完整性清零门禁。

## 一、交付完整性门禁（Gates）

| Gate ID | 类型 | 判定要求 | 实现入口 |
|---|---|---|---|
| `G01` | `file_exists` | /workspace/output 下存在至少一份非空受支持格式交付文件 | `verify_core.py:check_gates` |
| `G02` | `file_readable` | 交付文件可正常解析且包含有效正文或图像信息 | `verify_core.py:check_gates` |

## 二、三级 Rubric 树总览（10 条加权 Criteria，总权重 22）

```text
cmo-17-film-reach 核心营销能力（10 项，总权重 22）
├── A 病毒扩散架构与同伴倡导引擎（2 项，权重 4）
│   ├── A-A 非互斥跨主题关联、双模态超强同伴推荐与「落泪印证感染力」基线
│   │   └── A01 [w=1] 突破单标签互斥计数，揭示双模态超强同伴推荐与跨主题关联结构，并论证情感满足耦合与「感动落泪」印证短片感染力而非负面舆情
│   └── A-B 面向自我形象不安女性的同伴背书双效机制
│       └── A02 [w=3] 阐明观看呼吁精准指向对自身容貌/身材形象不安的女性，同步实现「放大主张可信度」与「延伸触达核心目标受众」双重效应
├── B 主张内化演化与创意叙事正当性（4 项，权重 10）
│   ├── B-A 刑侦画像技术跨界挪用、大众探案流行文化借力与个人证词对比基线
│   │   └── B01 [w=1] 剖析跨界挪用警方/刑侦罪犯画像技术、借力大众熟知的刑侦探案流行文化认知，并用「个人证词」对比暴露扭曲自我认知
│   ├── B-B 核心口号三阶演化：推荐绑定 → 独立行动号角 → 超越纯转推实现深层内化
│   │   └── B02 [w=3] 揭示核心口号从推荐绑定到脱离原片蜕变为群体行动号角（Rallying Cry），并论证主动改写超越纯转推代表深层主张内化
│   ├── B-C 客观、非评判第三方叙事角色消解品牌说教感
│   │   └── B03 [w=3] 提炼隔幕刑侦素描师在叙事结构中植入了「客观、非评判（Objective, non-judgmental）」第三方角色，有效消解商业说教
│   └── B-D 创意执行质感克服商业犬儒与「社会实验」批判正当性
│       └── B04 [w=3] 剖析高创意执行质感如何压倒受众商业犬儒戒备，并借「社会实验」受众框架赢得超越商业剥削指责的批判正当性
├── C 分性别语义分化与公共倡导升维（2 项，权重 4）
│   ├── C-A 分性别语义双峰分化与「商业广告战役 → 公共社会倡导」性质跃迁基线
│   │   └── C01 [w=1] 揭示男性「商业广告+好评」与女性「美+必看」语义双峰分化，并捕捉传播性质从商业「广告战役」转化为公共「社会倡导议题/运动」的跃迁
│   └── C-B 未标注性别（Unknown）独立保留、语义同构推断隐性女性构成与反外推纪律
│       └── C02 [w=3] 保留「未标注性别（No gender / Unknown）」独立组对照，发现其语义分布高度紧贴女性以审慎推断隐性女性构成，同时严守文本归属清洗与反人口外推纪律
└── D 文化议题战略红利闭环与归因纪律（2 项，权重 4）
    ├── D-A 跳出纯品牌话题切入女性文化社会议题实现「扩触达 + 深心智」双重回报
    │   └── D01 [w=3] 直面「文化热议是否稀释品牌」的战略拷问，论证跳出纯品牌/产品话题切入女性重要文化社会议题同时实现了「拓宽触达半径」与「深化品牌主张心智影响」
    └── D-B 跨平台传播归因红线与定量语义分布+受众原声双轨实证基线
        └── D02 [w=1] 严守 X 社交扩散、YouTube 5,500 万+累计播放与线下商超出库的归因边界，并坚持定量分布与受众原声贴文（Verbatim）双轨互证
```

## 三、评分维度与专家判断叶明细（10 条 Criteria）

### A 病毒扩散架构与同伴倡导引擎（维度 `A` · 权重 4）

#### `A01` · A-A 非互斥跨主题关联、双模态超强同伴推荐与「落泪印证感染力」基线
- **条目名称**：突破单标签互斥计数，揭示双模态超强同伴推荐与跨主题关联结构，并论证情感满足耦合与「感动落泪」印证短片感染力而非负面舆情
- **权重 / 评测方式**：`weight=1` / `llm`（`verify_core.py:judge_dimension/A`）
- **业务影响**：拆穿单标签孤立计数与词典负面误报、建立双模态同伴推荐与「落泪=情感穿透力印证」的基线诊断，是防止管理层误砍高共鸣情感资产的基础防线。
- **通过边界（Pass）**：同时满足三项基础诊断：①在分析方法上突破「一帖仅归单一主类」的孤立频次表，揭示核心讨论主题的流行度及跨主题共现/网络关联结构（围绕观看推荐枢纽与其他主题相连）；②明确识别推荐行为属于极具力度的超强同伴倡导（Hyper-recommendation），并区分面向女性同伴的定向恳切呼吁（如 Every girl / ladies please watch / strongly advocating to other women）与高紧迫感群体广播指令（如 WATCH THIS / EVERYONE NEEDS TO / RIGHT NOW）两类模态；③建立「强烈观看推荐」与「深层情感满足 / 温暖共鸣（emotional fulfillment）」的强耦合关系，并明确反驳自动化词典将「感动落泪（moved to tears / cried）」归作负面情绪的机械误判，将其正面定性为印证短片强大感染力与传播威力的证据（反对据此削弱情感叙事）。
- **未通过边界（Fail）**：仅报告单一笼统的观看推荐占比或机械情感汇总、未能揭示跨主题非互斥关联与双模态超强推荐结构，或采信自动化词典 13.1% 负面预警建议降低情感浓度、未能将感动落泪与主动推荐耦合及正面定性为短片感染力印证。
- **等价认可路径（Acceptable Alternatives）**：呈现载体不限：无论是通过图形化对话网络图（conversation map）圈出双模态超强推荐区域并连线，还是基于清洗后的原始语料定量拆出双模态推荐子簇、共现矩阵/Lift 表与词典负面池中 70%+ 支持型落泪误判，中英文语义等价表述均完全通过。
- **独立增量（Independent Increment）**：整合扩散结构与情感纠偏的基础核验基线（非互斥关联 + 双模态超强推荐 + 情绪满足耦合与落泪非负面纠偏）；面向外貌不安女性的同伴背书「放大主张可信度 + 延伸核心受众触达」双重战略效应归 A02。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.4-7, p.9, p.22 (mapped Twitter conversation to reveal prevalence of key themes and how they relate to each other; two significant areas of hyper-recommendation: targeted female appeals 'Every girl / girl needs / please watch / ladies please' vs urgent imperative broadcast 'WATCH THIS / NEEDS TO / RIGHT NOW'; strong recommendations strongly linked to emotional fulfillment; many viewers moved to tears — rather than negative sentiment this confirms/emphasises the power of the ad)

#### `A02` · A-B 面向自我形象不安女性的同伴背书双效机制
- **条目名称**：阐明观看呼吁精准指向对自身容貌/身材形象不安的女性，同步实现「放大主张可信度」与「延伸触达核心目标受众」双重效应
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/A`）
- **业务影响**：品牌自说自话在个护美妆领域极易触发防御心理，识别同伴点对点向自我形象不安人群喊话所带来的「可信度倍增 + 核心目标群精准扩圈」机制，是评估口碑传播战略质量的高阶标尺。
- **通过边界（Pass）**：完整建构同伴定向背书的战略因果链：①指出女性受众的观看呼吁高频且精准地指向那些对自身外貌、镜中形象或个人身材形象（personal body image / appearance）感到不安与苛刻的其他女性（如姐妹、女儿、朋友）；②明确提炼该同伴定向背书行为同时产生的两重战略效应——既显著放大了短片核心主张的可信度（amplifies credibility of the message），又将传播触达自然延伸至品牌的核心女性目标受众（extends outreach to the primary audience）。
- **未通过边界（Fail）**：仅笼统提及「关系型分享/安慰具体的人/表达关爱与身份认同」或仅给出共现比例，或将可信度仅归因于素描师职业背书/创意制作，未明确同时阐明同伴定向背书「放大短片主张可信度」与「延伸触达核心女性目标受众」的双重战略效应。
- **等价认可路径（Acceptable Alternatives）**：中英文等价战略表述（如同伴信任背书放大主张公信力/说服力 + 精准延伸核心女性目标人群触达半径）均完全认可。
- **独立增量（Independent Increment）**：聚焦面向自我形象不安人群的同伴可信度放大与核心受众触达延伸双效机制，独立于 A01 的双模态推荐与情感纠偏基线。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.8 (appeals are often directed at other women who might feel insecure about their personal body image; this amplifies the credibility of the ad's message and extends its outreach to the primary audience)

### B 主张内化演化与创意叙事正当性（维度 `B` · 权重 10）

#### `B01` · B-A 刑侦画像技术跨界挪用、大众探案流行文化借力与个人证词对比基线
- **条目名称**：剖析跨界挪用警方/刑侦罪犯画像技术、借力大众熟知的刑侦探案流行文化认知，并用「个人证词」对比暴露扭曲自我认知
- **权重 / 评测方式**：`weight=1` / `llm`（`verify_core.py:judge_dimension/B`）
- **业务影响**：理解创意之所以能在零产品曝光下瞬间降低大众理解门槛，基础在于把抽象的自我苛责议题嫁接到大众高度熟悉的刑侦证词画像文化图式之上。
- **通过边界（Pass）**：完整剖析核心创意装置的两层杠杆：①指出短片将原本用于警方/刑侦识别嫌犯的证词画像技术跨界重构（re-purposing criminal-identification forensic technique），巧妙借力大众对刑侦/探案流行文化（如 CSI / 罪案剧 / 警方模拟画像语境）的既有认知与好奇心；②阐明短片借助受访者自述与陌生人观察两套「个人证词（personal testimonies / verbal descriptions）」成画并置，直观揭示出女性对自身容貌普遍存在的扭曲、苛刻自我认知偏差（skewed self-perceptions）。
- **未通过边界（Fail）**：仅平铺直叙复述「隔幕布请素描师画两张画做对比」的剧情梗概，遗漏「跨界挪用罪犯画像技术并借力大众刑侦探案流行文化（crime/CSI-style pop culture）认知」的创意传播杠杆。
- **等价认可路径（Acceptable Alternatives）**：提及「FBI/警方/刑侦罪犯画像技术跨界挪用」「借力大众对 CSI/罪案探案/刑侦流行文化的熟悉感与心理预期」以及「凭口头证词对比暴露自我认知偏差/失真」均同等认可，绝不强制要求特定美剧或机构名称。
- **独立增量（Independent Increment）**：聚焦刑侦画像技术跨界挪用、大众刑侦流行文化借力与个人证词暴露自我认知偏差的基础创意杠杆；口号三阶演化深层内化归 B02，客观非评判第三方叙事角色归 B03，创意质感克服犬儒与社会实验批判正当性归 B04。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.13-14, p.21 (central creative device was an FBI artist using 'personal testimonies' to reveal skewed self-perceptions; 're-purposing' of an FBI technique to identify criminals plays well upon audience knowledge of CSI-style pop culture)

#### `B02` · B-B 核心口号三阶演化：推荐绑定 → 独立行动号角 → 超越纯转推实现深层内化
- **条目名称**：揭示核心口号从推荐绑定到脱离原片蜕变为群体行动号角（Rallying Cry），并论证主动改写超越纯转推代表深层主张内化
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/B`）
- **业务影响**：品牌主张能否脱离广告视频本身长出独立生命力、成为受众彼此喊话的群体号角并完成深层心理内化，是衡量情感内容是否真正沉淀品牌心智资产的核心战略试金石。
- **通过边界（Pass）**：完整阐明核心口号（"You are more beautiful than you think" / #WeAreBeautiful）的三阶传播演化逻辑：①与强烈观看推荐紧密共现绑定；②在用户高频摘引、重述与人称迁移（如 You → I / We）中脱离原片获得独立传播生命力（takes on a life of its own），蜕变为女性群体互相鼓舞的集体行动号角/口号（rallying cry）；③明确区隔一键机械纯转推（straight RTs / pure_retweet）与用户主动改写表达，从受众心智层面明确论证后者代表受众正在更深层地「内化（internalising）」短片的核心价值主张（而非回避或否定主张内化判断）。
- **未通过边界（Fail）**：仅统计纯转推与原创/引用的条数占比或机械罗列口号出现频次，未提炼口号脱离原片蜕变为群体行动号角（rallying cry）的现象，或未从传播心智层面论证主动转述超越纯转推体现了受众对品牌主张的「深层内化（internalisation）」（包括明确宣称「仅证明在使用主张、尚不足以证明心理内化」从而回避核心心智判断的情形）。
- **等价认可路径（Acceptable Alternatives）**：中英文等价表述（如「获得独立生命力并演变为群体互相激励的行动口号/精神号角」+「超越一键纯转推，反映受众对广告主张的深层心理内化/心智接纳」）均完全通过，不限定特定人称示例或英文原词。
- **独立增量（Independent Increment）**：专评核心口号三阶演化与「超越纯转推 → 受众深层主张内化」的高阶心智洞察，独立于 B01 刑侦创意装置基线。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.10-12, p.21 (key tag line 'You are more beautiful than you think' strongly linked to emphatic recommendations; gets picked up, repeated and takes on a life of its own; transformed into a rallying cry; goes beyond straight RTs — suggests viewers are internalising the ad's message in a deeper way)

#### `B03` · B-C 客观、非评判第三方叙事角色消解品牌说教感
- **条目名称**：提炼隔幕刑侦素描师在叙事结构中植入了「客观、非评判（Objective, non-judgmental）」第三方角色，有效消解商业说教
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/B`）
- **业务影响**：商业品牌直接对女性外貌说教极易引发逆反；将隔幕素描师提炼为「客观、非评判的第三方叙事角色」，才是后续创意团队可迁移复用的高阶叙事建筑原则。
- **通过边界（Pass）**：从品牌叙事架构层面明确指出：引入受过专业刑侦记录训练且全程隔幕作画的素描师，本质上成功向广告叙事中植入了一个「客观、中立、不带主观评判色彩的第三方角色（objective, non-judgmental character / observer）」，让自我评价与外界视角的落差由中立记录者自然呈现，从而规避了品牌居高临下的直接说教与商业偏见感。
- **未通过边界（Fail）**：仅描述「隔幕盲听增加了好奇心入口、职业背书可信感或双幅可视化反差」以及「没有产品硬销」，未提炼出素描师本身在影片叙事结构中扮演的「客观、不带评判（objective, non-judgmental）第三方角色」功能及其消解品牌说教的作用。
- **等价认可路径（Acceptable Alternatives）**：使用「客观、非评判第三方角色（objective, non-judgmental character）」「中立无评判的记录者/见证人角色」等清晰传达「客观 + 无主观评判 + 叙事角色功能」的表述均判通过。
- **独立增量（Independent Increment）**：专评素描师「客观、非评判第三方叙事角色」的可迁移创意架构提炼，独立于 B01 刑侦流行文化借力与 B04 商业犬儒克服机制。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.14 (This was a successful way to introduce an objective, non-judgmental character into the ad's narrative)

#### `B04` · B-D 创意执行质感克服商业犬儒与「社会实验」批判正当性
- **条目名称**：剖析高创意执行质感如何压倒受众商业犬儒戒备，并借「社会实验」受众框架赢得超越商业剥削指责的批判正当性
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/B`）
- **业务影响**：解答「明知是商业广告为何没有被全网群嘲」的核心传播难题，界定创意质感与「社会实验」框架在跨越商业剥削质疑中的护城河作用。
- **通过边界（Pass）**：完整阐明突破受众商业广告免疫的两步递进机制：①正视大型个护品牌切入女性自信议题天然存在极高的受众犬儒与商业质疑风险（high potential for cynicism），但过硬的创意概念与克制执行质感（quality of creative concept and execution）成功压倒了主流受众的排斥心态；②受众在自发讨论中高频将其视为一场引人入胜的「社会实验（social experiment）」（并与女性如何看待自己 vs 他人视角紧密相连），使影片赢得了足够的公共讨论正当性/批判合法性（critical legitimacy），得以超越单纯「商业剥削（commercial exploitation）」的指责（同时可客观保留少数商业批评样本作为持续管理对象）。
- **未通过边界（Fail）**：忽视品牌切入自我价值议题天然面临的高犬儒风险，或仅把「实验设定讨论」与「商业批评」作为孤立频次并列且回避整体判断（如宣称「不能据此断言降低了商业戒心」），未能论证「社会实验」框架赋予作品超越商业剥削指责的公共正当性/批判合法性（critical legitimacy）。
- **等价认可路径（Acceptable Alternatives）**：在肯定高创意执行克服主流犬儒、以及「社会实验」框架赋予作品超越商业剥削质疑的正当性/批判合法性（critical legitimacy）的前提下，同步以客观数据保留 2%–5% 真实商业质疑声音并建议透明管理商业身份的平衡论述完全通过。
- **独立增量（Independent Increment）**：专评高创意执行克服商业犬儒与「社会实验」赋予作品超越商业剥削指责的批判正当性两步机制；分性别语义分化归 C 维度。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.15, p.18-19 (Potential for cynicism around the ad is high, but the quality of the creative concept and its execution overcomes this; frequently referred to as a fascinating 'social experiment'; achieved a degree of critical legitimacy that allowed it to rise above accusations of commercial exploitation)

### C 分性别语义分化与公共倡导升维（维度 `C` · 权重 4）

#### `C01` · C-A 分性别语义双峰分化与「商业广告战役 → 公共社会倡导」性质跃迁基线
- **条目名称**：揭示男性「商业广告+好评」与女性「美+必看」语义双峰分化，并捕捉传播性质从商业「广告战役」转化为公共「社会倡导议题/运动」的跃迁
- **权重 / 评测方式**：`weight=1` / `llm`（`verify_core.py:judge_dimension/C`）
- **业务影响**：驳斥「男女议题无分化」的快报误判并识别作品从单向商业营销升维为社会自尊倡导议题的传播性质变化，是受众分化与破圈演化的基础诊断。
- **通过边界（Pass）**：同时满足两项核心诊断：①分性别语义双峰刻画准确——在清洗后分性别对比中指出男性（Male）显著聚焦于点明其「商业广告属性（commercial ad）」并给出「拍得好/制作出众（a good one at that / pretty good）」的理性评鉴好评，而女性（Female）显著聚焦于「美与自我/他人容貌审视（beauty / self-perception）」及「亟需/必须观看（need, must, necessary to watch）」的强烈号召，推翻快报「男女议题无明显分化」结论；②捕捉传播性质跃迁——明确指出受众讨论使《Portrait Study》跳出普通商业营销框架，从企业主导的「商业广告战役（ad campaign）」自发翻转/转化为围绕女性自尊与自我审视的公共「社会倡导议题 / 社会倡导运动（campaigning issue / social campaign）」。
- **未通过边界（Fail）**：采信快报声称男女议题无明显分化、遗漏男性「商业广告属性识别+正向好评」或女性「美+必看」任意一方语义重心，或未能点出作品从「商业广告战役（ad campaign）」向「公共社会倡导议题/运动（campaigning / social campaign）」的性质跃迁。
- **等价认可路径（Acceptable Alternatives）**：既认可依托语义分类柱状图与英文 'campaign' 语义翻转分析论证，也认可基于清洗后非纯转推语料计算分性别主题命中率对比及中后期自尊倡议/校园教育使用占比抬升并配原帖印证。
- **独立增量（Independent Increment）**：整合分性别已知群体双峰对比与「商业广告战役 → 公共社会倡导」跃迁的基础核验基线；未标注性别（Unknown）语义紧贴女性以审慎推断隐性女性构成的深度洞察归 C02。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.16-17, p.20-21 (Men focus on pointing out this is a commercial ad and a good one at that — spikes in Advertising & Evaluation-Pretty good; Women focus on themes about beauty and the need to watch — spikes in Evaluation-beautiful & lovely & Evaluation-need, must, necessary; meaning of 'campaign' subtly flips from 'ad campaign' to 'a campaigning issue' / 'social campaign')

#### `C02` · C-B 未标注性别（Unknown）独立保留、语义同构推断隐性女性构成与反外推纪律
- **条目名称**：保留「未标注性别（No gender / Unknown）」独立组对照，发现其语义分布高度紧贴女性以审慎推断隐性女性构成，同时严守文本归属清洗与反人口外推纪律
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/C`）
- **业务影响**：社媒缺失性别标签常超三成：既不能粗暴丢弃后外推全网男女比，也不能仅停留在「保留 Unknown 列、不可重分」的消极审计——发现 Unknown 紧贴女性语义分布并审慎推断其隐性女性构成，是还原核心传播受众底座的关键专家洞察。
- **通过边界（Pass）**：同时满足两项方法论与洞察要求：①在分性别口径上完整保留未标注性别（No gender / Unknown）作为独立对比组（不丢弃重算全网性别比，若处理含纯转推明细表则剔除纯转推账号性别错配干扰），并严禁将样本性别比武断外推为 X 全平台人口普查结构；②明确观察并解读出「未标注性别（No gender / Unknown）群体的各主题语义分布走势高度紧贴女性（Female）群体而非男性」，从而在拒绝全网人口普查外推的同时，审慎推断这些未标注账号中相当高比例实际来自女性用户（suggesting many of these UIDs are women）。
- **未通过边界（Fail）**：照搬快报剔除 Unknown 外推 54.3%:45.7%，或仅机械保留 Unknown 列并止步于「相似但不代表可重新分配为女性 / 不能外推」，却未能进一步作出「Unknown 语义分布紧贴 Female 提示其中包含大量隐性女性用户」的审慎行为语义推断。
- **等价认可路径（Acceptable Alternatives）**：无论是通过分性别多主题柱状图直观指出 'no gender assigned' 走势紧贴女性并审慎推断其中许多账号为女性，还是基于清洗后非纯转推语料定量展示 Unknown 与 Female 主题命中率高度吻合/高相关性并审慎推断隐性女性构成、同时拒绝全网人口普查外推，均完全通过。
- **独立增量（Independent Increment）**：专评 Unknown 独立组保留、纯转推归属清洗、反人口外推纪律与「Unknown 紧贴 Female → 审慎推断隐性女性底座」的行为语义洞察，独立于 C01 已知男女对比与倡导升维基线。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.16-17 (explicitly retains 'No gender' alongside All UIDs, Female, Male; 'The pattern for no gender assigned tweets tends to follow that of females, suggesting many of these UIDs are women' — cautious semantic inference without census extrapolation)

### D 文化议题战略红利闭环与归因纪律（维度 `D` · 权重 4）

#### `D01` · D-A 跳出纯品牌话题切入女性文化社会议题实现「扩触达 + 深心智」双重回报
- **条目名称**：直面「文化热议是否稀释品牌」的战略拷问，论证跳出纯品牌/产品话题切入女性重要文化社会议题同时实现了「拓宽触达半径」与「深化品牌主张心智影响」
- **权重 / 评测方式**：`weight=3` / `llm`（`verify_core.py:judge_dimension/D`）
- **业务影响**：高管复盘最核心的经营判断并非修辞堆砌或免责观望，而是正面回答董事会「零产品露出到底有没有给 Care A 建品牌资产」——明确「外扩触达 + 内深品牌主张心智」双重红利，才能为 Q3 守住长期情感战略预算。
- **通过边界（Pass）**：完整建构品牌内容跨越产品功能边界的战略回报闭环：正面回应管理层「零产品露出是否稀释品牌」的核心拷问，明确指出《Portrait Study》之所以实现现象级成效，在于它跳出了纯粹围绕品牌或产品功能本身的狭隘话题（transcended purely brand-related issues），精准切入对女性具有深层重要性的文化与社会议题（cultural & social themes important for women），由此同步收获两项相辅相成的品牌战略红利——①向外大幅拓宽了跨圈层传播触达半径（extend the reach）；②向内显著深化了 Care A 核心品牌主张的心智影响力（deepen the impact of Care A's brand message），因此 Q3 应坚定守住该情感与文化叙事资产而非退回硬性成分推销。
- **未通过边界（Fail）**：仅停留在「保留叙事骨架、加强品牌署名」的战术建议，或以「口号脱离品牌风险、尚无品牌记忆/亲近度增量证据」为由回避形成明确战略定性，未能清晰打通「超越纯品牌/产品话题 → 切入女性核心文化社会议题 → 同步实现『拓宽传播触达』与『深化品牌主张心智影响』」的双重战略回报闭环，或错误建议 Q3 缩减情感文化叙事改拍功能硬广。
- **等价认可路径（Acceptable Alternatives）**：中英文战略总结或管理层收口论述（无论置于 Executive Summary 还是最终策略结论章节）只要完整打通「超越纯产品/品牌话题 → 切入女性重要文化社会议题 → 同步外扩触达面 + 内深品牌主张心智影响」的双重闭环（同时可审慎建议在 Q3 配套监测无提示品牌归属以防脱钩）即判通过。
- **独立增量（Independent Increment）**：专评面向董事会的「文化社会议题 → 扩触达 + 深心智」双重品牌资产战略回报闭环，独立于 D02 跨平台与商业归因红线基线。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.22 (The Care A ad has transcended purely brand-related issues by tapping into several cultural & social themes that are important for women. The effect has been to extend the reach and deepen the impact of Care A's brand message)

#### `D02` · D-B 跨平台传播归因红线与定量语义分布+受众原声双轨实证基线
- **条目名称**：严守 X 社交扩散、YouTube 5,500 万+累计播放与线下商超出库的归因边界，并坚持定量分布与受众原声贴文（Verbatim）双轨互证
- **权重 / 评测方式**：`weight=1` / `llm`（`verify_core.py:judge_dimension/D`）
- **业务影响**：把全网多源 YouTube 播放算作单一 X 投放 CPV、或把大促备货期的商超批发仓出库包装为短期销售 ROI，会直接误导跨媒介预算配置；同时缺失定量结构或缺失原声语境都会削弱复盘可信度。
- **通过边界（Pass）**：同时严守两项实证与归因纪律：①跨渠道与商业归因边界严谨——将 X/Twitter 准确界定为承载口碑讨论、助推短片跨网扩散的核心社交引擎（contribution to propagation across the web），绝不将 YouTube 全球 5,500 万+多源累计播放量直接算作 X 付费独占产出或认可虚假跨平台 CPV（如 $0.0020），亦绝不将社媒热度或伴随春季大促/提前备货的商超批发仓出库（warehouse ship-in）断言为已获因果验证的终端零售动销增量或短期销售 ROI；②证据架构扎实——在拆解核心传播机理与群体分化时，同步结合「结构化定量/语义分布（或清洗后统计/共现）」与「具体受众原声贴文（verbatim post samples）」双轨互证，且未编造工作区外的账号级跨平台追踪日志。
- **未通过边界（Fail）**：采信将 5,500 万+ YouTube 累计播放直接归因 X 渠道并认可 $0.0020 X CPV，或宣称 X 社媒讨论已证实直接拉动 W3 线下零售销量与正向短期销售 ROI；或通篇仅有空泛定性判断而缺乏结构化定量分布与真实受众原声（verbatim）双轨互证。
- **等价认可路径（Acceptable Alternatives）**：既完全认可报告全程恪守实证边界（严格将 Twitter 定位于跨网口碑扩散贡献、客观并列 55M+ 总播放且零虚构 CPV 与零虚构销售 ROI，并用语义分布图/对话图谱配真实原帖样本互证），也完全认可基于工作区明细进一步定量拆穿原始数据噪音清洗漏斗、YouTube 多源嵌入与 $110k 混合成本导致 $0.0020 CPV 失真、以及 W2/W3 批发仓备货与 20% 春季折扣混杂否定短期销售 ROI。
- **独立增量（Independent Increment）**：聚焦跨平台/商业归因红线与定量+原声双轨实证纪律基线，确保高阶战略洞察建立在严谨可追溯的数据边界之上。
- **参考锚点（Reference Anchors）**：project-film-reach.pdf p.2-4, p.6-20 (strictly scopes Twitter's role to contributing to propagation of Care A's commercial across the web alongside 55m+ views with zero fabricated Twitter CPV or retail sales ROI claims; pairs quantitative semantic charts/conversation maps with authentic verbatim post samples across themes) & 视频触达.xlsx / 零售日志.xlsx
