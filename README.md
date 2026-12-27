# Angst Plot Screenwriting V4

**刀子剧情编剧 · 羊羊Vincent / 羊羊AIGC**

> 小时候，父亲每次送她上车，都会敲两下车窗。三十年后，父亲坐上了去养老院的车。车刚起步，她追了两步，轻轻敲了两下车窗。

给 Agent 一句话、一段人物设定或一份旧稿，就可以用这个技能写出有铺垫、有因果的遗憾。它收录了 **16 种基础刀法和 8 种扩展刀法**，从人物最在乎的事出发，设计一次选择、一次错过，或一个到结尾才改变含义的动作。你可以指定结局，也可以要求全员平安。

## 复制给 Agent 安装

适用于支持 `SKILL.md`、能访问 GitHub 且可以在本地安装技能的 Agent。访问私有仓库时，Agent 使用的 GitHub 账号需要有读取权限。

复制下面整段发送给 Agent 即可发起安装。

```text
请帮我安装 Angst Plot Screenwriting V4。仓库是 https://github.com/YangyangVincent/YangYangVincent-skills ，分支是 main，技能目录是 angst-plot-screenwriting-v4。请使用你支持的技能安装方式，只安装这个目录，保留 agents 子目录。如果已有同名技能，先比较内容，有差异时问我是否更新。装好后检查 SKILL.md 里的名称，告诉我安装位置和调用方式。如果没有仓库读取权限，请提示我上传 ZIP 包。
```

**也可以用压缩包安装。** [下载英文版 ZIP](./angst-plot-screenwriting-v4.zip)，将文件发给 Agent，附上这句话。

```text
请把附件中的 angst-plot-screenwriting-v4 文件夹安装到你的个人技能目录，保留文件夹结构。若已存在同名技能，请先询问我是否更新。安装完成后请验证技能名称并告诉我怎样调用。
```

安装后如果技能列表没有刷新，请打开新对话再试。只支持聊天、不能读写本地文件的工具无法自动安装。

## 怎么用

调用名是 `$angst-plot-screenwriting-v4`。可以直接用下面的例子，也可以换成自己的故事。想保留的台词、人物关系和结局，写在同一条消息里就行。

### 从一句话写出短剧

```text
用 $angst-plot-screenwriting-v4 写一段 60 秒的短剧。女儿终于学会修收音机，父亲却已经听不清了。父女都健在，结尾只用一个动作，不加旁白。
```

### 改一段旧稿，保留原结局

```text
用 $angst-plot-screenwriting-v4 改写这段戏。保留最后一句话，提前埋一个日常细节，让它在结尾有另一层意思。只交付改写后的正文。

原稿：小满回到老街，发现面馆明天就要拆了。她想了很久，还是走了进去。老板抬起头问她：“还是两副碗筷？”
```

### 先比较方案，再决定怎么写

```text
用 $angst-plot-screenwriting-v4 给我三个不同的结尾。两位老朋友约好退休后一起开书店，开业那天却只来了一个人。不写死亡或意外。每个方案写清楚前面要埋的伏笔和最后一个镜头。
```

## 文件与使用范围

- [技能正文](./angst-plot-screenwriting-v4/SKILL.md) · 24 种刀法、创作方法和改稿自检
- [界面配置](./angst-plot-screenwriting-v4/agents/openai.yaml) · 显示名称、简介和默认提示词
- [独立安装包](./angst-plot-screenwriting-v4.zip) · 解压后与仓库里的技能目录一致

原创作者为羊羊Vincent、羊羊AIGC。**仅供学习交流，不可商用。**
