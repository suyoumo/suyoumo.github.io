---
layout: post
title: "Claude Opus 5.6 / Sonnet 5.6、Gemini Helium、Kimi K3.2 Flash《四方风起，各赴山海》"
date: 2026-12-29
categories: model-eval
tags: [claude, gemini, kimi, llm-eval, model-eval]
---

> 数据口径：本文分数取自本站综合榜单当前收录数据，排名来自截至 2026 年 12 月 29 日的 12 月榜单快照（对局得分率排名，非统一试卷正确率）。计入月榜排名的最低基准数为：综合 6 项、Code 3 项、General 5 项，计入项多少会直接影响对局得分率。同一基准常并存厂商报告与 Artificial Analysis（AA）等不同来源，本文对比优先在同一张报告表或同一 AA 口径内进行并注明来源，跨来源分数不作直接加减。所有成绩均非本文独立复测。榜单未收录这四款模型的 Token 用量、价格与时延数据，本文不据此推断速度、成本或“性价比”；3DGameAgentBench 1.0 的 25 个模型成绩与 ClawProBench 实测中也暂无这四款模型，相关章节不作引用。

## 基本情况

五天，四款模型。按榜单记录的发布日期，12 月 18 日 Google 推出 Gemini Helium，12 月 21 日 Anthropic 在同一天放出 Claude Opus 5.6 与 Claude Sonnet 5.6，12 月 22 日月之暗面（Moonshot）跟进发布 Kimi K3.2 Flash。再往前数四天，12 月 14 日 OpenAI 的 GPT-6.3 Astra 才刚刚登场。年末最后两周的旗舰与准旗舰席位，被挤成了一张密不透风的时刻表。

各家的迭代间隔并不相同。Opus 5.6 距 Opus 5.5（9 月 22 日）相隔 90 天，Sonnet 5.6 距 Sonnet 5.5（9 月 28 日）相隔 84 天，接近一个季度一次的大版本节奏。Google 的步子明显更碎：Helium 距 Hydrogen（11 月 12 日）只有 36 天，距 Neon（11 月 23 日）更是只有 25 天。月之暗面的 K3.2 Flash 距 K3.1 Pro（10 月 24 日）为 59 天，距 K3（7 月 17 日）则为 158 天——在 K3.1 Pro 之后不到两个月，又补了一枚名字里带着 Flash 的新棋子。

它们登场时的市场背景并不轻松。11 月的 Claude Fable 5.2（11 月 9 日）和 Gemini 4 Neon 已经把第一梯队的门槛抬高，12 月的 GPT-6.3 Astra 又在月榜拿下综合第 2（98.8）；国产阵营里，DeepSeek-V4.1-Flash-1214（综合全球第 21、国产第 3，88.1）和 MiniMax-M4（综合全球第 22、国产第 4，87.8）也在同一周前后把分数咬得很紧。这四款模型并非走进真空，而是直接落进了一个高分密集的红海。

先看它们在 12 月榜单上的位置与计入基准覆盖（得分率满分按 100 计，`new` 为月榜 12 月新发标识）：

| 模型 | 综合排名（全球） | Code 排名（全球） | General 排名（全球） | 计入项数（综合 / Code / General） | 收录基准总数 |
| --- | --- | --- | --- | --- | --- |
| Claude Opus 5.6 | 第 1（100.0，new） | 第 1（99.6，new） | 第 1（99.4，new） | 18 / 4 / 14 | 30 |
| Claude Sonnet 5.6 | 第 4（98.1，new） | 第 5（96.3，new） | 第 4（98.1，new） | 17 / 3 / 14 | 29 |
| Gemini Helium | 第 9（94.8，new） | 第 11（92.1，new） | 第 9（94.7，new） | 14 / 4 / 10 | 19 |
| Kimi K3.2 Flash | 第 18（89.2，new；国产第 1） | 第 18（87.1，new；国产第 1） | 第 21（87.0，new；国产第 3） | 20 / 6 / 14 | 42 |

这张表需要配着前代读才有分寸。Opus 5.6 三个第一，但计入综合的基准只有 18 项，Opus 5.5 是 59 项（当月榜综合第 7、95.6，Code 第 4、97.5，General 第 8、95.1）；Sonnet 5.6 的 Code 第 5 刚好踩线 3 项计入，而 Sonnet 5.5 有 6 项计入（综合第 10、93.7）。Helium 综合第 9（94.8），夹在自家 Neon（综合第 5、97.0）与 Hydrogen（综合第 14、91.4）之间。K3.2 Flash 一口气收录了 42 个基准键，是四者中最多的，但里面包含多项厂商内部基准，真正计入综合、Code、General 的是 20、6、14 项。

作为旁证，Anthropic 报告也引用了 AA Intelligence Index v5.1（按本站规则该指数不计入排名）：其中 Opus 5.6 为 65，GPT-6.3 Astra 为 61，Sonnet 5.6 与 Neon 同为 59，Helium 与 Opus 5.5 同为 55，Sonnet 5.5 为 52。相对座次与月榜大体同向，但座次相近不代表能力结构相同——下面逐一看这四款模型各自锋利的地方和露出的短板。

## Claude Opus 5.6：三榜第一的王座，也有填不平的洼地

如果说 12 月榜单要选一个最显眼的统治者，只能是 Anthropic 的 Claude Opus 5.6。综合、Code、General 三榜第一，且全部带着本月新发布的 `new` 标记。但它的领先并不是把前代所有分数简单加高，而是在代码、长上下文、科学推理几块硬骨头上明显发力，同时在部分办公与经济价值基准上露出了令人意外的回落。

### 优势

#### 1. 代码攻坚重回王座，代码题面与终端任务双线登顶

Opus 5.6 在代码上的领先是实打实拉开分差的。先看第三方口径：FrontierCode 2.0 按 Artificial Analysis 来源计，Opus 5.6 拿到 51 分，在收录该口径成绩的 69 个模型中排第 1，高于 Claude Sonnet 5.6 的 49、Claude Fable 5.2（Max）的 49、GPT-6.3 Astra（Max）的 48，也比自家 Opus 5.5 的 47 高出 4 分，比 Gemini 4 Neon 的 44 高出 7 分。

厂商报告口径同样支持这个结论。在 Anthropic 官方报告的 FrontierCode 2.0 Main 同一张表中，Opus 5.6 报出 57.6，排在收录该表成绩的 9 个模型之首：高于 Fable 5.2 的 50.2、Opus 5.5 的 47.3（提升 10.3 分）、Neon 的 46.2，以及 GPT-6.3 Astra 的 44.1。这不是单一测试的偶然冒尖，而是两套口径同时把分差拉大。

终端编程也一样硬。Terminal-Bench 4.1（Cheating-Adjusted Accuracy，反作弊调整准确率）在 AA 口径下，Opus 5.6 拿到 74 分，在 72 个有该口径成绩的模型中排第 1，明显高于 Kimi K3.1 Pro 的 69、GPT-6.3 Astra（Max）的 66、Sonnet 5.6 的 63 和 Opus 5.5 的 59。在 Anthropic 报告同表中，官方口径的 73.0 也高于 Opus 5.5 同表的 69.2 与 Neon 同表的 65.2。再加上 WebDevArena 1853 分（在 137 个有该成绩的模型中仅次于 GPT-6.3 Astra 的 1938 排第 2，高于 Opus 5.5 的 1820），它计入 Code 的 4 项指标里有 3 项都站在最顶端。

#### 2. 长上下文、科学终端与知识准确率的“补课式”跃升

比起代码，Opus 5.6 相对前代增幅最夸张的地方其实在通用与科学侧。最典型的是长上下文基准 MLCR-AA（AA 口径）：Opus 5.5 只有 28 分，Opus 5.6 直接跳到 59 分，净增 31 分、翻了一倍以上，在 96 个模型中排第 1，把 Sonnet 5.6 的 48 和 Fable 5.2 的 44 都甩在身后。对需要一次性读入大型代码库或长文档的 Agent 任务，这个涨幅比综合名次从第 7 到第 1 更值得琢磨。

科学向终端任务同样在跨台阶。Terminal-Bench-Science 0.1 在 AA 口径下，Opus 5.5 为 59，Opus 5.6 来到 80（净增 21 分），在 73 个模型中仅次于 GPT-6.3 Astra（Max）的 83 排第 2，高于 Neon 的 72、Sonnet 5.6 的 71 和 Gemini Helium 的 62。Anthropic 官方报告同表给出的数字方向一致：79.3 对 Opus 5.5 同表的 58.7，高出 20.6 分。

知识准确与难题推理也跟了上来。AA-Omniscience Accuracy（知识准确率）AA 口径下，Opus 5.6 为 76（144 个模型中仅次于 Fable 5.2（Max）的 79 排第 2），高于 Opus 5.5 的 66 和 GPT-6.3 Astra 的 65。HLE-Diamond 从 Opus 5.5 的 68 提升到 76，超过 GPT-6.3 Astra（Max）的 74，与 Fable 5.2（xHigh）的 76 持平，仅低于 Fable 5.2（Max）的 80；CritPT 则从 68 提升到 71（Fable 5.2（Max）为 77）。这几项都是计入 General 的正式指标，不是只在报告里锦上添花的展示项。

#### 3. 办公自动化、医疗与工程实务的“多面手”成色

进入具体干活的专业场景，Opus 5.6 在多项任务上拿出了很有说服力的同表对照。医疗方向的 HealthBench Professional（Anthropic 报告同表，计入 General）为 76.7，高于 Opus 5.5 同表的 71.4、Neon 的 75.1 和 GPT-6.3 Astra 的 72.0。机械与工程制图相关的 BenchCAD（计入 General，同表口径）从 Opus 5.5 的 65.3 猛增到 91.4，提高 26.1 分，也超过 Fable 5.2 同表的 83.5。

自动化与办公流程的改善更醒目，但这里必须把口径说透。AutomationBench-AA v1.5 这一项在 AA 实测口径下，Opus 5.6 拿到 92 分，在 38 个有 AA 成绩的模型中排第 1，高于 Neon 的 89、Gemini Helium 的 85、GPT-6.3 Astra（Persistent 24h）的 84 和 Sonnet 5.6 的 83；Opus 5.5 的 AA 成绩仅为 65，前后相差 27 分。而在厂商报告口径下，同一基准键收录的数值体系不同（同键下 Opus 5.6 报告为 63.0、Opus 5.5 同表为 27.0、Neon 同表为 71.0），两组数字不能混着比。该基准目前不计入月榜排名。

类似的实务亮点还有不计入排名的 AA-InboxBench（邮件/收件箱任务）：AA 口径 53 分，仅次于 GPT-6.3 Astra 的 60，高于 Neon 的 40、Fable 5.2 的 27 和 Opus 5.5 的 20。安全方向的 CVE Rediscovery（漏洞复现，不计入排名）在同一张 Anthropic 报告中从 Opus 5.5 的 81.2 提升到 91.2。即便是样本很小的专业测试也能看到它在往上走：DeepRSI v1.1（AA Elo，仅 11 个模型）报 1987，高于 GPT-6.3 Astra 的 1794 和 Opus 5.5 的 1694；Harvey LAB 2.0 官方 Elo 为 2219，在收录该官方口径的 7 个模型中高于 Fable 5.2 的 2132、Opus 5.5 的 2031 和 GPT-6.3 Astra 的 1996。小样本的名次不宜放大，但趋势是连贯的。

### 不足

#### 1. GDPval-AA v2 明显回落，前代的经济价值优势没有接住

最能提醒读者“别只看三榜第一”的数字是 GDPval-AA v2（AA 口径 Elo，计入综合与 General）：Opus 5.6 只有 1769，反而比 Opus 5.5 的 1866 低了 97 分，也比 Sonnet 5.5 的 1838 低 69 分，甚至落后于 K3.1 Pro 在该指标 AA 口径下的 1857 和自家 Sonnet 5.6 的 1804。前代在经济价值类任务上攒下的领先，这一代不但没有扩大，反而丢了近百分的 Elo 优势。这是它计入排名指标里最清楚的一处退步。

#### 2. 竞技场与 Briefcase 不升反降，Agent 交互没跟着代码一起涨

代码能力大涨，并没有同步转化成人类偏好评测和通用 Agent 交互的优势。AgentArena 上，Opus 5.6 为 1367，低于 Opus 5.5 的 1388（差 21 分），也低于 Fable 5.2（Max）的 1448 和 GPT-6.3 Astra 的 1395——而 AgentArena 恰恰是它计入 Code 排名的 4 项之一。TextArena 上它只有 1494，低于 GPT-6.3 Astra 的 1552、Neon 的 1518、Fable 5.2 的 1505，也略低于 Opus 5.5 的 1503。

AA-Briefcase（AA Elo，计入 General）同样如此：Opus 5.6 为 1757，排在 Sonnet 5.5（1804）、Opus 5.5（1787）和 Fable 5.2（1778）之后。这三项 Arena 与 Briefcase 都是多模型混战里很考验稳定性的指标，它们提示我们：Opus 5.6 更擅长把高难度题做对，不等于在所有开放交互里都比前代更讨人喜欢或更稳。

#### 3. 法律实务通过率与非幻觉率仍是短板，覆盖广度也窄于前代

Harvey LAB-AA（法律智能体基准，按 AA 口径，计入综合与 General）上，Opus 5.6 的通过率只有 7，虽然比 Opus 5.5 的 AA 成绩 4 高了 3 分，但远低于 GPT-6.3 Astra 的 18 和 GPT-6.2 Astra 的 15（与 Fable 5.2 同为 7）。整个榜单在该口径下的绝对通过率都不高，但 7 对 18 的差距依然是客观存在的。

知识准确性高了，不等于更懂得“不知道就闭嘴”。AA-Omniscience Non-Hallucination Rate（非幻觉率，越高越好，AA 口径）Opus 5.6 为 69，比 Opus 5.5 的 50 已进步 19 分，但仍低于 Google 系的一串分数：Gemini 4 Argon 96、Hydrogen 92、Carbon 89、Neon 86、Helium 82（GPT-6.3 Astra 该项更低，只有 36，说明不胡说并不是这一代模型的普遍能力）。最后还有覆盖边界：Opus 5.6 计入综合的基准为 18 项，远少于 Opus 5.5 的 59 项；在共同基准上拿到 100.0 的对局得分率值得肯定，但不宜直接读成“所有方向都无死角领先”。

## Claude Sonnet 5.6：离大哥只差半步，却偏科偏得很诚实

Anthropic 这次没有只让 Opus 唱独角戏，Sonnet 5.6 在同一时间拿到了月榜综合第 4（98.1）、General 第 4（98.1）和 Code 第 5（96.3）。它的成绩画像非常鲜明：知识、科学和医疗往上猛追旗舰，部分空间任务甚至反超自家大哥；但终端编程出现回落，Briefcase 也没守住前代的高分。对一款定位低于 Opus 的产品来说，这是一份“长板很尖、接缝也清楚”的答卷。

### 优势

#### 1. FrontierCode 逼近旗舰，代码题面能力下放到新高度

如果只看代码题面能力，Sonnet 5.6 几乎摸到了第一梯队的门槛。FrontierCode 2.0 的 AA 口径下，Sonnet 5.6 拿到 49 分，仅次于 Opus 5.6 的 51，与 Fable 5.2（Max）的 49 并列，高于 GPT-6.3 Astra（Max）的 48、Opus 5.5 的 47、Neon 的 44，以及自家 Sonnet 5.5 的 42（提高 7 分）和 Gemini Helium 的 40。

Anthropic 报告同表的 FrontierCode 2.0 Main 更直观：Sonnet 5.6 为 52.1，在 9 个模型中仅次于 Opus 5.6 的 57.6 排第 2，高于 Fable 5.2 的 50.2、Opus 5.5 的 47.3、Neon 的 46.2、GPT-6.3 Astra 的 44.1；相比 Sonnet 5.5 同表的 42.2，提高了 9.9 分。对 Sonnet 这条产品线而言，这是一次很有含金量的代际跳跃。

只是月榜 Code 第 5 背后的 3 项计入指标需要拆开看：它们是 FrontierCode 2.0（AA 49）、Terminal-Bench 4.1（AA 63）和 AgentArena（1344），并不包含 WebDevArena（Sonnet 5.6 暂无该项成绩）。其中 AgentArena 的 1344 比 Sonnet 5.5 的 1291 提高了 53 分，但仍低于 Fable 5.2 的 1448、GPT-6.3 Astra 的 1395 和 Opus 5.5 的 1388。它的 Code 高分更多由代码题面撑着，而不是三项齐头并进。

#### 2. 知识与科学推理大幅补齐短板，准确率挤进全球前三

Sonnet 5.5 在知识准确率上的老短板是 51 分（AA-Omniscience Accuracy，AA 口径），这一次 Sonnet 5.6 直接拉到了 72 分——净增 21 分，在 144 个有 AA 成绩的模型中仅次于 Fable 5.2（Max）的 79 和 Opus 5.6 的 76 排第 3，高于 GPT-6.3 Astra 的 65 和 GPT-6.2 Astra 的 69，更明显高于 Neon 的 60 和 Gemini Helium 的 56。这一项是计入 General 的核心指标，21 分的涨幅足以改变整个模型在通用问答里的气质。

科学终端任务的变化同样可观。Terminal-Bench-Science 0.1 在 Anthropic 报告同表中从 Sonnet 5.5 的 59.9 提升到 74.9，净增 15.0 分，已经接近 Opus 5.6 同表的 79.3，高于 Helium 同表的 61.0（GPT-6.3 Astra 同表为 78.9）。在 AA 口径下也是 71 对 54 的提升（+17），高于 Helium AA 的 62，低于 Opus 5.6 AA 的 80。难题推理上，HLE-Diamond（AA）从 53 升到 66（+13），CritPT（AA）从 59 升到 66（+7），FrontierPhysics（AA）从 23 升到 27。科学、知识与硬推理三条线同时向上，是它 General 能拿到第 4（98.1）的主要支撑。

#### 3. 医疗与长上下文稳追旗舰，3D 空间任务小胜自家大哥

在应用侧，Sonnet 5.6 有几处表现甚至让人觉得“买大哥不如看它一眼”。HealthBench Professional（Anthropic 报告同表，计入 General）拿到 76.1，比 Sonnet 5.5 同表的 70.8 提高 5.3 分，与 Opus 5.6 的 76.7 只差 0.6 分，同时高于 Neon 的 75.1 和 GPT-6.3 Astra 的 72.0。

长上下文同样排进前列：MLCR-AA（AA 口径）Sonnet 5.6 为 48，在 96 个模型中仅次于 Opus 5.6 的 59 排第 2，高于 Fable 5.2 的 44、Sonnet 5.5 的 42 和 GPT-6.3 Astra 的 41（GPT-6 Astra 为 42），更远高于 Helium 的 36 与 Hydrogen 的 21。BenchCAD（同表，计入 General）也从 Sonnet 5.5 的 60.9 提升到 82.0（+21.1），逼近 Fable 5.2 的 83.5。

最有反差感的一项是 AA-3D v2（AA Elo，不计入排名）：Sonnet 5.6 拿到 1259，居然高于自家大哥 Opus 5.6 的 1246，也比 Sonnet 5.5 的 1110 和 Opus 5.5 的 1115 高出约 140 分以上。一个“小弟”在空间推理上把大哥挤到身后，再次说明这一代 Anthropic 模型的能力增长并不是整齐划一的线性缩放。

### 不足

#### 1. 终端编程轻微回落，与 Opus 5.6 的实操差距依然悬殊

Sonnet 5.6 最不该出现、却偏偏出现退步的地方是终端编程。Terminal-Bench 4.1（反作弊调整准确率）在 Anthropic 官方报告同表中，Sonnet 5.6 为 67.9，略低于 Sonnet 5.5 同表的 68.8（低 0.9 分）；AA 口径下同样是 63 对 66（低 3 分），不及 Opus 5.6 AA 的 74（差 11 分），也不及 Neon 的 65 和 GPT-6.3 Astra（Max）的 66。

终端上的保守还体现在具身/仿真操作相关的不计排名指标上。RoboDojo Sim 在 Anthropic 报告同表中，Sonnet 5.6 为 59.6，虽然比 Sonnet 5.5 同表的 37.6 提高了 22.0 分，但跟 Opus 5.6 同表的 82.2 相比仍差 22.6 分，也落后于 GPT-6.3 Astra 的 75.5。此外，AutomationBench v1.5 在厂商报告同表口径下，Sonnet 5.6 为 50.0，明显低于 Neon 同表的 71.0 和 Opus 5.6 同表的 63.0（该项在 AA 口径下它为 83，两套测试配置差异很大，此处仅在同一官方口径内比较）。会在 FrontierCode 里解题，和能在终端与仿真环境里把活干完，在 Sonnet 5.6 身上确实是两件事。

#### 2. AA-Briefcase 比前代倒退 73 分，竞技场与法律实务仍居下游

如果说 GDPval-AA v2 是 Opus 5.6 的痛点，AA-Briefcase 就是 Sonnet 5.6 的痛点。这项专业事务基准（AA Elo，计入 General）上，Sonnet 5.5 曾拿到 1804 的全榜高位，Sonnet 5.6 却回落到 1731，少了 73 分；不仅低于 Opus 5.5 的 1787 和 Fable 5.2 的 1778，也低于 Opus 5.6 的 1757。在偏专业交付物的评测上，这一代 Sonnet 并没有复制它在知识准确率上的猛劲。

开放竞技场与垂直行业基准也没能补上这块缺口。TextArena 为 1492，在收录该成绩的上百个模型里排在 1494 的 Opus 5.6、1503 的 Opus 5.5 之后，更远低于 GPT-6.3 Astra 的 1552。Harvey LAB-AA（AA 口径，计入 General）通过率仅 6，虽然比 Sonnet 5.5 AA 的 3 略高，但与 GPT-6.3 Astra 的 18、GPT-6.2 Astra 的 15 相去甚远；非幻觉率（AA 口径）65，也低于 Helium 的 82 和 Neon 的 86。

#### 3. Code 只踩线 3 项计入，第 5 名的成色需要打上覆盖折扣

最后要提醒的还是覆盖度。Sonnet 5.6 目前共收录 29 个基准键，计入综合 17 项（Sonnet 5.5 为 35 项），计入 General 14 项，但计入 Code 的只有 3 项，刚好压在最低门槛上。缺少 WebDevArena，意味着它在前端与 Web 开发这个热门方向上少了一块重要拼图；3DGameAgentBench 1.0 与 ClawProBench 也都没有它的实测。月榜 Code 第 5（96.3）当然是对现有成绩的真实计算结果，但在把它的代码能力排进 GPT-6.3 Astra（第 3）与 Fable 5.2（第 2）之后那档时，最好同时记住：它是在更窄的共同试卷上考出的这个名次。

## Gemini Helium：低幻觉底色依旧鲜明，代码攻坚拖住了脚步

Gemini Helium 是这四款里最需要先交代“家族坐标”的一个。在 Google 自家产品线里，上面压着 11 月 23 日发布的 Gemini 4 Neon（月榜综合第 5、97.0），下面垫着 11 月 12 日发布的 Gemini 4 Hydrogen（综合第 14、91.4），Helium 以综合第 9（94.8）正好卡在中间，Code 第 11（92.1）、General 第 9（94.7）。它身上既有 Google 系一贯的“稳”和“克制”，也有明显的攻坚乏力。

### 优势

#### 1. 专业事务处理大幅跃升，Briefcase 与自动化同时挤进前列

Helium 最亮眼的进步不在聊天，而在专业交付与办公流程。AA-Briefcase（AA Elo，计入综合与 General）上，Helium 拿到 1751 分，按各模型最高分排列在收录该成绩的模型中位居第 5，仅次于 Sonnet 5.5（1804）、Opus 5.5（1787）、Fable 5.2（1778）和 Opus 5.6（1757），高于 GPT-6.3 Astra（Max）的 1748。对比自家前代，这个分数比 Hydrogen 的 1562 暴涨了 189 分，也比 Neon 的 1691 高出 60 分——在 Briefcase 这一项上，Helium 反而跑赢了定位更高的 Neon。

自动化任务也是同一方向。AutomationBench-AA v1.5 按 AA 口径（不计入月榜排名）计，Helium 拿到 85 分，在 38 个模型中仅次于 Opus 5.6 的 92 和 Neon 的 89 排第 3，高于 GPT-6.3 Astra（Persistent 24h）的 84、Sonnet 5.6 的 83 和 Fable 5.2 的 81。需要注意的是，厂商报告同表口径下 Helium 的这一项为 52.0，低于 Neon 同表的 71.0 和 Opus 5.6 的 63.0，高于 Sonnet 5.6 的 50.0。无论按哪套口径，它比 Sonnet 5.6 在该项上都占着一点便宜，但两套配置之间的差距本身也说明：自动化基准对测试环境极其敏感。

#### 2. “不胡说”的家族底色仍在，非幻觉率明显高于多数旗舰

在大模型越来越敢答、也越来越敢编的今天，Gemini 系的一项传统强项依然保留在 Helium 身上：AA-Omniscience Non-Hallucination Rate（非幻觉率，越高越好，AA 口径，计入 General）。Helium 拿到 82 分，在 143 个有 AA 成绩的模型中排在第 7（与另外 3 个模型同处 82 分档，前面只有 6 个更高分数），明显高于 Opus 5.6 的 69、Kimi K3.2 Flash 的 69、Sonnet 5.6 的 65，更是 GPT-6.3 Astra 36 的两倍以上。对医疗、法律、研究等“答错比不答代价更大”的场景，82 的非幻觉率是一个实打实的吸引力。至于它比 Hydrogen 的 92 掉了多少，我们在不足部分照实说。

与“知之为知之”配套的知识准确率也有小幅进步：AA-Omniscience Accuracy（AA）为 56，高于 Hydrogen 的 50。长上下文检索同样有代际改善：MLCR-AA（AA 口径，计入 General）Helium 为 36，比 Hydrogen 的 21 高出 15 分，也略高于 Neon 的 32——尽管距离榜首 Opus 5.6 的 59 和 Sonnet 5.6 的 48 还有明显差距。

#### 3. Web 开发与科学/终端测试对 Hydrogen 完成稳步换代

横向跟自家 Hydrogen 比，Helium 在几项偏实操的基准上确实拿出了“新一代”的样子。WebDevArena 上（计入 Code），Helium 为 1756 分，比 Hydrogen 的 1697 高出 59 分；虽然与 GPT-6.2 Sol 的 1756 同分、低于 Neon 的 1762、K3.2 Flash 的 1780 和 Opus 5.6 的 1853，但放进全榜 137 个有该成绩的模型里仍能排到并列第 10。

科学终端与极限知识题也有可见抬升。Terminal-Bench-Science 0.1 在 AA 口径下，Helium 为 62，比 Hydrogen 的 50 提高 12 分（仍低于 Neon AA 的 72）。HLE-Diamond（AA）从 Hydrogen 的 59 提升到 65（+6），接近 Sonnet 5.6 的 66；Terminal-Bench 4.1 在 AA 口径下从 Hydrogen 的 55 提升到 62（+7），AgentArena 从 Hydrogen 的 1265 提升到 1283（+18）。单项拿出来都不算第一梯队顶端，但叠在一起，足以解释它为什么能压过 Hydrogen、站上综合第 9。

### 不足

#### 1. 代码攻坚是最明显的短板，FrontierCode 在官方对比表中垫底

Helium 在代码上的窘境，用一组同表对比就能说透。Anthropic 报告的 FrontierCode 2.0 Main 收录了 9 个模型，Helium 为 37.0，正好排在第 9 垫底：不仅远低于 Opus 5.6 的 57.6 和 Sonnet 5.6 的 52.1，也低于 Opus 5.5 的 47.3、Neon 的 46.2、GPT-6.3 Astra 的 44.1 和 Sonnet 5.5 的 42.2。

第三方 AA 口径并未给出更宽容的答案：FrontierCode 2.0 的 AA 成绩 Helium 只有 40，低于 Opus 5.6 的 51、Sonnet 5.6 的 49、Fable 5.2（Max）的 49、GPT-6.3 Astra 的 48 和 Neon 的 44，仅比 Hydrogen 的 39 高 1 分（在 69 个模型中排第 14）。终端上同样偏弱：Terminal-Bench 4.1 官方报告同表 60.0，低于同表 Opus 5.5 的 69.2、Neon 的 65.2、Sonnet 5.6 的 67.9 和 Opus 5.6 的 73.0；AA 口径的 62 也低于 GPT-6.3 Astra（Max）的 66、Neon 的 65 与 Opus 5.6 的 74。月榜 Code 第 11（92.1），基本反映了它在代码方向的定位。

#### 2. 知识准确与硬推理被 Neon 压制，CritPT 不升反降

跟自家大哥 Neon 比，Helium 在硬核知识与推理基准上几乎全面落后。AA-Omniscience Accuracy（AA）Helium 为 56，低于 Neon 的 60、GPT-6.3 Astra 的 65、Opus 5.6 的 76 和 Sonnet 5.6 的 72；在 144 个有该成绩的模型中排第 16。HLE-Diamond（AA）65 也低于 Neon 的 71 和 Opus 5.6 的 76，CritPT（AA）63 低于 GPT-6.3 Astra 的 72、Opus 5.6 的 71 和 Sonnet 5.6 的 66。

更值得注意的是，CritPT 在 Helium 这里出现了代际倒退：Hydrogen 的 AA 成绩是 66，Helium 反而只有 63，低了 3 分。科学终端也一样，前面刚提过 Terminal-Bench-Science 0.1 的 AA 62 比 Hydrogen 高，但放到 Neon 旁边，Neon 是 72，Helium 仍差 10 分；FrontierPhysics（AA）20 同样低于 Neon 的 25。综合月榜上它落后 Neon 4 个名次、2.2 个得分率点，这些通用与推理指标上的落差就是直接原因。

#### 3. 非幻觉率比 Hydrogen 掉了 10 分，“最稳 Gemini”的名号要让位

Helium 的非幻觉率 82 放在全行业依然优秀，但放在 Google 自家谱系里却不是最高，甚至在倒退。同一 AA 口径下，Hydrogen 是 92，Argon 是 96，Carbon 是 89，Neon 是 86——Helium 的 82 比 Hydrogen 低了整整 10 分，在四款 Gemini 对比中也垫底。这说明它在提升任务执行与前端能力的同时，并没有把 Hydrogen 身上那种极致的“谨慎”完整继承下来，或者说，更敢作答与更容易幻觉在这代模型身上依然是一对权衡。

此外，它的榜单覆盖也比兄弟型号窄：计入综合的只有 14 项（Hydrogen 为 20 项，Neon 为 31 项），收录基准总数也只有 19 项。在 Anthropic 报告引用的 AA Intelligence Index v5.1（不计入本站排名）中，Helium 为 55，只与上一代 Opus 5.5 的 55 持平，低于 Opus 5.6 的 65、Fable 5.2 的 62、GPT-6.3 Astra 的 61 和 Neon 的 59。综合第 9 是一个体面的位置，但夹在 Neon 的光环之下，Helium 还需要更鲜明的理由来回答“为什么选我而不是加一档上 Neon”。

## Kimi K3.2 Flash：国产双榜第一的快马，偏科与后劲都写在分数里

月之暗面的 Kimi K3.2 Flash 是这四款里身份最特殊的一个：它不叫 Pro，也不叫 Max，名字里挂着 Flash，却在 12 月榜单上拿下了综合国产第 1（全球第 18，89.2）和 Code 国产第 1（全球第 18，87.1）。不过在 General 榜单上，它排国产第 3（全球第 21，87.0），落后于自家 K3.1 Pro（国产第 1，89.5）和 Qwen4-Max（国产第 2，88.3）。这个“综合与代码登顶、通用第三”的组合，本身就是理解 K3.2 Flash 的钥匙。

### 优势

#### 1. 前端实战杀入全球前五，WebDevArena 甩开前代一截

K3.2 Flash 最拿得出手的单项成绩，毫无疑问是 WebDevArena。它拿到 1780 分，在 137 个有该成绩的模型中排第 5，排在它前面的只有 GPT-6.3 Astra 的 1938、Opus 5.6 的 1853、Opus 5.5 的 1820 和 Fable 5.2（xHigh）的 1815。它力压 GPT-6.2 Astra 的 1779、Neon 的 1762 和 Helium 的 1756，比自家 K3.1 Pro 的 1682 高出 98 分，比 K3 的 1659 高出 121 分。WebDevArena 是计入 Code 的核心指标，这一下就把它的 Code 基本盘抬了起来。

程序生成任务也有同表支撑。ProgramBench（计入 Code）在 Kimi K3.2 Flash 报告同一张表里，K3.2 Flash 报 54.5，高于同表 DeepSeek-V4.1-Flash-1214 的 52.0 和 MiniMax-M4 的 40.0（K3.1 Pro 在其自报报告中为 31.5，因来源表与设置不同，只宜作参考，不宜直接当作同口径提升值）。全榜各模型最高分汇总中，54.5 在五十余个有成绩的模型里排第 8，但同表里的 GPT-6.2 Sol（66.0）和 Opus 5.5（65.0）仍在它之上。前端很猛、通用程序题上游，这是它代码能力的真实轮廓。

#### 2. 专业 Agent 与桌面操作爆发，APEX 与 OSWorld 双高分

如果说 WebDev 拼的是前端，K3.2 Flash 在通用 Agent 任务上交出的几组数字更有冲击力。APEX Agents（计入 General）在 Kimi 报告同表中拿到 76.2，同表高于 DeepSeek-V4.1-Flash-1214 的 74.0、Opus 5.5 的 73.5 和 GPT-6.2 Sol 的 66.6；K3.1 Pro 在其自报报告中为 67.2（不同表口径，供参考）。把全榜各模型最高分放在一起看，76.2 也已位居五十个有成绩模型的最前列（榜首为 Gemini 4 Neon 的 82.9），是相当有冲击力的尖刀分数。

桌面与办公环境操作同样不弱。OSWorld 2.1（计入综合与 General）在 Kimi 报告同表中为 82.1，高于 MiniMax-M4 的 80.0 和 GPT-6.2 Sol 同表的 77.1，也高于 K3.1 Pro 自报的 79.6，只比同表 DeepSeek-V4.1-Flash-1214 的 83.3 低 1.2 分。

最具戏剧性的对比还是 AA-Briefcase（AA Elo，计入 General）：K3.2 Flash 拿到 1747，比 K3.1 Pro 的 AA 成绩 1662 暴涨 85 分，比 K3 的 1493 高出 254 分，跻身全榜前十。它距离 GPT-6.3 Astra（Max）的 1748 只差 1 分，离 Opus 5.6 的 1757 也只有 10 分的差距。考虑到前代在这一项上落后于 GPT 系与 Claude 系，这一次追赶的幅度值得被认真记下来。

#### 3. 文档、GPQA 与部分垂直评测有亮点，非幻觉率较 K3.1 Pro 改善

在知识和垂直应用层面，K3.2 Flash 并非没有拿得出手的分数。GPQA-Diamond（研究生级科学问答，不计入月榜综合）在 Kimi 报告同表中为 93.2，高于 DeepSeek-V4.1-Flash-1214 的 92.2 和 MiniMax-M4 的 91.0，离 Opus 5.5 同表的 94.1 只差 0.9 分（同表 GPT-6.2 Sol 更高，为 96.2）。带工具图表理解的 Chartography (w/tools)（不计入综合）在 Kimi 同表中为 88.4，接近 Opus 5.5 同表的 89.0 和 GPT-6.2 Sol 的 89.2，高于 DeepSeek-V4.1-Flash-1214 的 83.6。

文档解析方面，GDP.pdf v1.1 在 Kimi 报告同表中的报分为 49.0，高于同表 GPT-6.2 Sol 的 44.8 和 Opus 5.5 的 39.4（该键在榜单中同时混收 AA 口径成绩，此处严格只用同表分数比较；不计入综合排名）。在 Kimi 自建的垂直小样本测试里也有亮点：Kimi Finance Bench-Research（内部基准，仅 4 个对比模型，不计入排名）为 61.7，高于同表 GPT-6.2 Sol 的 49.1；Physical-Engineering's Last Exam（不计入排名）为 48.8，仅比 Opus 5.5 的 49.3 低 0.5，高于 GPT-6.2 Sol 的 47.7 和 DeepSeek-V4.1-Flash-1214 的 43.7。内部基准样本小、外推性有限，但至少说明它在部分金融研究与工程物理场景里敢跟国际旗舰掰手腕。

还有一点值得肯定：它的非幻觉控制能力比前代在进步。AA-Omniscience Non-Hallucination Rate（AA，计入 General）从 K3.1 Pro 的 63 提升到 69（+6），与 Opus 5.6 的 69 持平，高于 Sonnet 5.6 的 65。

### 不足

#### 1. 硬核知识与极限推理明显掉队，多项成绩低于自家 K3.1 Pro

K3.2 Flash 在 General 上只能拿国产第 3、全球第 21，根源就在这里。AA-Omniscience Accuracy（AA 知识准确率，计入 General）只有 36 分——不仅被 Opus 5.6 的 76 和 Sonnet 5.6 的 72 远远甩开，还低于自家 K3.1 Pro 的 49（少 13 分）和 K3 的 51（少 15 分），在 144 个模型中仅排到并列第 59。一个综合国产第一的新模型，在知识准确率上倒退回不到半年前的自家旧版之下，这是它成绩单上最刺眼的一笔。

难题推理并没有把这块短板补回来。CritPT（AA）只有 36，低于 K3.1 Pro 的 39、K3 的 41 和 DeepSeek-V4.1-Flash-1214 的 42，更远低于 Opus 5.6 的 71 与 GPT-6.3 Astra 的 72。HLE-Diamond（AA）为 39，只比 K3.1 Pro 的 37 高 2 分，跟 Opus 5.6 的 76、Neon 的 71 相比差了接近一倍。FrontierPhysics（AA）更是只有 10，虽然比 K3.1 Pro 的 5 翻倍，但对照 GPT-6.3 Astra 的 35、Opus 5.6 的 34，绝对水平仍在下游。

#### 2. 终端编程与长程软件工程回落，部分内部基准被 GPT 与 Claude 拉开

K3.2 Flash 的 Code 国产第一，靠的是 WebDevArena 等强项拉动，终端和长程代码任务恰恰是它的软肋。Terminal-Bench 4.1（反作弊调整准确率）在 AA 口径下只有 59，比 K3.1 Pro AA 的 69 低了整整 10 分，也低于 GPT-6.3 Astra 的 66、Sonnet 5.6 的 63，甚至低于 Helium 的 62；在 Kimi 官方报告同表中，K3.2 为 60.6，还略低于同表 DeepSeek-V4.1-Flash-1214 的 61.1（DS 报告口径 61.1）。

长程与高难度软件工程（以下均不计入月榜综合，取自 Kimi 报告同表）差距更大。SWE-Marathon 上 K3.2 只有 48.3，大幅落后于 GPT-6.2 Sol 的 69.2 和 Opus 5.5 的 72.5，仅小幅高于 DeepSeek-V4.1-Flash-1214 的 46.7。FrontierSWE v2 为 46.2，低于 GPT-6.2 Sol 的 48.8 和 Opus 5.5 的 62.3。连在 Kimi 自家的内部基准里也是如此：Kimi SWE-Index（内部）K3.2 为 48.0，远低于同表 GPT-6.2 Sol 的 71.5 和 Opus 5.5 的 68.9；Kimi Science-Index（内部）为 53.2，在 5 个模型中排第 4，甚至略低于 DeepSeek-V4.1-Flash-1214 的 54.0，更远低于 GPT-6.2 Sol 的 69.9 和 Opus 5.5 的 79.7。敢把自家内部基准里落后十几二十分的数据放进同一张报告，是坦诚的；但这些差距本身不会因为坦诚而消失。

#### 3. 算法题面与 TextArena 不亮眼，部分计入指标只是中游水平

除了前面几项，K3.2 Flash 在几项计入排名的常规指标上也并不拔尖。FrontierCode 2.0（AA，计入 Code）只有 30 分，在 69 个模型中列并列第 23，虽然比 DeepSeek-V4.1-Flash-1214 的 28 高 2 分，但低于 MiniMax-M4 AA 的 33，更远低于 Opus 5.6 的 51 和 Sonnet 5.6 的 49。Agents' Last Exam（计入 Code）在 Kimi 同表中为 42.1，仅比同表 DeepSeek-V4.1-Flash-1214 的 41.8 高 0.3，略低于同表 Opus 5.5 的 43.4，也低于 K3.1 Pro 自报的 43.2（不同表）。BenchCAD（计入 General）在 Kimi 同表中为 42.3，虽高于同表 DeepSeek 的 35.6 和 MiniMax 的 32.1，但与 K3.1 Pro 自报的 92.7、Opus 5.6 同表的 91.4 相比，无论是口径还是分数都隔着一道沟。

竞技场上的表现同样中规中矩。TextArena 为 1461，不仅低于 K3.1 Pro 的 1480 和 K3 的 1488（出现了前代更高的情况），也低于 Helium 的 1497、Opus 5.6 的 1494、Opus 5.5 的 1503 和 GPT-6.3 Astra 的 1552，放在 101 个有该成绩的模型中处于并列第 61 位的中游偏后位置。AgentArena 为 1224，比 K3.1 Pro 的 1156 提高了 68 分、比 K3 的 1099 提高了 125 分，但在 Fable 5.2（1448）、GPT-6.3 Astra（1395）、Opus 5.5（1388）和 Opus 5.6（1367）面前仍差着一两百 Elo。最后再看排名本身：它的 Code 国产第一建立在 6 项计入指标上，而 K3.1 Pro 有 15 项计入、综合有 56 项计入（K3.2 综合为 20 项）；国产榜首的 89.2 与第二名 K3.1 Pro 的 89.0 只差 0.2 分。这个第一属于今天，但远谈不上坐稳。

## 横向对比：四款模型，四种不同的“偏科形状”

把四款模型放进同一张口径干净的速查表里（AA 为 Artificial Analysis 口径，Arena 项为对应竞技场分数；加粗表示该行四款模型中的最高分，Sonnet 5.6 的 WebDevArena 未收录以“—”表示），它们的性格差异比月榜名次更清楚：

| 基准（口径） | Opus 5.6 | Sonnet 5.6 | Gemini Helium | Kimi K3.2 Flash |
| --- | --- | --- | --- | --- |
| FrontierCode 2.0（AA） | **51** | 49 | 40 | 30 |
| Terminal-Bench 4.1（AA） | **74** | 63 | 62 | 59 |
| Terminal-Bench-Science 0.1（AA） | **80** | 71 | 62 | 38 |
| AA-Omniscience Accuracy（AA） | **76** | 72 | 56 | 36 |
| AA-Omniscience Non-Hallucination（AA，越高越好） | 69 | 65 | **82** | 69 |
| MLCR-AA 长上下文（AA） | **59** | 48 | 36 | 26 |
| AA-Briefcase Elo（AA） | **1757** | 1731 | 1751 | 1747 |
| HLE-Diamond（AA） | **76** | 66 | 65 | 39 |
| WebDevArena | **1853** | — | 1756 | 1780 |
| AgentArena | **1367** | 1344 | 1283 | 1224 |
| TextArena | 1494 | 1492 | **1497** | 1461 |

如果按任务场景粗略给出方向性参考（仍建议结合自己的真实业务复测）：追求代码攻坚、长上下文和综合上限，Opus 5.6 的数据最硬，但涉及经济价值交付物（GDPval-AA v2）和开放 Agent 交互时要留意它的回落；希望用低于旗舰的定位拿到接近的知识与医疗能力，Sonnet 5.6 在 Omni Accuracy（72）和 HealthBench（76.1）上很有吸引力，但要接受它终端任务（AA 63）和 Briefcase（1731）的保守；如果业务最怕模型“一本正经地胡说八道”，Helium 82 的非幻觉率是四者中最高的，前提是你不太依赖它去做复杂编码（FrontierCode Main 37.0）；而 Kimi K3.2 Flash 适合前端开发（WebDev 1780）和看重 APEX（76.2）、AA-Briefcase（1747）的 Agent 场景，只是硬核知识问答与长程代码（SWE-Marathon 48.3）还需要后手兜底。

## 酥悠沫评

年末这场五日四发的密集交锋，最动人的地方不是谁又把对局得分率的小数点往前推了 0.2，而是我们终于在一个高分拥挤的榜单里，看见了几种性格迥异的“聪明”。Opus 5.6 把 MLCR-AA 从 28 拉到 59、把 FrontierCode 的 AA 分数推到 51，长上下文与代码题面像突然开窍；可它在 GDPval-AA v2 上从 1866 退回 1769，又在提醒我们，再强的旗舰也有自己的知识盲区与手感起伏。Sonnet 5.6 一边把 AA-Omniscience Accuracy 从 51 补到 72，一边在 AA-Briefcase 上从 1804 退到 1731，甚至连 AA-3D v2 都能以 1259 小胜大哥的 1246——大模型的代际演进早就不是一条笔直向上的直线，更像几场同时进行、胜负交错的局部战役。Google 的 Helium 用 82 的非幻觉率和 1751 的 Briefcase 证明“克制”依然值钱，却在 37.0 的 FrontierCode Main 面前暴露攻坚的吃力；月之暗面的 K3.2 Flash 把 WebDevArena 从 1682 抬到 1780、把 Briefcase 从 1662 推到 1747，敢在官网报告里亮出 SWE-Index 48.0 对 71.5 的落差，也敢用一个 Flash 之名去碰国产双榜第一。

卢梅坡写雪梅：“梅须逊雪三分白，雪却输梅一段香。”这四款模型放在一起，恰是这句诗的注脚。非得找出一朵“处处都赢”的花，反而会错过它们各自最香的那一段：有的香在百万字上下文里不迷路，有的香在不轻易编造一句答案，有的香在把网页与组件写得漂亮又合用。

当然，榜单终究只是榜单。100.0、98.1、94.8、89.2 这些对局得分率，背后是 18 项、17 项、14 项、20 项宽窄不一的共同试卷；而那些尚未收录进 3DGameAgentBench 1.0 与 ClawProBench 的空白，也还在等真实任务去填满。四方风起，各自奔赴的山海并不相同。对用户来说，这反而是最好的时代——因为竞品们不再只挤在同一条跑道上内卷，而是把不同的长板递到了我们手上。接下来要操心的问题，或许不再是“谁排第一”，而是“我手里的这座山，究竟适合哪一位水手”。

---

数据与榜单：

- [综合榜单](https://suyoumo.github.io/llm-leaderboard/)
- [2026 年 12 月榜单](https://suyoumo.github.io/llm-leaderboard/monthly/)
- [ClawProBench 榜单](https://suyoumo.github.io/bench/)（本文未引用上述四款模型的 ClawProBench 成绩，项目中暂无对应实测。）
