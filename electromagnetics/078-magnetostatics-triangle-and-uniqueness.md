---
course: 電磁學（二）（中興大學物理系）
episode: 78
lecture: 電磁學（二）10-2 靜磁學的鐵三角關係式
date: 2021-05-07（YouTube 上傳日）
video: https://youtu.be/lGtfPvG2JVE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.1 Example 5.11 結尾（pp. 246–247，Eqs. 5.68–5.70）、§5.4.2 Fig. 5.48（p. 250）、Prob. 5.52（p. 261）、Prob. 5.56（p. 262）（PDF pp. 265–266, 269, 280–281）
---

# 第 78 集 · 電磁學（二）10-2：靜磁學的鐵三角關係式——例題十一收尾（旋轉帶電球殼的 A 與 B）、J–B–A 鐵三角六條路、方向關係、靜磁唯一性定理 [▶ 影片](https://youtu.be/lGtfPvG2JVE)

← 上一集：[077（靜磁學的例題十一）](077-magnetostatics-example-11.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[079（界面上的連接條件）](079-magnetostatic-boundary-conditions.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 78 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（53:40，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「$\left|r - R\right|$」→ R-R的絕對值、「外」→ Y／万（「$\vec{A}_{\text{外}}$」→ Y Name）、「$\sin\psi$」→ Sign of C、「原點」→ 圆点、「球心」→ 球星／圆星、「場點」→ 长点、「草寫的 $\mathscr{r}$」→ 槽写的R／草写的R上量（$\mathscr{r}$ 向量）、「這麼寫」→ 这么晚、「旋度」→ 旋渡／全度、「偏導」→ 偏倒、「向量」→ 向量长（「不是向量場」）、「常數」→ 长数、「均勻分佈著靜電荷」→ 均匀分布着静电荷（正確）、「穩恆電流」→ 温恒电流／吻合／滚恒电流、「專心聽講」→ 专心听长、「服老」→ 扶老、「領情」→ 领听、「長生不老」→ 长生过老、「各位仔細想想看」→ 您仔细瞎让开、「不同時期有不同時期的美」→ 普通的时期有普通时期的妹（見 §2）、「黑板」→ 面板、「算符」→ 算幅、「梯度」→ 梯住、「源」→ 圆／元、「場」→ 厂／廠、「靜磁學」→ 进词学／禁词学／禁辞学、「靜磁場」→ 近磁场／禁词场、「磁向量位」→ 磁像量式／词向量式／词向量识／词向量是、「磁偶極」→ 磁藕基／词欧极、「鐵二角」→ 铁二兆、「例題十一」→ 第题11、「畢奧—沙伐定律」→ BioSava／Biosava／Diosava／丢沙发／Bio-Sava、「期中考」→ 其中考、「Helmholtz 定理」→ Helm Post／Helm Posting／helm host／Helm Hose／Helmhost、「小抄」→ 小超、「抵消」→ 烧掉、「自洽」→ 自洽／互恰、「叉積」→ 上量机、「右手定則」（正確）、「螺線管」→ 螺旋管、「圓形」→ 正面形、「線性疊加原理」→ 线性叠加原则、「唯一性定理」→ 唯一性定义／唯一静定理、「靜磁場」→ 禁词是、「恆等式」→ 横等式／很等的事、「反證法」→ 反正法、「兩組解」→ 梁祖简。`11:22–13:11`、`18:56–19:26`、`41:00` 句末、`41:45–43:15`、`45:17` 句末、`46:09–47:09`、`49:06–51:06` 前後為擦黑板、休息空檔的 whisper 靜音幻覺字幕（「中文字幕志愿者」「明镜需要您的支持」「菜籠文明」等），正文略過。

> 本集三段。**一、例題十一收尾**（Griffiths Ex. 5.11）：處理 $\left|r - R\right|$ 後積分完成；在特殊座標下 $\vec{A}$ 帶有 $-r\omega\sin\psi\,\vec{e}_y = \vec{\omega}\times\vec{r}$ 的因子，於是寫成與座標軸方向無關的 $\vec{A}_{\text{內}} = \frac{\mu_0 R\sigma}{3}\left(\vec{\omega}\times\vec{r}\right)$、$\vec{A}_{\text{外}} = \frac{\mu_0 R^4\sigma}{3r^3}\left(\vec{\omega}\times\vec{r}\right)$；原點不在球心時，用空間平移不變把 $\vec{r}$ 換成 $\mathscr{\vec{r}}$（場點相對球心）。取旋度：球殼內 $\vec{B} = \frac{2}{3}\mu_0\sigma R\vec{\omega}$ **均勻**（第六章會用到）；球殼外的 $\vec{B}$ 和磁偶極的場很像。**二、鐵三角**：源 $\vec{J}$、場 $\vec{B}$ 本來只有「鐵二角」，為了複雜問題引入輔助場 $\vec{A}$ 才成鐵三角；六條路中最罕見的「$\vec{B} \to \vec{A}$」由 Helmholtz 定理補上：$\vec{A} = \frac{1}{4\pi}\int\frac{\vec{B}\left(\vec{r}\,'\right)\times\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3r'$。很多關係式背後都有 Helmholtz 定理，公式不可盲目亂套。方向上：$\vec{J}$–$\vec{B}$、$\vec{B}$–$\vec{A}$ 用右手定則（配合線性疊加原理）；$\vec{A}$ 與 $\vec{J}$「大體一致」。**三、靜磁唯一性定理**（Griffiths Prob. 5.56）：給定 $\Omega$ 內的 $\vec{J}$（須 $\nabla\cdot\vec{J} = 0$），邊界上給定 $\vec{B}$ 或 $\vec{A}$，則定解唯一；用反證法，本集講到設好差值場，第 079 集證完。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題十一收尾：旋轉帶電球殼的 A](#1-例題十一收尾旋轉帶電球殼的-a)
- [2. 球殼內外的 B](#2-球殼內外的-b)
- [3. 靜磁學的鐵三角](#3-靜磁學的鐵三角)
  - [3.1 從鐵二角到鐵三角](#31-從鐵二角到鐵三角)
  - [3.2 五條已知的路](#32-五條已知的路)
  - [3.3 第六條路：從 B 走回 A](#33-第六條路從-b-走回-a)
  - [3.4 小心 Helmholtz 定理；兩個習題](#34-小心-helmholtz-定理兩個習題)
- [4. 三者的方向關係](#4-三者的方向關係)
- [5. 靜磁學唯一性定理（前半）](#5-靜磁學唯一性定理前半)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題十一：$\vec{A}$ 的座標無關形式 | [▶ 00:00](https://youtu.be/lGtfPvG2JVE?t=0) | Ex. 5.11 Eqs. (5.68)–(5.69)（p. 246） |
| 球殼內外的 $\vec{B}$ | [▶ 05:44](https://youtu.be/lGtfPvG2JVE?t=344) | Eq. (5.70)（p. 247） |
| 靜磁學鐵三角 | [▶ 19:56](https://youtu.be/lGtfPvG2JVE?t=1196) | Fig. 5.48（p. 250）、Prob. 5.52（p. 261） |
| 方向關係 | [▶ 33:32](https://youtu.be/lGtfPvG2JVE?t=2012) | — |
| 唯一性定理 | [▶ 43:45](https://youtu.be/lGtfPvG2JVE?t=2625) | Prob. 5.56（p. 262） |

---

## 1. 例題十一收尾：旋轉帶電球殼的 A

[▶ 00:00](https://youtu.be/lGtfPvG2JVE?t=0)

接第 077 集：半徑 $R$ 的正圓球殼均勻分佈面電荷密度 $\sigma$，繞某一對稱軸以角速度向量 $\vec{\omega}$ 等角速度轉動。特殊座標：原點在球心，$z$ 軸指向場點，$x$ 軸選得使 $\vec{\omega}$ 在 $xz$ 平面（$\vec{\omega}$ 與 $z$ 軸夾角 $\psi$）。

**處理絕對值**（[▶ 00:00](https://youtu.be/lGtfPvG2JVE?t=0)、[▶ 00:30](https://youtu.be/lGtfPvG2JVE?t=30)）：
- 外（$r > R$）：$\left|r - R\right| = r - R$，整理後兩項消掉、一項存活。
- 內（$r < R$）：$\left|r - R\right|$ 要寫成 $R - r$，「處理起來要小心」，同樣兩項消掉、一項存活。

【Q&A】老師感謝學生上節課提醒補上 $\sin\psi$：「我如果忘掉這個 $\sin\psi$，我就完蛋。」（[▶ 01:02](https://youtu.be/lGtfPvG2JVE?t=62)）

【課本補充】Griffiths p. 246：積分在 $r < R$ 時化為 $\frac{2r}{3R^2}$，$r > R$ 時化為 $\frac{2R}{3r^2}$。

**不依賴座標軸方向**（[▶ 01:35](https://youtu.be/lGtfPvG2JVE?t=95)–[▶ 04:08](https://youtu.be/lGtfPvG2JVE?t=248)）：上面的結果是在「非常特殊」的座標下得到的（原點和方向都特殊）。我們希望結果盡量不依賴座標軸的特殊選取。先讓原點仍在球心、方向任意：在特殊座標下 $\vec{r} = r\vec{e}_z$，$\vec{\omega} = \omega\left(\sin\psi, 0, \cos\psi\right)$。仔細看：內、外的式子都帶有 $-r\omega\sin\psi\,\vec{e}_y$ 這個因子（外的式子老師「故意」在分子補一個 $r$、分母變成 $r^3$），而

$$
\vec{\omega}\times\vec{r} = \omega r\left(\sin\psi, 0, \cos\psi\right)\times\left(0, 0, 1\right) = -r\omega\sin\psi\,\vec{e}_y
$$

所以座標軸方向任意（原點仍在球心）時：

$$
\vec{A}\left(\vec{r}\right) = \begin{cases}\dfrac{\mu_0 R\sigma}{3}\left(\vec{\omega}\times\vec{r}\right), & r < R\\[2mm] \dfrac{\mu_0 R^4\sigma}{3r^3}\left(\vec{\omega}\times\vec{r}\right), & r > R\end{cases}
$$

**原點不在球心**（[▶ 04:08](https://youtu.be/lGtfPvG2JVE?t=248)–[▶ 05:44](https://youtu.be/lGtfPvG2JVE?t=344)）：根據空間平移不變性，把 $\vec{r}$ 改成草寫的 $\mathscr{\vec{r}} \equiv \vec{r} - \vec{r}_{\text{球心}}$（場點相對球心的位置向量），$r$ 改成 $\left|\mathscr{\vec{r}}\right|$。之後還是回到原點在球心，計算比較方便。

【課本補充】Griffiths Eq. (5.68) 相同；Eq. (5.69) 再轉回 $\vec{\omega}$ 沿 $z$ 軸的「自然」座標：$\vec{A}_{\text{內}} = \frac{\mu_0 R\omega\sigma}{3}r\sin\theta\,\vec{e}_\phi$，$\vec{A}_{\text{外}} = \frac{\mu_0 R^4\omega\sigma}{3}\frac{\sin\theta}{r^2}\vec{e}_\phi$。

---

## 2. 球殼內外的 B

[▶ 05:44](https://youtu.be/lGtfPvG2JVE?t=344)

**球殼內**（[▶ 05:44](https://youtu.be/lGtfPvG2JVE?t=344)–[▶ 08:15](https://youtu.be/lGtfPvG2JVE?t=495)）：直接取旋度，$\vec{B}_{\text{內}} = \nabla\times\vec{A}_{\text{內}}$。旋度是對場點座標取偏導，前面的常數不管。$\nabla\times\left(\vec{\omega}\times\vec{r}\right)$ 展開成四項：

$$
\nabla\times\left(\vec{\omega}\times\vec{r}\right) = \vec{\omega}\left(\nabla\cdot\vec{r}\right) - \vec{r}\left(\nabla\cdot\vec{\omega}\right) + \left(\vec{r}\cdot\nabla\right)\vec{\omega} - \left(\vec{\omega}\cdot\nabla\right)\vec{r}
$$

- 注意 $\vec{\omega}$ 是**向量，不是向量場**，不是 $x, y, z$ 的函數，所以 $\nabla\cdot\vec{\omega} = 0$、$\left(\vec{r}\cdot\nabla\right)\vec{\omega} = \vec{0}$，這兩項「再見了」。
- $\nabla\cdot\vec{r} = 3$；$\left(\vec{\omega}\cdot\nabla\right)\vec{r} = \vec{\omega}$。所以 $3\vec{\omega} - \vec{\omega} = 2\vec{\omega}$。

$$
\vec{B}_{\text{內}} = \frac{2}{3}\mu_0\sigma R\,\vec{\omega}
$$

> 均勻帶電正圓球殼繞對稱軸等角速度轉動，轉出的穩恆面電流在球殼內任何一點產生的靜磁場是**均勻的**。「這件事情接下來第六章會用到。」

【Q&A】學生指出板書少寫了一個 $\vec{\omega}$。老師：「非常好，有專心聽講。再一次證明我真的老了。」（[▶ 08:15](https://youtu.be/lGtfPvG2JVE?t=495)–[▶ 10:52](https://youtu.be/lGtfPvG2JVE?t=652)）

【口頭】「人要服老」：老師大學時，美國總統福特的夫人超過六十歲還去拉皮，美國民眾好像不太領情。當時有位老師評論：明明是六十幾歲的人，人要服老，歲月不饒人。「這是熱力學第二定律，我沒有跟你們開玩笑」——任何生命體為什麼會衰老、沒有長生不老，是非常深刻的問題。那位老師（好像是江蘇人）還說了一句讓他終身難忘的話：女人在不同的時期有不同時期的美。（[▶ 09:15](https://youtu.be/lGtfPvG2JVE?t=555)–[▶ 10:52](https://youtu.be/lGtfPvG2JVE?t=652)；最後一句字幕為「普通的时期有普通时期的妹」，依上下文推斷）

**球殼外**（[▶ 13:41](https://youtu.be/lGtfPvG2JVE?t=821)–[▶ 16:01](https://youtu.be/lGtfPvG2JVE?t=961)）：現在旋度稍微複雜，多了一個 $\frac{1}{r^3}$ 的因子。看成向量場 $\vec{\omega}\times\vec{r}$ 乘上純量場 $\frac{1}{r^3}$，套公式：

$$
\nabla\times\left(f\vec{V}\right) = f\left(\nabla\times\vec{V}\right) + \left(\nabla f\right)\times\vec{V}
$$

第一項剛才算過（$2\vec{\omega}$）。第二項的 $\nabla\frac{1}{r^3}$ 是取梯度，可以套三維球座標的梯度公式，「如果不信邪」也可以規規矩矩在直角座標算；算出來分子多一個 $3$、負號搬成正號、分母變成 5 次方。

> 以下**不是逐字稿內容**，是依上面的步驟推論的整理（字幕沒有念出最後結果）：$\nabla\frac{1}{r^3} = -\frac{3\vec{r}}{r^5}$，$-\frac{3\vec{r}}{r^5}\times\left(\vec{\omega}\times\vec{r}\right) = -\frac{3}{r^5}\left[r^2\vec{\omega} - \left(\vec{\omega}\cdot\vec{r}\right)\vec{r}\right]$。合起來
> $$
> \vec{B}_{\text{外}} = \frac{\mu_0 R^4\sigma}{3}\left[\frac{2\vec{\omega}}{r^3} - \frac{3\vec{\omega}}{r^3} + \frac{3\left(\vec{\omega}\cdot\vec{r}\right)\vec{r}}{r^5}\right] = \frac{\mu_0 R^4\sigma}{3r^3}\left[3\left(\vec{\omega}\cdot\vec{e}_r\right)\vec{e}_r - \vec{\omega}\right]
> $$
> 正是磁偶極矩 $\vec{m} = \frac{4\pi}{3}\sigma R^4\vec{\omega}$ 的理想磁偶極場形式 $\frac{\mu_0}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right]$（Griffiths Eq. 5.89）。

這個結果座標軸方向任意、原點仍在球心；一樣可用空間平移不變改成原點不在球心的最一般情況（[▶ 16:01](https://youtu.be/lGtfPvG2JVE?t=961)）。

**口頭習題：自洽性檢驗**（[▶ 16:32](https://youtu.be/lGtfPvG2JVE?t=992)、[▶ 17:03](https://youtu.be/lGtfPvG2JVE?t=1023)）：一開始套的 $\vec{A} = \frac{\mu_0}{4\pi}\int\frac{\vec{K}}{\mathscr{r}}da'$ 是散度為零的公式，算出來的結果照道理也要散度為零。請回去用原點在球心、方向任意的那個式子，檢驗 $\nabla\cdot\vec{A}_{\text{外}}$、$\nabla\cdot\vec{A}_{\text{內}}$ 是不是真的等於 0。

【Q&A】學生問：外面的 $\vec{B}$ 和磁偶極產生的磁場非常相似，為什麼？老師：轉起來以後，對距離球心很遠的觀察者來講，它的行為像一個磁偶極，而且越來越近似於理想磁偶極。接下來會講磁向量位的多極展開，再到第六章，這個問題會越來越清楚。「你這個問題問得很好，不過提早了兩三步。」（[▶ 17:03](https://youtu.be/lGtfPvG2JVE?t=1023)–[▶ 18:26](https://youtu.be/lGtfPvG2JVE?t=1106)）

---

## 3. 靜磁學的鐵三角

[▶ 19:56](https://youtu.be/lGtfPvG2JVE?t=1196)

### 3.1 從鐵二角到鐵三角

[▶ 19:56](https://youtu.be/lGtfPvG2JVE?t=1196)

靜電學有鐵三角關係，靜磁學當然也有。本來其實只是「鐵二角」：無非是**源**和**場**的關係——源是穩恆電流，產生場（靜磁場），場再回過頭去對源產生磁力影響。

為什麼變成鐵三角？對比較複雜的靜磁學問題（「比起靜電學問題頭痛多了吧」），我們發現**先計算磁向量位比較好**。引入**輔助場** $\vec{A}$ 作為輔助比較有力，所以多了一角（[▶ 20:29](https://youtu.be/lGtfPvG2JVE?t=1229)–[▶ 21:30](https://youtu.be/lGtfPvG2JVE?t=1290)）。

【口頭】**挑戰**：例題十一的旋轉球殼，請直接用畢奧—沙伐定律計算轉出的面電流在空間中**任何一點**（不是中軸線上的點）產生的靜磁場。（[▶ 20:59](https://youtu.be/lGtfPvG2JVE?t=1259)）

### 3.2 五條已知的路

[▶ 22:06](https://youtu.be/lGtfPvG2JVE?t=1326)

| 路 | 關係式 | 備註 |
|---|---|---|
| $\vec{J} \to \vec{B}$ | $\vec{B} = \dfrac{\mu_0}{4\pi}\displaystyle\int\frac{\vec{J}\left(\vec{r}\,'\right)\times\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3r'$ | 畢奧—沙伐定律 |
| $\vec{B} \to \vec{J}$ | $\vec{J} = \dfrac{1}{\mu_0}\nabla\times\vec{B}$ | 「這次期中考的一個小題」 |
| $\vec{J} \to \vec{A}$ | $\vec{A} = \dfrac{\mu_0}{4\pi}\displaystyle\int\frac{\vec{J}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'$ | 得到的是**散度為零**的 $\vec{A}$ |
| $\vec{A} \to \vec{J}$ | $\vec{J} = -\dfrac{1}{\mu_0}\nabla^2\vec{A}$ | 對散度為零的 $\vec{A}$ |
| $\vec{A} \to \vec{B}$ | $\vec{B} = \nabla\times\vec{A}$ | 引入 $\vec{A}$ 唯一的主要目的 |

（[▶ 22:06](https://youtu.be/lGtfPvG2JVE?t=1326)–[▶ 26:21](https://youtu.be/lGtfPvG2JVE?t=1581)）

- 再次強調：任意的磁場都散度為零，時變磁場也不例外，因為自然界沒有磁荷（磁單極）。靜磁場當然也是。但時變情況下 $\vec{J}$ 不一定是穩恆電流；現在講靜磁學，要的是穩恆電流（[▶ 23:15](https://youtu.be/lGtfPvG2JVE?t=1395)）。
- $\vec{A} \to \vec{J}$：靜磁學理論基礎的第四種說法 $\nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A} = \mu_0\vec{J}$，$\vec{A}$ 散度為零時左邊少掉一項，方程式簡化。代入後取拉普拉斯算符作用，再除以 $-\mu_0$ 就得到 $\vec{J}$（[▶ 25:09](https://youtu.be/lGtfPvG2JVE?t=1509)）。
- $\vec{A}$ 唯一重要的任務是旋度要對；散度等不等於零理論上無關緊要，「只不過今天應該見識到了，在技術層面上好像比較重要」，散度為零的 $\vec{A}$ 數學式子相對最簡單（[▶ 25:40](https://youtu.be/lGtfPvG2JVE?t=1540)、[▶ 26:21](https://youtu.be/lGtfPvG2JVE?t=1581)）。

### 3.3 第六條路：從 B 走回 A

[▶ 26:51](https://youtu.be/lGtfPvG2JVE?t=1611)

「不要一天到晚湊答案」，來一個漂亮一點的式子：套 **Helmholtz 定理**（[▶ 26:51](https://youtu.be/lGtfPvG2JVE?t=1611)–[▶ 30:54](https://youtu.be/lGtfPvG2JVE?t=1854)）。

**Step 1**：若 Helmholtz 定理可以用，向量場 $\vec{A}$ 可寫成

$$
\vec{A}\left(\vec{r}\right) = -\nabla\left[\frac{1}{4\pi}\int\frac{\nabla'\cdot\vec{A}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'\right] + \nabla\times\left[\frac{1}{4\pi}\int\frac{\nabla'\times\vec{A}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'\right]
$$

**Step 2**：我們要的是散度為零的 $\vec{A}$，第一項為 0；第二項裡 $\nabla'\times\vec{A}\left(\vec{r}\,'\right) = \vec{B}\left(\vec{r}\,'\right)$：

$$
\vec{A}\left(\vec{r}\right) = \frac{1}{4\pi}\nabla\times\int\frac{\vec{B}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'
$$

「這個式子非常罕見，一般很少用，但是存在。」

**Step 3**：旋度算符可以拿進積分裡（它作用在場點座標上）。$\vec{B}\left(\vec{r}\,'\right)$ 不是場點的函數：

$$
\nabla\times\frac{\vec{B}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|} = \nabla\frac{1}{\left|\vec{r} - \vec{r}\,'\right|}\times\vec{B}\left(\vec{r}\,'\right) = -\frac{\vec{r} - \vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|^3}\times\vec{B}\left(\vec{r}\,'\right)
$$

（老師查了一下小抄：叉積對調有一個負號，取梯度又一個負號，「負負得正，那個符號就抵消掉了」。）

$$
\boxed{\vec{A}\left(\vec{r}\right) = \frac{1}{4\pi}\int\frac{\vec{B}\left(\vec{r}\,'\right)\times\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3r'}
$$

補齊這個式子，靜磁學的鐵三角就完整了：每兩個之間怎麼走過去、怎麼走回來都知道，一共六個關係式。

【課本補充】Griffiths p. 250 說 Fig. 5.48 有一條「缺失的連結」（用 $\vec{B}$ 表示 $\vec{A}$），「你不太可能需要這種公式」，見 Prob. 5.52–5.53。Prob. 5.52(a) 的思路正是第 076 集例題十的對照：$\left(\nabla\cdot\vec{A} = 0, \nabla\times\vec{A} = \vec{B}\right)$ 和 $\left(\nabla\cdot\vec{B} = 0, \nabla\times\vec{B} = \mu_0\vec{J}\right)$ 形式一樣，所以 $\vec{A}$ 對 $\vec{B}$ 的關係就像 $\vec{B}$ 對 $\mu_0\vec{J}$ 的畢奧—沙伐定律——把上表第一列的 $\mu_0\vec{J}$ 換成 $\vec{B}$，正好得到上面的方框式。

### 3.4 小心 Helmholtz 定理；兩個習題

[▶ 30:54](https://youtu.be/lGtfPvG2JVE?t=1854)

- 六個關係式中，**很多背後都有 Helmholtz 定理**，例如 $\vec{J} \to \vec{A}$ 的積分式、剛才的 $\vec{B} \to \vec{A}$（直接套用 $\vec{A}$ 作為向量場滿足的 Helmholtz 定理）。**Helmholtz 定理不成立的話，這些式子不能用**（例如第 076 集無限長螺線管）。「公式不可以盲目亂套。」（[▶ 31:26](https://youtu.be/lGtfPvG2JVE?t=1886)、[▶ 31:58](https://youtu.be/lGtfPvG2JVE?t=1918)）
- **習題一**（[▶ 32:28](https://youtu.be/lGtfPvG2JVE?t=1948)、[▶ 32:59](https://youtu.be/lGtfPvG2JVE?t=1979)）：對散度為零、Helmholtz 定理可用的 $\vec{A}$，它既有 $\vec{A} = \frac{\mu_0}{4\pi}\int\frac{\vec{J}}{\mathscr{r}}$，又有 $\vec{A} = \frac{1}{4\pi}\int\frac{\vec{B}\times\mathscr{\vec{r}}}{\mathscr{r}^3}$。這兩個式子應該**自洽**，不能互相打架。請從其中一個「弄一弄」變成另一個。
- **習題二**（§2）：檢驗例題十一的 $\vec{A}$ 散度為零。

---

## 4. 三者的方向關係

[▶ 33:32](https://youtu.be/lGtfPvG2JVE?t=2012)

只看方向、不管強度，粗略看一下源 $\vec{J}$、場 $\vec{B}$、輔助場 $\vec{A}$ 的方向關係。$\vec{J}$ 與 $\vec{B}$、$\vec{A}$ 與 $\vec{B}$ 的關係都牽涉到取旋度或取叉積，所以逃不了用**右手定則**（[▶ 33:32](https://youtu.be/lGtfPvG2JVE?t=2012)、[▶ 34:07](https://youtu.be/lGtfPvG2JVE?t=2047)）。

**$\vec{J}$ 與 $\vec{B}$**（[▶ 35:10](https://youtu.be/lGtfPvG2JVE?t=2110)）：一共講了 11 個例題，第一個最明顯——無限長直導線通穩恆電流：大拇指是電流方向，四根手指頭彎的方向就是靜磁場方向。

**$\vec{B}$ 與 $\vec{A}$**（[▶ 35:44](https://youtu.be/lGtfPvG2JVE?t=2144)–[▶ 36:51](https://youtu.be/lGtfPvG2JVE?t=2211)）：再玩數學形式的對照——$\vec{A}$ 散度為零時，$\left(\nabla\times\vec{A} = \vec{B}\right) \leftrightarrow \left(\nabla\times\vec{B} = \mu_0\vec{J}\right)$ 一一對應。所以大膽猜：大拇指是 $\vec{B}$ 的方向，四根手指頭彎的方向是 $\vec{A}$ 的方向。例：理想無限長螺線管，管內 $\vec{B}$ 是大拇指方向，$\vec{A}$ 沿四指彎的方向（$\vec{e}_\phi$，第 076 集）。

**一個看似矛盾**（[▶ 36:51](https://youtu.be/lGtfPvG2JVE?t=2211)–[▶ 38:22](https://youtu.be/lGtfPvG2JVE?t=2302)）：同一個螺線管，$\vec{J}$ 與 $\vec{B}$ 的關係「好像反過來」——大拇指不是 $\vec{J}$ 的方向而是 $\vec{B}$ 的方向，四指彎的方向不是 $\vec{B}$ 而是電流方向。這怎麼回事？「想想看。」老師的提示：單看一圈圓形導線，大拇指比成電流、四指當磁場，好像不對勁；要**配合線性疊加原理**一起看，才能解釋這個現象。粗略看方向時，除了右手定則，線性疊加原理也不能忽略。

> 以下**不是逐字稿內容**，是依線性疊加原理推論的說明：右手定則「大拇指 = 電流、四指 = 磁場」是對**每一小段**電流而言。螺線管每一圈的每一小段電流，在管內產生的磁場都繞著那一小段轉；把一整圈所有小段疊加起來，管內的淨效果沿軸線，方向剛好是「四指 = 電流環繞方向、大拇指 = 管內磁場」。兩種說法不矛盾，只是一個看局部、一個看疊加後的整體。

**$\vec{A}$ 與 $\vec{J}$**（[▶ 38:52](https://youtu.be/lGtfPvG2JVE?t=2332)–[▶ 41:00](https://youtu.be/lGtfPvG2JVE?t=2460)）：$\vec{A}$ 散度為零、Helmholtz 定理成立時，$\vec{A} = \frac{\mu_0}{4\pi}\int\frac{\vec{J}}{\mathscr{r}}d^3r'$。粗略感覺一下：$\vec{A}$ 和 $\vec{J}$ 的方向**大體一致**。用詞非常謹慎——不是說一致，因為那個積分對 $\vec{J}$ 的 $x, y, z$ 三個分量的情況如果不一樣，會把方向搞亂。但如果 $\vec{J}$ 的方向和強度都均勻，$\vec{A}$ 和 $\vec{J}$ 的方向就會一致。$\vec{A}$ 和 $\vec{J}$ 之間沒有右手定則的方向關係，因為它們的關係式裡沒有取旋度、也沒有取叉積。

【課本補充】Griffiths p. 248 也說：$\vec{A}$ 的方向通常模仿電流的方向（如 Ex. 5.11、5.12 都是環向）；若所有電流都朝同一方向，Eq. (5.65) 暗示 $\vec{A}$ 也必須朝那個方向。

---

## 5. 靜磁學唯一性定理（前半）

[▶ 43:45](https://youtu.be/lGtfPvG2JVE?t=2625)

> **靜磁學唯一性定理**（[▶ 43:45](https://youtu.be/lGtfPvG2JVE?t=2625)–[▶ 45:17](https://youtu.be/lGtfPvG2JVE?t=2717)）：已知在空間區域 $\Omega$ 中每一點上的穩恆電流密度 $\vec{J}\left(\vec{r}\right)$，並且在邊界 $\partial\Omega$ 上每一點 $\vec{B}\left(\vec{r}\right)$ 的值給定已知，**或者**磁向量位 $\vec{A}\left(\vec{r}\right)$ 的值給定已知，則滿足方程式且滿足邊界條件的定解**唯一存在**。

- $\vec{J}$ 不可以亂給：靜磁學要求 $\nabla\cdot\vec{J} = 0$。亂給出散度不為零的 $\vec{J}$ 不自洽，無解。就像以前講靜電學唯一性定理時說的，邊界條件不可以亂給，給得不自洽就無解（[▶ 44:15](https://youtu.be/lGtfPvG2JVE?t=2655)、[▶ 44:47](https://youtu.be/lGtfPvG2JVE?t=2687)）。

**證明準備：數學恆等式**（[▶ 47:39](https://youtu.be/lGtfPvG2JVE?t=2859)、[▶ 48:09](https://youtu.be/lGtfPvG2JVE?t=2889)）：對任何兩個至少一次可偏導的向量場 $\vec{U}$、$\vec{V}$，

$$
\int_\Omega\left[\left(\nabla\times\vec{U}\right)\cdot\left(\nabla\times\vec{V}\right) - \vec{U}\cdot\nabla\times\left(\nabla\times\vec{V}\right)\right]d^3r = \oint_{\partial\Omega}\left[\vec{U}\times\left(\nabla\times\vec{V}\right)\right]\cdot d\vec{a}
$$

證明：等式右側對新的向量場 $\vec{U}\times\left(\nabla\times\vec{V}\right)$ 用散度定理化成體積分，再用 $\nabla\cdot\left(\vec{F}\times\vec{G}\right) = \vec{G}\cdot\left(\nabla\times\vec{F}\right) - \vec{F}\cdot\left(\nabla\times\vec{G}\right)$ 展開（$\vec{F} = \vec{U}$、$\vec{G} = \nabla\times\vec{V}$）即得。

**反證法**（[▶ 51:36](https://youtu.be/lGtfPvG2JVE?t=3096)–[▶ 53:09](https://youtu.be/lGtfPvG2JVE?t=3189)）：證明唯一性定理最方便的方法。假設有兩組定解 $\left(\vec{B}_1, \vec{A}_1\right)$、$\left(\vec{B}_2, \vec{A}_2\right)$：

- $\nabla\times\vec{B}_1 = \nabla\times\vec{B}_2 = \mu_0\vec{J}$，$\nabla\cdot\vec{B}_1 = \nabla\cdot\vec{B}_2 = 0$；
- 在邊界上 $\vec{B}_1 = \vec{B}_2 = $ 給定值，或 $\vec{A}_1 = \vec{A}_2 = $ 給定值。

令

$$
\vec{Y}\left(\vec{r}\right) \equiv \vec{B}_1 - \vec{B}_2,\qquad \vec{Q}\left(\vec{r}\right) \equiv \vec{A}_1 - \vec{A}_2
$$

「不要問我它有什麼物理意義，它應該沒什麼物理意義，只有數學意義。」於是

$$
\nabla\times\vec{Y} = \vec{0},\qquad \nabla\cdot\vec{Y} = 0,\qquad \vec{Y} = \nabla\times\vec{Q},\qquad \text{邊界上 } \vec{Y} = \vec{0}\ \text{或}\ \vec{Q} = \vec{0}
$$

「因為時間的關係，這節課先在這兒打住，下節課從黑板最左邊接下來把它證明完。」（第 079 集 §1：取 $\vec{U} = \vec{V} = \vec{Q}$，得 $\int_\Omega\left|\vec{Y}\right|^2 d^3r = 0$。）

【課本補充】Griffiths Prob. 5.56（p. 262）：若體積 $V$ 內的 $\vec{J}$ 給定，邊界 $S$ 上給定 $\vec{A}$ 或 $\vec{B}$，則 $V$ 內的磁場唯一確定；提示正是上面的恆等式。

---

## 6. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 旋轉球殼 $\vec{A}$ | 內 $\frac{\mu_0 R\sigma}{3}\left(\vec{\omega}\times\vec{r}\right)$，外 $\frac{\mu_0 R^4\sigma}{3r^3}\left(\vec{\omega}\times\vec{r}\right)$ | 特殊座標中 $-r\omega\sin\psi\,\vec{e}_y = \vec{\omega}\times\vec{r}$ |
| 原點不在球心 | $\vec{r} \to \mathscr{\vec{r}} = \vec{r} - \vec{r}_{\text{球心}}$ | 空間平移不變 |
| 球殼內 $\vec{B}$ | $\frac{2}{3}\mu_0\sigma R\vec{\omega}$（均勻） | $\nabla\times\left(\vec{\omega}\times\vec{r}\right) = 3\vec{\omega} - \vec{\omega} = 2\vec{\omega}$ |
| 球殼外 $\vec{B}$ | 磁偶極形式（推論） | $\nabla\times\left(f\vec{V}\right) = f\nabla\times\vec{V} + \nabla f\times\vec{V}$ |
| 鐵三角 $\vec{B} \to \vec{A}$ | $\vec{A} = \frac{1}{4\pi}\int\frac{\vec{B}'\times\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3r'$ | Helmholtz 定理＋$\nabla\cdot\vec{A} = 0$；負負得正 |
| 方向 | $\vec{J}$–$\vec{B}$、$\vec{B}$–$\vec{A}$ 右手定則；$\vec{A}$–$\vec{J}$ 大體一致 | 配合線性疊加原理；均勻 $\vec{J}$ 時完全一致 |
| 唯一性定理 | 給 $\vec{J}$（$\nabla\cdot\vec{J} = 0$）＋邊界 $\vec{B}$ 或 $\vec{A}$ ⇒ 唯一 | 恆等式＋差值場 $\vec{Y} = \nabla\times\vec{Q}$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 唯一性定理證明的後半 | 第 079 集 §1 |
| 球殼內均勻磁場 | 第六章（磁化物質） |
| 球殼外像磁偶極 | 磁向量位的多極展開、第六章 |

---

## 附：本集一句話總結

> **旋轉帶電球殼的 $\vec{A}$ 寫成座標無關的 $\frac{\mu_0 R\sigma}{3}\left(\vec{\omega}\times\vec{r}\right)$（內）與 $\frac{\mu_0 R^4\sigma}{3r^3}\left(\vec{\omega}\times\vec{r}\right)$（外），球殼內 $\vec{B} = \frac{2}{3}\mu_0\sigma R\vec{\omega}$ 均勻；靜磁學鐵三角 $\vec{J}$–$\vec{B}$–$\vec{A}$ 的六條路中，罕見的 $\vec{B} \to \vec{A}$ 由 Helmholtz 定理給出 $\frac{1}{4\pi}\int\frac{\vec{B}'\times\mathscr{\vec{r}}}{\mathscr{r}^3}d^3r'$，而這些公式背後都要 Helmholtz 定理成立；最後以反證法開始證明靜磁唯一性定理。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」10-2 錄影逐字稿（whisper large-v3-turbo，53:40）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §5.4 整理。*
