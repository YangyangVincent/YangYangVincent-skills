[← 返回技能目录](https://github.com/YangyangVincent/Skills#ai-skills) · [下载 ZIP](https://github.com/YangyangVincent/Skills/raw/refs/heads/main/downloads/skills/video-prompt-director-v8.zip) · [查看技能文件](https://github.com/YangyangVincent/Skills/tree/main/skills/video/video-prompt-director-v8)

# 视频提示词导演 V8

Video Prompt Director V8

一张雨夜车站的照片，想让画面动起来。只写“女孩回头”，镜头可能一开始就把脸拍全了。把顺序写清楚，观众会先听见车铃，再看见她停步，最后才看到她回头。

这套技能把画面和故事拆成**可以直接交给视频生成工具的中文提示词**。它会根据动作量建议 3–60 秒的时长，并用三段时间轴安排人物动作、运镜、音效、台词和全程约束。交付的是提示词，生成视频需要另用视频工具。

## 选一种起点

| 手里的素材 | 可以告诉它什么 | 会拿到什么 |
| --- | --- | --- |
| 一张参考图 | 哪个主体动、哪些细节要保持 | 从当前构图出发的连续动作 |
| 首帧和尾帧 | 标明先后，说明中间能否转场 | 从起点自然过渡到指定终点的镜头 |
| 文字剧情或多幅分镜 | 镜头顺序、节奏和时长 | 每个镜头各自的提示词和时间分配 |

## 看一眼效果

以雨夜车站为例，8 秒镜头可以这样安排：

- **0–2 秒**：固定中景，女孩背对镜头等车，雨点打在伞面上。
- **2–5 秒**：画外响起两声车铃，她停下脚步，握紧伞柄。镜头从背后缓慢推近。
- **5–8 秒**：她向右回头，镜头停在侧脸。保留雨声，不加台词，伞的颜色和衣着保持一致。

## 复制试试

```text
用 $video-prompt-director-v8 根据这张参考图写 8 秒提示词。先听见车铃，再让女孩回头。全程一镜到底，不加旁白。
```

```text
用 $video-prompt-director-v8 连接两张图。第一张是合上的信，第二张是展开的信。只让手和信纸动，固定俯拍，最后停在尾帧。
```

```text
用 $video-prompt-director-v8 把“推开店门、取下旧招牌、关灯离开”拆成三个镜头，逐镜给提示词和建议时长。
```

## 安装

复制给支持安装技能的 Agent：

```text
请帮我安装这个 Skill：https://github.com/YangyangVincent/Skills/tree/main/skills/video/video-prompt-director-v8
```

或将 [ZIP 安装包](https://github.com/YangyangVincent/Skills/raw/refs/heads/main/downloads/skills/video-prompt-director-v8.zip) 发给 Agent，附上这句话：

```text
请帮我安装附件中的 Skill。
```

---

[返回技能目录](https://github.com/YangyangVincent/Skills#ai-skills) · [技能正文](https://github.com/YangyangVincent/Skills/blob/main/skills/video/video-prompt-director-v8/SKILL.md) · [界面配置](https://github.com/YangyangVincent/Skills/blob/main/skills/video/video-prompt-director-v8/agents/openai.yaml)

原创作者：羊羊Vincent、羊羊AIGC。仅供学习交流，不可商用。
