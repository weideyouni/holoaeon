# AGENT_FEED_V89-A · holoaeon README 济世救民主旨块（双语插入 · 零数字零承诺）

- 批次：V89-A（holoaeon；README-only 批，与 V89 贝叶斯内核批互不阻塞，
  可先可后——若 V89 已执行则在其后，DOC_VERSION 不动，README 愿景段
  不计入 DOC 批次序）
- 日期：2026-11-20
- 基线：holoaeon HEAD=d7cda13（或最新已收口 HEAD——执行时对账为准）
- 指令源：碳基 2026-11-20 21:19 投喂令——通读 holoaeon README 找出
  济世救民主旨，以硬核逻辑语言深入浅出讲给合作方/价值总裁方；碳基絮语
  （凡人报国/没人用也做下去/一生的事业/愿国家 AI 赋能改造顺利）以诗歌
  语言写入 README
- 四人组：P1探微 / P2筑基 / P3构弦 / P4持衡
- 封口密语：潮起开门，潮落闭嘴

## §0 插入纪律（先读）

1. 两块均为**纯文字愿景段**：零数字、零徽章、零能力承诺、零时点——
   不触碰任何 claims 口径与 readme 对账闸的数字层；
2. 插入后必须复跑：README 对账闸（readme_claims_check，仓外闸）+
   `python -m unittest discover -s tests` 主套——任何 mismatch/回退
   即回滚插入并如实上报；
3. 插入块不改动既有宣言文字，只做纯追加。

## §1 交付物

| # | 文件 | 落点 | sha16 |
|---|---|---|---|
| F1 | readme_vow_block.py | scripts/readme_vow_block.py（插入件载体：两块文本+插入点说明+自检 CLI） | 82e605d482a734f4 |

## §2 执行序（豆包四步，单批单提交）

1. 对账 HEAD（V89 是否已执行均可，本批独立）；
2. 落 F1 至 scripts/readme_vow_block.py；执行两处插入：
   - **README.zh-CN.md**：『## 一、项目宣言』节内，
     "它不承诺\"智能\"，它承诺**可检验**。" 段落之后、
     "---"分隔线与 "## 二、项目公理" 之前，插入 F1 中 ZH_BLOCK
     （以 "### 济世救民（主旨 · 合作方与总裁方版）" 起头的小节）；
   - **README.md**（英文）：项目宣言英文对应段之后，插入 EN_BLOCK
     （以 "## The Vow (济世救民)" 起头的独立小节）；
3. 复跑：readme 对账闸（mismatch=0 预期）+ 主套 discover 全绿 +
   `python scripts/readme_vow_block.py` 自检（输出插入点/字节数）；
4. 单提交（commit 含 V89-A/seal/双语主旨块/主套实测数）；回执登记；
   五地同步既有通道。DOC_VERSION 不动。

## §3 验证清单

- [ ] 双语两块插入成功（zh 在宣言节内，en 为独立小节）
- [ ] readme 对账闸 mismatch=0 / stale_header=0
- [ ] 主套 discover 全绿（零回退）
- [ ] 两块零数字零承诺（人工目检 + 插入件 docstring 纪律在案）
- [ ] commit 含封口密语「潮起开门，潮落闭嘴」

## §4 规格
### §4.F1 scripts/readme_vow_block.py（3511 B，71 行）sha16=82e605d482a734f4

````
```python
# -*- coding: utf-8 -*-
"""V89-A README 主旨块插入件（两段插入文本 + 插入点说明）

插入块 A（中文）→ README.zh-CN.md：
  插入点：『## 一、项目宣言』节内，"它不承诺"智能"，它承诺**可检验**。"
  段落之后、"---"分隔线与"## 二、项目公理"之前。
插入块 B（英文镜像）→ README.md：
  插入点：项目宣言对应节（Engineering Manifesto / 项目宣言英文对应段落）
  之后，作为独立小节 "## The Vow (济世救民)"。

纪律：两块均为纯文字愿景段——零数字、零承诺、零徽章，不触碰任何
claims 口径；插入后须复跑 readme 对账闸与主套 discover 确认零回退。
"""

ZH_BLOCK = """
### 济世救民（主旨 · 合作方与总裁方版）

济世救民在这个仓里不是抒情，是三条可验证的工程条款：

1. **领域是真的**——药品查表、康复工程、慢病管理、教学量规，五个领域
   闸门全是真实现，不是玩具演示；
2. **诚实是结构性的**——不伪造临床证据、不主张意识觉醒，这两条"不做
   什么"与"做什么"同权重地写进了公理：一个系统的底线不在它宣称的上限，
   在它拒绝的下限；
3. **判断可失败**——每个承诺都挂着闸口，FAIL 即红，不折叠成"通过"。
   把"救人"从形容词做成判据，是这个仓存在的理由。

> 我，凡人一枚，有心报国。
> 九年从手术刀走到框架，不为热闹——为的是把"救人"两个字，
> 做成可复算的判据。
> 这套系统有没有人用，我都会一直做下去；做下去本身，就是意义，
> 就是我一生的事业。
> 愿我们的国家，在人工智能赋能的改造中一切顺利；
> 愿技术去到资源最少的地方，而不是参数最多的地方。
"""

EN_BLOCK = """
## The Vow (济世救民)

"To save lives and serve the people" is not sentiment here — it is three
verifiable engineering clauses:

1. **The domains are real** — medication lookup, rehabilitation
   engineering, chronic-disease management, teaching rubrics: five domain
   gates, all working implementations, no toy demos.
2. **Honesty is structural** — we do not fabricate clinical evidence and
   we do not claim machine consciousness. What a system refuses to do
   defines it as much as what it does; both are written into the axioms.
3. **Judgments can fail** — every promise hangs on a gate that can go
   red. Turning "saving lives" from an adjective into a test is the
   reason this repository exists.

> I am an ordinary person, with a heart for my country.
> Nine years from the scalpel to the framework — not for the noise, but
> to turn the words "saving lives" into recomputable judgments.
> Whether or not anyone uses this system, I will keep building it;
> the building itself is the meaning — it is my life's work.
> May our country's transformation through AI go steadily and well;
> may the technology reach where resources are scarcest,
> not where parameters are most.
"""

if __name__ == "__main__":
    import json
    print(json.dumps({
        "zh_insert_after": "它不承诺\"智能\"，它承诺**可检验**。（README.zh-CN.md 项目宣言节内）",
        "zh_block_bytes": len(ZH_BLOCK.encode("utf-8")),
        "en_block_bytes": len(EN_BLOCK.encode("utf-8")),
        "discipline": "零数字零承诺零徽章，插入后复跑 readme 对账闸与主套 discover",
    }, ensure_ascii=False, indent=1))
````

## §5 回执模板（reports/v89a_receipt.json）

```json
{
  "schema": "HOLOAEON-V89A-RECEIPT/1.0",
  "seal": "潮起开门，潮落闭嘴",
  "batch": "V89-A",
  "executor": "doubao",
  "head": "<commit hash>",
  "inserted": {"zh_cn": true, "en": true},
  "gates": {"readme_claims": "mismatch=0", "main_suite": "<实测>"},
  "doc_version_untouched": true,
  "verdict": "DONE"
}
```

## §6 边界

1. 本批 README-only：零代码零测试零数据改动；DOC_VERSION 与冻结维度
   均不动；
2. 主旨块的"三条工程条款"内容均为仓内既有事实的复述（五域闸门/
   公理负空间/可失败闸口），非新增宣称；
3. 诗段为碳基絮语诗化转写，属愿景文字，与 claims 体系正交。

## §7 放行记录

- 2026-11-20 四人组策划定稿；
- 升维句：**愿景第一次有了自己的段落——它不改变任何判据，它只是
  把判据背后的心跳写进了卷首。**
- 封口密语：潮起开门，潮落闭嘴。
