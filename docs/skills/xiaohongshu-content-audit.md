[← 返回技能目录](https://github.com/YangyangVincent/Skills#ai-skills) · [下载 ZIP](https://github.com/YangyangVincent/Skills/raw/refs/heads/main/downloads/skills/xiaohongshu-content-audit-v6.zip) · [查看技能文件](https://github.com/YangyangVincent/Skills/tree/main/skills/publishing/xiaohongshu-content-audit-v6)

# 小红书内容风控专家 V6

Xiaohongshu Content Audit V6

一篇合作笔记，标题写“我用了一周”，封面却写“7 天见效”，视频里还出现了一张没有出处的排名图。把标题、封面和视频放在一起检查，更容易发现三处说法之间的差别。

这套技能结合中国广告法律和小红书蒲公英内容审核规范，检查可读取的文案、Word、PDF、图片、视频与音频。它会标出具体位置，区分**明确违规、潜在风险、待核实项**，并给出风险等级、依据和修改建议。

## 提交前准备什么

- **内容**：尽量同时提供标题、封面、正文、字幕和口播。视频可以附时间码或逐字稿。
- **背景**：告诉它发布平台、产品品类、是否有品牌合作，以及哪些说法必须保留。
- **证明材料**：涉及排名、测试结果或销量时，附出处、统计范围和日期。缺少材料时可以先列出核实清单。

## 报告示例

假设封面写着“同类销量第一”，没有附来源，可以要求它这样反馈：

| 检查项 | 示例反馈 |
| --- | --- |
| 位置 | 封面右上角，原文“同类销量第一” |
| 判断 | 待核实。暂时无法确认“同类”的范围及统计周期 |
| 需要补充 | 数据来源、统计时段、对比品类、适用渠道 |
| 建议 | 暂时撤下排名，改写为能用现有材料说明的产品特点 |

这是报告格式示意。实际判断需要结合完整语境、证据和发布时适用的规则，预审结果不代表平台一定通过。

## 复制试试

```text
用 $xiaohongshu-content-audit-v6 审核这篇小红书合作笔记。按风险从高到低列出原句、位置、依据和改法，缺证据的地方单独列出。
```

```text
用 $xiaohongshu-content-audit-v6 对照封面、字幕和口播，标出说法不一致的位置。视频能定位的请写时间码，无法读取的部分请说明。
```

```text
用 $xiaohongshu-content-audit-v6 复核修改稿。逐条说明上次的问题是否解决，只对仍有风险的句子给出替换建议。
```

## 安装

复制给支持安装技能的 Agent：

```text
请帮我安装这个 Skill：https://github.com/YangyangVincent/Skills/tree/main/skills/publishing/xiaohongshu-content-audit-v6
```

或将 [ZIP 安装包](https://github.com/YangyangVincent/Skills/raw/refs/heads/main/downloads/skills/xiaohongshu-content-audit-v6.zip) 发给 Agent，附上这句话：

```text
请帮我安装附件中的 Skill。
```

---

[返回技能目录](https://github.com/YangyangVincent/Skills#ai-skills) · [技能正文](https://github.com/YangyangVincent/Skills/blob/main/skills/publishing/xiaohongshu-content-audit-v6/SKILL.md) · [界面配置](https://github.com/YangyangVincent/Skills/blob/main/skills/publishing/xiaohongshu-content-audit-v6/agents/openai.yaml)

原创作者：羊羊Vincent、羊羊AIGC。仅供学习交流，不可商用。
