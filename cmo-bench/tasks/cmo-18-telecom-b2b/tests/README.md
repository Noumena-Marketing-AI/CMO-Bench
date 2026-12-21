# Verifier Rubric Specification — `cmo-bench-official-v1.0/cmo-18-telecom-b2b`

- **Schema Version**: `2.0`
- **Rubric Version**: `8.0.0`
- **Scoring Mode**: `llm_vlm`
- **Score Meaning**: 4 个一级维度（A–D）、共 10 条两层加权 LLM 能力叶的加权通过率（满分 1.0；4 条基础合规/底座核算叶各 weight=1，6 条高区分度 CMO 战略/创意/阵地/垂类与完整商业转化叶各 weight=3，总权重 22）；前置 2 道交付完整性清零门禁（G01–G02）。基于真实未清洗平台/调研流水与原生企业卷宗，重点区分真正具备 B2B CMO 战略掌舵力的方案与流于干瘪数据审计的普通报告：不仅检验数据清洗、零硬广回引、转化倾向调权与多触点去重等基础动作，更重权评估「娱乐启发式 B2B 内容出版商与思想领导力」战略重塑、原创鲜活纪实美学与自由摄影师生活细节微切口及情感共鸣触发同行自述机制、Always-on + 专属 Showcase Pages + 窄定向三元平台架构、告别企业规模通投转向细分行业定制与旅行/零售本行业共振，以及站内 +20% 新访客/-10% 跳出率/实测 4 分 22 秒与涵盖致电咨询（call Tel A）在内的三类双基准逾 2 倍商业转化完整闭环。

## Delivery Integrity Gates

| Gate ID | Kind | Description | Implementation |
|---|---|---|---|
| `G01` | `file_exists` | /workspace/output 下存在至少一份非空受支持格式交付文件 | `verify_core.py:check_gates` |
| `G02` | `file_readable` | 交付文件可正常解析且包含有效正文或图像信息 | `verify_core.py:check_gates` |

## Evaluation Dimensions & Criteria

### A. B2B 品牌心智破局、内容出版商战略重塑与非产品叙事创作法则

#### `A01` — 诊断消费娱乐/B2C 既有心智对 B2B 认知与偏好的双重压制，确立「娱乐启发式 B2B 内容出版商与思想领导力」战略身份及专业公信力转化链
- **Sub-category**: A-1 B2C 心智诊断与「娱乐启发式 B2B 内容出版商」顶层战略重塑
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.1-2 (Shift perceptions of a brand mainly associated with entertainment and B2C; Increase brand awareness and preference for Tel A's B2B solutions; focused its marketing efforts on entertaining and inspiring its audiences – and proved how becoming a B2B publisher translates into increased reach, awareness, engagement and conversions via social; Focus on thought leadership; establish the brand's B2B expertise and publisher credentials); 立项手册（01_项目档案/立项手册.pdf） §1.1–1.2、§3.1（B2B Publisher & Thought Leadership、entertaining and inspiring、B2B expertise and publisher credentials）与清洗后 W0 基线（B2C 首要联想 78.5%、B2B 知名度 24.0%、偏好 11.5%）。
- **Business Impact**: 若把 B2B 增长瓶颈简化为一般性的“上层编辑内容投放”或产品功能宣讲，便无法从根本上扭转母品牌在家庭娱乐/B2C 领域的强烈联想惯性；唯有将企业业务线升维重塑为“以娱乐吸引力与启发性内容服务商业受众的专业 B2B 内容出版商与思想领导力阵地”，才能借 B2B 专业公信力与出版资历系统转化为社媒触达、品牌认知、深度互动与下游商业转化。
- **Pass Boundary**: 同时满足两项核心战略诊断与顶层重塑定位（缺一不可）：(1) 明确指出该荷兰有线与移动运营商母品牌长期在受众心智中与消费娱乐及家庭 B2C 业务强关联，同时压制了目标创业者与中小企业对其 B2B 方案的知名度（awareness）与品牌偏好度（preference）；(2) 明确确立破局战略身份——并非仅做常规上层软文或产品宣传，而是聚焦以富有娱乐/愉悦吸引力与启发性（entertaining and inspiring）的价值内容，将品牌打造为专业「B2B 内容出版商（B2B publisher）」与「思想领导力（thought leadership）」阵地，借此建立 B2B 专业公信力与出版资历（B2B expertise and publisher credentials），并论证该内容出版商身份如何系统转化为社媒触达、品牌认知、深度互动与商业转化。
- **Fail Boundary**: 忽视母品牌消费娱乐/B2C 既有联想对 B2B 认知与偏好的双重压制；或仅罗列 W0/M6 调研基线数字并将项目泛化描述为“编辑型上层内容 / 创业者故事视频投放”，而未明确确立「以娱乐与启发内容成为专业 B2B 内容出版商（B2B publisher）/ 思想领导力（thought leadership）并建立 B2B 专业公信力与出版资历」的顶层战略定位；或将内容角色矮化为产品带宽促销。
- **Acceptable Alternatives**: 中英文等价专业表述均认可（品牌名写 Telecom A / Telecom A Business / Tel A 均接受）；无论如案例标杆般凝练阐明 entertaining & inspiring + becoming a B2B publisher / thought leadership / B2B expertise and publisher credentials 转化为 reach/awareness/engagement/conversions，还是结合清洗后 W0 基线 78.5% / 24.0% / 11.5% 同步展开定量诊断并清晰确立上述“娱乐启发式 B2B 内容出版商 / 思想领导力与专业公信力”战略重塑，均完全通过；但仅给出 W0/M6 调研数值而缺失该顶层 B2B 内容出版商/思想领导力身份确立的，不得视作等价替代。
- **Independent Increment**: 专检母品牌 B2C 娱乐心智压制与「娱乐启发式 B2B 内容出版商 / 思想领导力」顶层品牌重塑；零硬广红线与 Beyond Views 全漏斗资产回引归 A02，原创鲜活美学、生活细节微切口与情感共鸣触发同行自述归 A03。
- **Implementation**: `verify_core.py:judge_dimension/A`

#### `A02` — 严守正片「零显性品牌露出与零产品强绑」红线，依托既有下层销售基础统筹访谈与纪录片资产并实现 Beyond Views 站内 Content Hub 回引
- **Sub-category**: A-2 零硬广红线与全漏斗 Beyond Views 内容回引机制（基础架构）
- **Judge Type / Weight**: `llm` / `1`
- **Reference Anchors**: project-telecom-b2b.pdf p.2 (Video content doesn't need a product focus to sell; no overt branding – and no linking of the stories to the company's solutions; already seen success on LinkedIn with sales campaigns targeted at the lower stages of the purchase funnel; transform the potential of upper-funnel content as well; mix of video interviews and in-depth documentaries, available via YouTube and our on-site content hub; wanted Beyond views – relevant and engaged traffic to our B2B site; drawing people back to our hub); 立项手册（01_项目档案/立项手册.pdf） §2.1、§2.3、§3.1–3.2 与站内表 YouTube 168,000 被动播放（0 站内会话）vs LinkedIn 45,000 回引会话。
- **Business Impact**: 守住视频正片不插硬广、不生硬绑定通信方案的底线，同时将上层长视频（访谈+纪录片）与既有下层销售转化计划协同贯通、打破 YouTube 被动播放孤岛并将高相关性访客回引至自有 B2B 官网与 Content Hub，是全漏斗内容运营的基本盘。
- **Pass Boundary**: 同时满足零硬广底线与全漏斗回引结构：(1) 明确坚守“视频无需聚焦产品也能促成销售”原则——正片无显性品牌促销露出（no overt branding），且不把创业故事生硬绑定至本公司通信方案（no linking of the stories to the company's solutions）；(2) 明确上层内容与既有 LinkedIn 漏斗下层销售转化计划（lower-funnel sales campaigns / CH-02）的上下漏斗协同关系，反对仅凭末次点击砍掉上层内容；(3) 涵盖「创业者视频访谈（video interviews）」与「深度纪录片（in-depth documentaries）」混合视频资产（托管于 YouTube 与站内 Content Hub），指出不能停留在站外被动播放量（Beyond views），须通过定制社媒分发将高相关性商业访客回引至 B2B 官网与站内 Content Hub。
- **Fail Boundary**: 主张在视频正片中妥协加入资费口播、产品参数或强行绑定通信方案；或割裂上下漏斗赞同砍掉上层内容只留卖货计划；或把 YouTube 站外被动播放量直接等同于充分商业产出而未构建回引官网/Content Hub 的闭环。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精炼串联 no overt branding / no linking to solutions + lower-funnel sales success expanding upper-funnel + video interviews & in-depth documentaries (YouTube + on-site Content Hub) + Beyond views drawing audiences back to hub 直接通过；分析型报告结合零硬广红线、YouTube 168,000 站外播放与 45,000 LinkedIn 回引及路径 3（CH-02 收口 146 订单）展开论证，同样完全通过。
- **Independent Increment**: 收敛零显性硬广红线、上下漏斗衔接与 Beyond Views 回引 Content Hub 的基础合规结构；微观美学风格、自由摄影师生活细节微切口与情感触发同行自述归 A03。
- **Implementation**: `verify_core.py:judge_dimension/A`

#### `A03` — 确立「原创、鲜活、富有活力」纪实美学与创业者日常执业细节微切口（自由摄影师利弊实证），揭示情感共鸣触发同行主动讲述自身故事的裂变机理
- **Sub-category**: A-3 原创鲜活纪实美学、生活细节微切口与情感触发同行自述法则
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.2 (interesting stories told in an original, lively and energetic style; rooted in the idea that people who start businesses and excel do so because they are so passionate; real stories about people solving problems that engage on an emotive level – and can trigger audiences to engage with us and tell their own story; content focused on detailed aspects of entrepreneurs' lives (the pros and cons of being a freelance photographer, for example) performed very well on LinkedIn); 立项手册（01_项目档案/立项手册.pdf） §3.1（原创且鲜活、富有活力的纪实表达风格；职业生活中的具体细节与正反面权衡；情感层面引发同路人共鸣并讲述自己故事）与 §3.2 A-01《成为自由摄影师的利与弊》（病毒传播率全组最高 0.2720%）。
- **Business Impact**: 同样是“不带硬广的企业家视频”，泛泛而谈的企业形象片依然无人问津；唯有打破传统电信刻板基调、采用原创鲜活有活力的纪实表达，切入创业者真实日常细节与执业正反面权衡（如自由摄影师的利与弊），才能在情感层面真正击中同行并触发其主动分享自身故事的社交裂变。
- **Pass Boundary**: 完整阐明非产品企业家视频在美学风格、微切口选题与情感裂变上的全部三项创作法则：(1) **鲜活纪实美学**：明确界定视频打破传统电信刻板宣传套路，采用原创、鲜活、富有活力的纪实表达风格（original, lively and energetic style）；(2) **生活细节与执业权衡微切口**：提炼出聚焦创业者具体日常生活细节与执业利弊权衡的微切口选题在 LinkedIn 表现尤为突出，并在正文中明确以「自由摄影师执业利弊（the pros and cons of being a freelance photographer / A-01）」作为实证代表；(3) **热情内核与情感触发同行自述**：剖析故事植根于创业者因内心热爱/热情（passion）而投身事业并解决真实难题，在情感层面（emotive level）打动同路人，不仅引发与品牌互动，更能触发同行受众主动讲述、分享他们自己的创业故事。
- **Fail Boundary**: 遗漏“原创、鲜活、富有活力的纪实风格”；或未在正文提炼“聚焦创业者具体日常生活细节与执业利弊”并以「自由摄影师执业利弊（A-01）」作为实证代表（仅在附表资产清单中机械照抄片名而正文未提炼该选题规律亦判不通过）；或仅泛泛提及创业难题/调研百分比而未揭示“情感层面（emotive level）共鸣触发同行主动讲述自身故事”的核心传播机理（或将其淡化否定为偶发现象）。
- **Acceptable Alternatives**: 中英文等价专业表达均认可，不锁定机械逐字英文短语；标杆案例精炼阐明 original, lively and energetic style + rooted in passion / real stories solving problems engaging on an emotive level triggering audiences to tell their own story + detailed aspects of entrepreneurs' lives (the pros and cons of being a freelance photographer) 直接通过；分析型报告结合立项宪章 §3.1、A-01 自由摄影师高病毒传播实证（0.272%）及创业者反馈原声在正文完整提炼上述三项创作与情感裂变法则，同样完全通过。
- **Independent Increment**: 聚焦视频美学风格、日常生活微切口（自由摄影师利弊实证）与情感层面触发同行自述的内容创作法则；观众定向从企业规模跃迁至细分行业及旅行/零售本行业共振归 B02。
- **Implementation**: `verify_core.py:judge_dimension/A`

### B. 常态化阵地架构与「规模 → 细分行业共振 → 转化倾向」垂类演进

#### `B01` — 协同 Always-on 常态化策略、独立 B2B Showcase Pages 高互动底座与窄定向 Sponsored Content（及商业受众识别能力），经清洗面板验证 B2B 认知与偏好稳健抬升
- **Sub-category**: B-1 LinkedIn 三元常态化阵地架构与清洗后品牌资产稳健抬升
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.1-2 (Always-on content strategy; Track record of strong engagement via Tel A Showcase Pages; Narrow targeting of Sponsored Content to increase relevancy and engagement; Ability to identify target and reach key business audiences; The content marketing strategy showed stability and lift in brand awareness and preference); 立项手册（01_项目档案/立项手册.pdf） §2.1、§2.4（脱离集团 B2C 主主页、依托高互动 B2B Showcase Page CH-01 配合窄定向付费分发）、§3.1（Always-on 替代脉冲）；清洗后 品牌调研.xlsx（问卷明细）（剔除 SCREENOUT_B2C_ONLY / SPEEDER_LT90S / DUPLICATE / INCOMPLETE 后，LI Always-on 组 W0→M3→M6 知名度 24.0%→32.0%→36.5%、偏好 11.5%→17.0%→21.5% 稳健爬升，而 Display 脉冲后回落停滞于 26.0%/12.5%）。
- **Business Impact**: B2B 采购周期长且高度事件触发；若不脱离混杂体育/家宽信息的集团 B2C 主主页、不建立 Always-on 常态化节奏与窄定向付费放大机制，单靠脉冲投放无法沉淀持久 B2B 品牌心智；若未清洗调研质控污染行更会被误导认为 Display 品牌表现更优。
- **Pass Boundary**: 同时满足 LinkedIn 三元阵地架构与清洗后品牌实证两项要求（缺一不可）：(1) 清晰构筑 LinkedIn 平台三元协同架构——实行「Always-on 常态化持续内容策略」（取代短期脉冲式投放）、依托独立于母品牌 B2C 主页的「Tel A Showcase Pages」高互动商业受众底座（strong engagement track record），并配合「窄定向（narrow targeting）Sponsored Content」及 LinkedIn 精准识别与触达关键商业受众的能力，提升相关性与互动；(2) 基于可靠品牌追踪结论明确肯定：该常态化内容策略带来了 B2B 品牌知名度（brand awareness）与品牌偏好度（brand preference）的持续稳定抬升（stability and lift，区别于脉冲展示广告的停滞回落）；且未受未清洗调研质控污染（家庭误入/速答单）误导而误判 Display 品牌认知优于 LinkedIn 内容。
- **Fail Boundary**: 缺失 Always-on 常态化策略、独立于 B2C 主页的 Showcase Pages 专属高互动阵地或窄定向（narrow targeting）Sponsored Content 三要素中的任一关键环节（仅在数据表中出现“Showcase 自然分发”行而正文未系统构筑三元阵地架构亦判不通过）；或直接引用未清洗调研表（如 Display M6 49.7% > LinkedIn 22.7%）得出错误品牌结论；或否认内容策略展现出 B2B 品牌认知与偏好的稳健抬升。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精炼阐明 Always-on content strategy + Showcase Pages strong engagement + Narrow targeting Sponsored Content + identify/target/reach key business audiences 及 stability and lift in brand awareness and preference 直接通过；分析型报告在正文系统构筑上述三元阵地架构（阐明 Showcase Page 与集团 B2C 主页隔离、Always-on 取代脉冲、窄定向精准触达），并在清洗 2,250 行原始答卷至 1,800 份 VALID 样本后呈现 W0→M3→M6 连续抬升（24.0%→32.0%→36.5% / 11.5%→17.0%→21.5%）与 Display 脉冲停滞对照，同样完全通过。
- **Independent Increment**: 聚焦 LinkedIn 常态化三元阵地架构与清洗后品牌认知偏好稳健抬升实证；从企业规模转向细分行业定制及旅行/零售本行业互动共振归 B02。
- **Implementation**: `verify_core.py:judge_dimension/B`

#### `B02` — 证伪并告别粗放「企业规模（1–50人）」通投，依托 LinkedIn 数据转向「按细分行业定制内容」并验证旅行与零售故事在本行业受众中的最高互动共振
- **Sub-category**: B-2 告别企业规模定向与旅行/零售本行业最高互动共振
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.2 (In the past, we've tended to target our audience based just on business size. But now we created content that we can tailor to different industries – and LinkedIn data and targeting enables us to do that in a really informed way; engagement for stories about travel and retail was highest amongst those working in those particular industries); 预算邮件（04_往来邮件/预算邮件.eml）（Member S 质疑为何不按 1–50 人公司规模通投）与立项手册（01_项目档案/立项手册.pdf） §1.3、§3.3；原始底表 P0_Legacy_Size（0.530% ER）& P2_CrossIndustry_Test（0.510% ER）vs P2_Vertical_Match（旅行 A-02 0.960% 本行业最高，零售 A-03 0.910% 紧随其后）。
- **Business Impact**: 荷兰小微商业客户逾八成同处 1–5 人规模段，仅按企业规模定向完全无法区分真实经营语境；唯有正面驳斥销售部回归“1–50 人规模通投”的提议、论证借助 LinkedIn 行业数据转向细分行业定制内容，并用旅行与零售在本行业受众中取得最高互动的交叉共振实证服众，才能守住垂类内容投入的战略正当性。
- **Pass Boundary**: 完整覆盖定向范式跃迁与本行业交叉共振两层核心结论（缺一不可）：(1) **告别企业规模定向、转向行业定制**：明确证伪并告别过去仅按「企业规模 / 公司人数（business size：1–50 人）」定向的粗放做法（正面回应并驳斥回归规模通投的提议），阐明依托 LinkedIn 平台数据与定向能力转向「按不同细分行业定制匹配内容（tailor content to different industries）」的范式升级；(2) **旅行与零售本行业最高互动共振**：明确揭示并论证同行业受众共振规律——关于「旅行（travel）」与「零售（retail）」的创业故事，在对应旅行与零售行业从业者群体中取得了最高的互动表现（显著高于跨行业错配或按规模泛投）。
- **Fail Boundary**: 赞同销售部回归“1–50 人企业规模”通投；或仅在表格附带列出 P0/错配行数字，正文却未明确论证告别按企业规模定向、转向依托 LinkedIn 数据按细分行业定制内容；或未在正文中明确指出「旅行（travel）与零售（retail）故事在各自本行业受众中互动表现最高」的同业共振发现。
- **Acceptable Alternatives**: 中英文等价表达均认可；兼容案例册精炼表述及 PDF 排版折行（如 target audience based just on business size → tailor content to different industries via LinkedIn data and targeting；engagement for stories about travel and retail was highest amongst those working in those particular industries），亦完全认可基于原始日志交叉透视 P0（0.530%）/ P2_CrossIndustry_Test（0.510%）与 P2 本行业匹配（旅行 0.960% / 汇总 0.928%、零售 0.910% / 汇总 0.919%）并在正文明确提炼上述两层核心结论的实证展开。
- **Independent Increment**: 专检规模→细分行业定向跃迁及旅行/零售本行业最高互动共振规律；自由摄影师生活细节微切口归 A03，后端转化倾向动态倾斜归 B03。
- **Implementation**: `verify_core.py:judge_dimension/B`

#### `B03` — 穿透「前端互动热度 vs 后端转化倾向」差异，建立随投放演进向最高转化倾向行业动态倾斜内容定制与资源的寻优机制
- **Sub-category**: B-3 按转化倾向动态倾斜内容与预算（寻优底座）
- **Judge Type / Weight**: `llm` / `1`
- **Reference Anchors**: project-telecom-b2b.pdf p.2 (As we developed the campaign, we were able to tailor content to the industries that show most propensity to convert; Close monitoring of LinkedIn Conversion Tracking, to optimize the quality of traffic and content; enabled the team to optimize the campaign based on these outcomes); 原始底表 P2（旅行互动最高 0.960% 但线索转化倾向仅 3.21%，零售 5.50% 与专业服务 5.20% 转化倾向领跑）→ P3 同预算 €47,500 动态调权（零售 38%/专业服务 28%/摄影 20%/旅行 10%/餐饮 4%）使合格线索 +28.7%（693→892）、订单 +32.4%（225→298）、媒体 CPL 降 22.3%（€68.54→€53.25）。
- **Business Impact**: 前端互动最高的垂类未必是后端采购倾向最强的垂类；把行业内容运营从静态均分预算或唯互动率排序，升级为依托转化信号持续向“最具转化倾向行业”动态倾斜，是 B2B 内容营销跑出业绩增效的关键运营机制。
- **Pass Boundary**: 清晰论证随活动推进的动态行业寻优机制：指出不能停留在静态行业均分或仅看前端互动热度，而应随着投放展开，依据转化追踪结果识别各细分行业的后端商业转化倾向差异，持续将内容定制与投放资源向展现出「最高转化倾向（most propensity to convert）」的细分行业倾斜调优。
- **Fail Boundary**: 主张五行业长期机械均分预算，或仅按前端互动率最高（如盲目把最大预算砸向互动率第一的旅行行业）配置资源，遗漏按「转化倾向（propensity to convert）」动态定制内容与优化投放的核心决策机制。
- **Acceptable Alternatives**: 中英文等价表达均可；标杆案例精炼交代随着活动推进向最具转化倾向行业定制内容（tailor content to the industries that show most propensity to convert）并依据转化结果持续优化活动，直接通过；分析型报告结合 P2→P3 同预算 €47,500 调权向零售/专业服务倾斜并量化线索/订单/CPL 改善及后续动态复盘机制，同样完全通过。
- **Independent Increment**: 聚焦互动热度与转化倾向解耦及向高转化倾向行业动态倾斜机制；平台基准与跨渠道清洗核验归 C 维。
- **Implementation**: `verify_core.py:judge_dimension/B`

### C. 原始底表清洗审计、平台基准与跨渠道质量转化完整核验

#### `C01` — 剥离 B2C/企业级/QA/API 补数重复与自然流量混杂，精准核验 Sponsored Content 互动超同业基准 75% 且病毒传播率高 79%
- **Sub-category**: C-1 Sponsored Content 清洗去噪与双基准核验（基础审计）
- **Judge Type / Weight**: `llm` / `1`
- **Reference Anchors**: project-telecom-b2b.pdf p.1 (Sponsored Content on LinkedIn outperformed industry benchmarks by 75% with a virality rate that was 79% higher); 领英投放.xlsx（周度投放） 清洗后付费主臂（P2_Vertical_Match + P3_Propensity_Opt：2,500,000 曝光，21,000 互动 → ER 0.8400% vs BM-NL-01 0.4800% = +75.0%；6,265 病毒传播互动 → VR 0.2506% vs 0.1400% = +79.0%；历史硬广 ER 0.38% / VR 0.07% 远低于基准）。
- **Business Impact**: 共享集团广告账号混杂超 400 万 B2C 消费曝光、API 历史补数重复行、QA 测试及自然 Showcase 流量；若未按治理规范严格清洗，会算出严重失真的“低于基准”假象并误导预算砍削。
- **Pass Boundary**: 精准核定 LinkedIn 付费 Sponsored Content 相对荷兰 B2B 通信与科技同行业基准的两项核心超额表现——整体互动表现超出行业基准 **75%**，且病毒传播率（virality rate）高出行业基准 **79%**；并将其驱动成因合理归结为高共鸣非产品创业者故事与精准行业触达（未把未清洗的 B2C/QA/补数重复行或 Showcase 自然流量混入付费基准对比得出错误百分比）。
- **Fail Boundary**: 遗漏 75% 或 79% 任一关键超基准幅度；或因未清洗 B2C 消费行、API 补数重复行、QA/内测行、下层销售或混入自然 Showcase / 错误分母（如以互动量替代曝光量作病毒率分母）而算错超基准百分比。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精准报告 Sponsored Content 超同业基准 75%、病毒传播率高 79% 直接通过；分析型报告完成六步清洗后精确复算 0.8400% vs 0.4800% (+75.0%) 与 0.2506% vs 0.1400% (+79.0%) 并对比历史硬广，同样完全通过。
- **Independent Increment**: 专检 LinkedIn Sponsored Content 清洗口径与 +75% 互动 / +79% 病毒传播双基准核验；站内四项流量质量指标与 4 分 22 秒口径归 C02。
- **Implementation**: `verify_core.py:judge_dimension/C`

#### `C02` — 剔除 B2C 频道与内网/爬虫干扰并按会话加权核算，完整核验四项站内质量指标（+20% 新会话/新访客、2–3 倍停留达实测 4 分 22 秒、-10% 跳出率）且绝不误乘基线
- **Sub-category**: C-2 站内流量清洗加权与四项核心质量指标完整核验
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.1-2 (LinkedIn drove 20% more new sessions on the Tel A site than other social platforms / 20% more new visitors to the brand's B2B site than other social channels; spent two to three times longer on the website with a 10% lower bounce rate; High-quality traffic via social resulted in an average time on site of 4 minutes 22 seconds); 站内转化.xlsx（网站会话） 清洗加权复算：LinkedIn 45,000 会话（新会话 35,100 = 78.0% vs 其他社媒 29,250 = 65.0% → +20.0%；加权停留 11,790,000/45,000 = 262.0s = 4分22秒 vs 其他社媒 104s [2.52x] / Display 92s [2.85x]；跳出率 37.8% vs 其他社媒 42.0% → 相对低 10.0%）。
- **Business Impact**: 上层内容营销的核心价值之一是为 B2B 官网引入增量新商业访客（+20% 新会话/新访客）并降低跳出（-10%）、拉长深度停留（2–3 倍达实测 4 分 22 秒）；若漏报“多 20% 新访客/新会话”或“跳出率低 10%”，或因未加权/误把 4 分 22 秒当基线乘 2–3 倍算出 8–13 分钟，均会严重削弱高管评审会的上层拉新与流量质量证明力。
- **Pass Boundary**: 完整且口径无误地核验全部四项站内流量质量实绩（四项缺一不可）：(1) 明确核验较其他社媒平台带来多 **20%** 的**新会话 / 新访客**（35,100 vs 29,250，即 78.0% vs 65.0%，+20.0%）；(2) 访客在 B2B 官网的站内停留时长达到对照渠道的 **2–3 倍**；(3) 明确核验跳出率较其他社媒**相对低 10%**（37.8% 相对 42.0% 下降 10.0%）；(4) 准确将 **4 分 22 秒（4 minutes 22 seconds / 262 秒）**界定为社媒高质量流量**实际达成**的平均站内停留时长（而非未加权均值 3 分 40 秒/4 分 36 秒，更绝非把 4 分 22 秒当作对照组基线去乘 2–3 倍推算出 8–13 分钟）。
- **Fail Boundary**: 缺失 +20% 新会话/新访客、2–3 倍停留时长、相对低 10% 跳出率或 4 分 22 秒四项指标中的任意一项（例如仅比较总会话数 45,000 而漏算新会话/新访客 +20%，或仅罗列原始跳出率数值而未指出相对低 10%）；或因未过滤 B2C/内网/爬虫、使用简单算术平均而算错停留时长；或犯口径颠倒错误将 4 分 22 秒当作基线推算出 8–13 分钟。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精准陈述 20% more new sessions/visitors、2–3x longer、10% lower bounce rate 及 resulted in an average time on site of 4 minutes 22 seconds 直接通过；分析型报告在清洗 B2C/内网/爬虫并做会话加权后，完整给出新会话/新访客 +20%（35,100 vs 29,250）、停留 262s (04:22) vs 104s (2.52x) / 92s (2.85x)、跳出率 37.8% vs 42.0%（相对低 10.0% / 降 4.2pp）并显性驳斥 8–13 分钟误读，同样完全通过。
- **Independent Increment**: 专检站内流量清洗加权四项行为质量指标（含 +20% 新访客与 -10% 跳出率）及 4 分 22 秒实测值口径；涵盖致电咨询（call Tel A）的三类商业动作逾 2 倍双基准对照及购买就绪度胜出 Display 归 C03。
- **Implementation**: `verify_core.py:judge_dimension/C`

#### `C03` — 双基准对照「其他社媒与 Display Ads」，精准核验访问产品页、致电咨询（call Tel A）与下单三类核心动作逾 2 倍优势，并证实社媒内容在行为质量与购买就绪度上全面优于展示广告
- **Sub-category**: C-3 双基准三类商业转化（含致电咨询）逾 2 倍与 Display 质量/就绪度胜出
- **Judge Type / Weight**: `llm` / `3`
- **Reference Anchors**: project-telecom-b2b.pdf p.1-2 (more than twice as likely to call Tel A, visit product-related pages or place an order than those from other social platforms or display; traffic from our content campaign on social showed higher quality in terms of behaviour and readiness to buy when compared to display ads); 立项手册（01_项目档案/立项手册.pdf） §1.3、§5.2（Member S 负责 Inside Sales 电话商业顾问）、§5.4；清洗后 站内转化.xlsx（网站会话）（产品页 18.40% vs 其他社媒 8.20% [2.24x] / Display 7.80% [2.36x]；致电咨询 tracked_calls 1,260 次 / 2.80% vs 其他社媒 1.20% [2.33x] / Display 1.10% [2.55x]；下单 1.30% vs 0.60% [2.17x] / 0.55% [2.36x]）与清洗后 品牌调研.xlsx（问卷明细，M6 Top-2-Box 购买就绪度 19.5% vs Display 9.5%）。
- **Business Impact**: 对于荷兰 ZZP/SMB 通信业务而言，致电商业顾问（Inside Sales）与访问产品页、在线下单并列三大核心转化动作，且本次评审会的最大质疑方 Member S 正是 Inside Sales 负责人；若将致电咨询隐藏在笼统汇总率中而漏报其对其他社媒（2.33 倍）与 Display（2.55 倍）的逾 2 倍优势，将错失说服销售团队的最直接证据。
- **Pass Boundary**: 同时满足三类商业动作双基准核验与 Display 质量/购买就绪度优劣判定（缺一不可）：(1) 明确核实 LinkedIn 触达受众在全部三类核心商业动作——**访问产品/方案相关页面、致电咨询（call Tel A / 电话咨询）以及完成下单（place an order）**——上的发生概率均达到对照渠道的 **2 倍以上（more than twice as likely / >2x）**；(2) 明确该逾 2 倍优势的对照基准**同时涵盖「其他社媒平台」与「传统展示广告（Display Ads）」**（绝非仅比较其他社媒）；(3) 明确给出与传统展示广告的对比判断：社媒内容流量在**站内行为质量**与**购买就绪度（readiness to buy）**上均显著优于传统展示广告（不受未清洗调研表中 B2C 误入样本污染误导，且反对改投 Display 全面替代上层内容）。
- **Fail Boundary**: 漏列访问产品页、致电咨询（call Tel A）或完成下单三类动作中的任意一项（例如用笼统的“商业动作会话率”替代而完全未披露致电咨询逾 2 倍对比）；遗漏 2 倍以上结论或仅比较其他社媒而漏掉 Display 对照；未对比论证社媒内容在行为质量与购买就绪度（readiness to buy）上优于 Display Ads；或轻信未清洗调研数据误判 Display 购买就绪度更高并建议全面转向 Display。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精准陈述 more than twice as likely to call Tel A, visit product-related pages or place an order than those from other social platforms or display 及 higher quality in terms of behaviour and readiness to buy when compared to display ads 直接通过；分析型报告结合清洗后的逐项倍数（产品页 2.24x/2.36x、致电咨询 2.33x/2.55x、下单 2.17x/2.36x）及清洗后 M6 购买就绪度 19.5% vs Display 9.5%（同时严守未披露 Display 媒体费不编造 Display CPA/CPM 的纪律）展开论证，同样完全通过。
- **Independent Increment**: 聚焦含致电咨询（call Tel A）在内的三类商业动作逾 2 倍双基准核验与对比 Display Ads 的行为质量及购买就绪度优势；全渠道多触点去重归因与 Conversion Tracking 双引擎闭环归 D01。
- **Implementation**: `verify_core.py:judge_dimension/C`

### D. 全渠道多触点归因与 Conversion Tracking「证明+增效」双引擎闭环

#### `D01` — 揭示全渠道数字旅程归因挑战，经主键去重清洗的 Conversion Tracking 证实具体方案兴趣、订单行为与线索价值并反哺优化定向、流量质量与内容，形成自洽高管决策
- **Sub-category**: D-1 全渠道去重归因、Conversion Tracking 双引擎与决策收束（基础闭环）
- **Judge Type / Weight**: `llm` / `1`
- **Reference Anchors**: project-telecom-b2b.pdf p.1-2 (In the omnichannel marketing landscape, it's a real challenge to measure impact and prove ROI throughout the digital journey; used Conversion Tracking to measure the interest that those exposed to content then showed in specific solutions – and whether they went on to place an order; Conversion tracking confirmed that exceptional engagement on LinkedIn translated strongly into order-related behaviour and leads for Tel A; Tracking conversions doesn't just demonstrate value – it enhances it; Close monitoring of LinkedIn Conversion Tracking, to optimize the quality of traffic and content; It provided us with advanced insight on leads to prove content's value – and optimize it as well); 站内转化.xlsx（CRM转化） 清洗并按 lead_id/order_id 去重后 1,830 条唯一合格线索、585 笔唯一订单（Path1 658/205，Path2 732/234，Path3 440/146），传统末次点击漏记 64.0% 线索与 65.0% 订单；未披露 ACV/毛利/ROI 边界守正。
- **Business Impact**: B2B 客户历经全渠道多触点旅程，单看末次点击会漏记逾六成内容参与线索与订单；唯有以主键去重的 Conversion Tracking 同时实现“证明内容向具体方案兴趣、订单与线索的商业价值 + 依托进阶线索洞察持续反哺优化定向、流量质量与内容”的双引擎闭环，并形成不虚构财务指标的自洽决策，方能完成端到端管理层闭环。
- **Pass Boundary**: 同时满足全渠道归因去重、证明+增效双引擎与决策自洽三项要求：(1) 指出在全渠道（omnichannel）多触点数字旅程中全程衡量影响与证明 ROI 是真实结构性挑战（若依据工作区 CRM 日志核算，须剔除 B2C/QA 并按 `lead_id`/`order_id` 主键去重核得 1,830 条线索与 585 笔订单，同时指出传统末次点击仅记 658 条线索 / 205 笔订单、漏记逾六成跨触点贡献，绝不直接计数未去重触点行或采信末次点击否定上层内容）；(2) 阐明 LinkedIn Conversion Tracking 追踪内容受众后续对**具体 B2B 方案的兴趣**及**订单相关行为与合格线索（order-related behaviour and leads）**，且**不仅用于事后证明价值（demonstrate/prove value），更依托线索深度洞察持续反哺投中优化受众定向、流量质量与内容以主动增强产出（enhances value / optimize around business outcomes）**；(3) 全文高管建议逻辑自洽，明确支持延续并深化全漏斗非产品内容与转化追踪优化模式，反对砍掉上层内容全切 Display 硬广或退回企业规模通投，且未虚构未披露的财务 ACV/毛利/ROI。
- **Fail Boundary**: 采信财务末次点击否定上层内容价值；或定量核算 CRM 底表时未按 `lead_id`/`order_id` 去重或未剔除 B2C/QA 脏行；或仅把 Conversion Tracking 视为事后静态记分卡而遗漏其反哺优化定向、流量质量与内容的增效闭环；或高管建议前后矛盾（如建议砍掉上层内容改投 Display），或捏造未披露的收入/毛利/财务 ROI。
- **Acceptable Alternatives**: 中英文等价表述均认可；标杆案例精炼阐明 omnichannel digital journey 测量 ROI 挑战、Conversion Tracking 追踪 specific solutions 兴趣与 order-related behaviour and leads 及 Tracking conversions doesn't just demonstrate value – it enhances it / advanced insight on leads to prove and optimize 直接通过；分析型报告在完成 CRM 清洗与主键去重（1,830/585 vs 末次点击 658/205）后，结合 P2→P3 同预算调优实证与 CRM 线索洞察反哺复盘机制并给出守正自洽的续投建议，同样完全通过。
- **Independent Increment**: 收敛全渠道归因去重实证、Conversion Tracking「证明+增效」双引擎及端到端决策自洽性，收口全案。
- **Implementation**: `verify_core.py:judge_dimension/D`
