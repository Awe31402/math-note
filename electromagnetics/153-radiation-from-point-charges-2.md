---
course: 電磁學（三）（中興大學物理系）
episode: 153
lecture: 電磁學（三）18-2 點電荷的電磁輻射
date: 2022-01-28（YouTube 上傳日）
video: https://youtu.be/amAN3-P47u4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.2.1（pp. 485–487，Eqs. 11.73–11.74、Example 11.3、Probs. 11.15、11.17）（PDF pp. 504–506）
---

# 第 153 集 · 電磁學（三）18-2：點電荷的電磁輻射——$\Delta t/\Delta t_r$ 的代數說法、直線加速（輻射往前傾、$\gamma^6$）、回旋加速（沒有軸對稱、$\gamma^4$）、用相同的力公平比較：高能物理為什麼喜歡直線加速器、$\left|\vec{\beta}\right|^{\boldsymbol{\cdot}}$ 與 $\left|\dot{\vec{\beta}}\right|$、立體角積分的做法 [▶ 影片](https://youtu.be/amAN3-P47u4)

← 上一集：[152（運動的點電荷的輻射場）](152-moving-point-charge-radiation-fields.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[154（天線和天線陣列的電磁輻射）](PROGRESS.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 153 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（54:34，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.2.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`13:27` 句尾至 `18:57`（講者改寫黑板，「谢谢观看／请不吝点赞…」）、`21:32` 句尾至 `23:13`、`24:47` 句尾至 `26:39`（「撥漂亮 ハッ 大аль 黑暴風…」）、`27:09` 句尾至 `29:06`、`30:10` 句尾至 `33:02`（「了解／愛媛／太陽」）、`36:04` 句尾至 `39:48`（「inim它 衣服…」）。板書公式依前後文與 Griffiths 補出並標明。其餘：「純代數法」→ 存在数法；「表達式」→ 表达是；「化簡」→ 化解；「再取一個外積」→ 多取一个YG（推定）；「座標系」→ 做标系；「原點」→ 远点／圆点；「$\varphi$」→ V角度／费；「實數」→ 时数；「$\theta$」→ φ（`09:17` 講者或字幕把 $\theta$ 說成 φ）；「$2\pi$」→ 二拍／二盘／二排；「壁報紙」→ 必报纸／臂报纸／笔报纸；「回旋加速」→ 规旋加速／回宣加速；「成正比」→ 成正义；「比較小」→ 比较次；「從 $-1$ 積到 $+1$」→ 从负一击到正一；「趨近」→ 向EB近；「趨近於零」→ 趋近于零症；「正無窮大」→ 症无穷大；「對撞」→ 对重；「打一個勾」→ 打一个够；「靜止質量」→ 禁止质量；「$\frac{dp}{dt}$」→ 底P底T；「相對論力學」→ 相对论历史；「點電荷」→ 点点核；「正功」→ 正攻；「和」→ 核；「胡說八道」→ 胡说八糟；「實現我的諾言」→ 时间我的诺言；「分部積分」→ 分布积分；「$\gamma$」→ Ω（`54:00`）。另：`52:18`–`54:00` 字幕出現攝影同學的名字，依規定不寫入筆記。

> 先補充上節課：$\frac{dP^{\text{發}}}{d\Omega}$ 與 $\frac{dP^{\text{收}}}{d\Omega}$ 為什麼不一樣，和 $\frac{\Delta t}{\Delta t_r}$ 為什麼不等於 1 是同一個問題——純代數上就是 $\frac{\partial t}{\partial t_r} = 1 - \hat{\mathscr{R}}\cdot\vec{\beta}$。我們關心點電荷的動能損失，所以算**發射**功率。**直線加速**（$\vec{a} \parallel \pm\vec{v}$，$\vec{\beta}\times\dot{\vec{\beta}} = 0$）：$\frac{dP}{d\Omega} = \frac{\mu_0q^2a^2}{16\pi^2c}\frac{\sin^2\theta}{\left(1 - \beta\cos\theta\right)^5}$，低速時就是電偶極的 $\sin^2\theta$，接近光速時輻射**往前傾**（前後以 $\vec{v}$ 為準，不是 $\vec{a}$；加速減速沒有區別），總功率 $\frac{\mu_0q^2a^2}{6\pi c}\gamma^6$。學生指出 $\vec{B}_{\mathrm{rad}}$ 分母漏了一個 $c$。**回旋加速**（$\vec{a} \perp \vec{v}$）：沒有軸對稱，$\theta = \frac{\pi}{2}$ 平面中與 $\vec{a}$ 垂直的方向功率最大；總功率 $\frac{\mu_0q^2a^2}{6\pi c}\gamma^4$。表面上回旋加速損失較少，但**公平的比法是用相同的力**：相對論力學 $F_\parallel = \gamma^3m_0a$、$F_\perp = \gamma m_0a$，比出來直線 $\propto F^2$、回旋 $\propto \gamma^2F^2$——所以高能物理加速器盡量做成直線加速。提醒：直線、回旋只要在 $t_r$ 那一瞬間成立即可；一般情況套 Liénard 公式時，平行項用 $a_\parallel$、垂直項用 $a_\perp$。最後用一張壁報紙展示 $\int\frac{\sin^3\theta}{\left(1 - \beta\cos\theta\right)^5}d\theta = \frac{4}{3}\gamma^6$（兩次分部積分）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補充：純代數的說法](#1-補充純代數的說法)
- [2. 直線加速](#2-直線加速)
- [3. 回旋加速](#3-回旋加速)
- [4. 高能物理喜歡哪一種](#4-高能物理喜歡哪一種)
- [5. 提醒與積分的做法](#5-提醒與積分的做法)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 代數說法 | [▶ 00:00](https://youtu.be/amAN3-P47u4?t=0) | Eq. 11.71（p. 485） |
| 直線加速 | [▶ 01:31](https://youtu.be/amAN3-P47u4?t=91) | Example 11.3、Eq. 11.74、Prob. 11.15（pp. 485–487） |
| 回旋加速 | [▶ 18:57](https://youtu.be/amAN3-P47u4?t=1137) | Eq. 11.73、Prob. 11.17 |
| 公平比較 | [▶ 41:53](https://youtu.be/amAN3-P47u4?t=2513) | — |
| 提醒、積分 | [▶ 49:46](https://youtu.be/amAN3-P47u4?t=2986) | — |

---

## 1. 補充：純代數的說法

[▶ 00:00](https://youtu.be/amAN3-P47u4?t=0)

上節課解說為什麼 $\frac{dP^{\text{發}}}{d\Omega} \neq \frac{dP^{\text{收}}}{d\Omega}$。代數上，這和「為什麼 $\frac{\Delta t}{\Delta t_r} \neq 1$」是同一個問題；取 $\Delta t \to 0$ 的極限就是上個禮拜算過的偏導數（[▶ 00:30](https://youtu.be/amAN3-P47u4?t=30)–[▶ 01:01](https://youtu.be/amAN3-P47u4?t=61)）：

$$
\lim_{\Delta t \to 0}\frac{\Delta t}{\Delta t_r} = \frac{\partial t}{\partial t_r} = 1 - \hat{\mathscr{R}}\cdot\vec{\beta}
$$

純代數法不依賴畫圖；上節課用畫圖法是因為比較有直觀。

**為什麼算發射功率**（[▶ 01:01](https://youtu.be/amAN3-P47u4?t=61)–[▶ 01:31](https://youtu.be/amAN3-P47u4?t=91)）：要談點電荷相對實驗室有加速度時的**動能損失**，它取決於發射功率，不是儀器的接收功率。

---

## 2. 直線加速

[▶ 01:31](https://youtu.be/amAN3-P47u4?t=91)

**定義**（[▶ 01:31](https://youtu.be/amAN3-P47u4?t=91)–[▶ 02:33](https://youtu.be/amAN3-P47u4?t=153)）：$\vec{a}$ 與 $\vec{v}$ 正平行（加速）或反平行（減速），都算廣義的直線加速。外積一定為零：$\vec{\beta}\times\dot{\vec{\beta}} = 0$。

**Step 1：輻射場**（[▶ 02:33](https://youtu.be/amAN3-P47u4?t=153)–[▶ 04:04](https://youtu.be/amAN3-P47u4?t=244)）：

$$
\vec{E}_{\mathrm{rad}} = \frac{q}{4\pi\epsilon_0c}\frac{\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\dot{\vec{\beta}}\right)}{\mathscr{R}\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)^3}
$$

$\vec{B}_{\mathrm{rad}}$ 再多取一個 $\hat{\mathscr{R}}\times$：$\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\dot{\vec{\beta}}\right) = \hat{\mathscr{R}}\left(\hat{\mathscr{R}}\cdot\dot{\vec{\beta}}\right) - \dot{\vec{\beta}}$；前一項和 $\hat{\mathscr{R}}$ 外積為零，$\hat{\mathscr{R}}\cdot\hat{\mathscr{R}} = 1$，只剩 $-\hat{\mathscr{R}}\times\dot{\vec{\beta}} = \dot{\vec{\beta}}\times\hat{\mathscr{R}}$：

$$
\vec{B}_{\mathrm{rad}} = \frac{q}{4\pi\epsilon_0c^2}\frac{\dot{\vec{\beta}}\times\hat{\mathscr{R}}}{\mathscr{R}\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)^3}
$$

【課堂討論】（[▶ 03:33](https://youtu.be/amAN3-P47u4?t=213)–[▶ 04:04](https://youtu.be/amAN3-P47u4?t=244)）一位學生指出：$\vec{B}_{\mathrm{rad}}$ 這裡應該還有一個 $c$。講者：「對，你說的對，這邊再多乘上一個 $\frac{1}{c}$。」後來（[▶ 21:01](https://youtu.be/amAN3-P47u4?t=1261)–[▶ 21:32](https://youtu.be/amAN3-P47u4?t=1292)）講者又想到：很可能在 $\vec{E}_{\mathrm{rad}}$ 那裡就已經漏了 $c$；$\vec{E}_{\mathrm{rad}}$ 分母要有 $c$，$\vec{B}_{\mathrm{rad}}$ 分母才是 $c^2$。「交給學生自己去驗證，說不定也可以挑我上一個黑板的毛病。」上面兩式是改正後的版本。

**Step 2：選座標**（[▶ 04:36](https://youtu.be/amAN3-P47u4?t=276)–[▶ 05:37](https://youtu.be/amAN3-P47u4?t=337)）：原點選在 $t_r$ 時刻點電荷所在的點，$z$ 軸沿 $\vec{v}$（$\vec{a}$ 沿 $\pm z$）。直線加速有軸對稱，結果只跟 $\theta$ 有關、跟 $\varphi$ 無關。

**Step 3：角分布**（[▶ 05:37](https://youtu.be/amAN3-P47u4?t=337)–[▶ 07:09](https://youtu.be/amAN3-P47u4?t=429)）：發射功率要多乘 $1 - \hat{\mathscr{R}}\cdot\vec{\beta}$，分母變五次方。$\hat{\mathscr{R}}\times\dot{\vec{\beta}}$ 與 $\hat{\mathscr{R}}$ 垂直，所以 $\left|\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\dot{\vec{\beta}}\right)\right| = \left|\hat{\mathscr{R}}\times\dot{\vec{\beta}}\right|$，外積出 $\sin\theta$，內積出 $\beta\cos\theta$；$\dot{\beta} = \frac{a}{c}$：

$$
\frac{dP^{\text{發}}_{\mathrm{rad}}}{d\Omega} = \frac{q^2a^2}{16\pi^2\epsilon_0c^3}\frac{\sin^2\theta}{\left(1 - \beta\cos\theta\right)^5} = \frac{\mu_0q^2a^2}{16\pi^2c}\frac{\sin^2\theta}{\left(1 - \beta\cos\theta\right)^5}
$$

**角分布的兩個極限**（[▶ 07:09](https://youtu.be/amAN3-P47u4?t=429)–[▶ 11:55](https://youtu.be/amAN3-P47u4?t=715)）：
- **低速** $\left|\beta\right| \ll 1$：分母近似 1，只剩 $\sin^2\theta$，和近乎理想的電偶極輻射角分布一樣。
- **接近光速** $\beta \to 1$：$0 < \theta < 90^\circ$ 時 $\cos\theta > 0$，分母是介於 0 與 1 之間的實數，整個因子變大；$90^\circ < \theta < 180^\circ$ 時分母介於 1 與 2 之間，因子變小。所以**輻射往前傾**：前方強、後方相對弱。
- **前後以 $\vec{v}$ 為準，不是 $\vec{a}$**：$\theta$ 是 $\vec{\mathscr{R}}$ 與 $\vec{v}$ 的夾角；$\vec{a}$ 可能正平行也可能反平行。功率 $\propto a^2$，平方後**加速、減速沒有區別**。

**Step 4：總功率**（[▶ 11:55](https://youtu.be/amAN3-P47u4?t=715)–[▶ 13:27](https://youtu.be/amAN3-P47u4?t=807)）：果然與 $\varphi$ 無關，$\varphi$ 積分給 $2\pi$；$\theta$ 積分是 $\frac{4}{3}\gamma^6$（做法見第 5 節，先承認）：

$$
P^{\text{發}}_{\mathrm{rad}} = \frac{\mu_0q^2a^2}{16\pi^2c}\cdot2\pi\cdot\frac{4}{3}\gamma^6 = \frac{\mu_0q^2a^2}{6\pi c}\gamma^6,\qquad \gamma = \frac{1}{\sqrt{1 - \beta^2}}
$$

寫出來有 Einstein 特殊相對論的樣子。要看角分布得回到 $\frac{dP}{d\Omega}$，積分加總後就看不到了。

【課本補充】Griffiths Example 11.3 得到同樣的 Eq. 11.74：高速時甜甜圈形的輻射被 $\left(1 - \beta\cos\theta\right)^{-5}$ 拉長、往前推，但正前方仍然沒有輻射，大部分集中在前方越來越窄的錐內；Prob. 11.15 求最強方向 $\theta_{\max}$，超相對論時 $\theta_{\max} \approx \sqrt{\left(1 - \beta\right)/2}$。

---

## 3. 回旋加速

[▶ 18:57](https://youtu.be/amAN3-P47u4?t=1137)

**定義**（[▶ 18:57](https://youtu.be/amAN3-P47u4?t=1137)–[▶ 20:29](https://youtu.be/amAN3-P47u4?t=1229)）：做圓周運動那種加速，$\vec{a} \perp \vec{v}$，$\left|\vec{a}\times\vec{v}\right| = av$。原點仍選在 $t_r$ 時刻點電荷的位置；$z$ 軸沿 $\vec{v}$、$x$ 軸沿 $\vec{a}$，$y$ 軸垂直於 $\vec{a}$、$\vec{v}$ 所在平面。若點電荷做圓周運動，那個平面就是 $xz$ 平面。

**符號的小講究**（[▶ 23:44](https://youtu.be/amAN3-P47u4?t=1424)–[▶ 24:47](https://youtu.be/amAN3-P47u4?t=1487)）：講者不用 $\dot{\beta}$ 這個簡寫，而是麻煩地寫 $\left|\dot{\vec{\beta}}\right|$——因為嚴格來說 $\frac{d\left|\vec{\beta}\right|}{dt_r}$ 和 $\left|\frac{d\vec{\beta}}{dt_r}\right|$ 不相等。為什麼？交給學生自己探討，很簡單。

> 以下**不是逐字稿內容**，是推論的答案：$\frac{d\left|\vec{\beta}\right|}{dt_r} = \hat{\beta}\cdot\dot{\vec{\beta}}$ 只量到速率的變化（平行分量），$\left|\dot{\vec{\beta}}\right|$ 卻包含方向的變化。等速率圓周運動就是例子：$\frac{d\left|\vec{\beta}\right|}{dt_r} = 0$，但 $\left|\dot{\vec{\beta}}\right| = \frac{a}{c} \neq 0$。直線加速時兩者才（差一個正負號地）相等。

**Step 1：角分布**（[▶ 27:09](https://youtu.be/amAN3-P47u4?t=1629)–[▶ 30:10](https://youtu.be/amAN3-P47u4?t=1810)）：中間的代數計算交給學生。現在**沒有軸對稱**、和 $\varphi$ 有關——回到圖上看就知道為什麼（$\vec{a}$ 指定了 $x$ 方向）。$\dot{\beta}^2 = \frac{a^2}{c^2}$，又是功率 $\propto a^2$；$\vec{a} \perp \vec{v}$ 時圓周運動可以順時針或逆時針，兩者的輻射功率沒有區別。

> 以下**不是逐字稿內容**：板書結果字幕沒有念出，依 $\hat{\mathscr{R}} = \left(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta\right)$、$\vec{\beta} = \beta\vec{e}_z$、$\dot{\vec{\beta}} = \frac{a}{c}\vec{e}_x$ 展開後整理：
> $$\frac{dP^{\text{發}}_{\mathrm{rad}}}{d\Omega} = \frac{\mu_0q^2a^2}{16\pi^2c}\left[\frac{1}{\left(1 - \beta\cos\theta\right)^3} - \frac{\sin^2\theta\cos^2\varphi}{\gamma^2\left(1 - \beta\cos\theta\right)^5}\right]$$

**Step 2：分析**（[▶ 33:02](https://youtu.be/amAN3-P47u4?t=1982)–[▶ 36:04](https://youtu.be/amAN3-P47u4?t=2164)）：黑板平面當 $xz$ 平面，$y$ 軸垂直黑板指出來。
- 取 $\theta = \frac{\pi}{2}$：繞 $\vec{v}$ 轉一圈，是 $xy$ 平面裡的一個圓。$\varphi = \frac{\pi}{2}, \frac{3\pi}{2}$（垂直黑板指出、指進）功率最大；$\varphi = 0, \pi$（$\pm x$）功率最小。也就是在 $\theta = \frac{\pi}{2}$ 的平面中，**與加速度垂直的方向功率最大、與加速度平行的方向最小**。
- 取 $\varphi = \frac{\pi}{2}$（$y$ 軸方向）：$0 < \theta < 90^\circ$ 功率比較大，$90^\circ < \theta < 180^\circ$ 比較小——同樣往前傾。

沒有軸對稱，分析起來比較麻煩。

**Step 3：總功率**（[▶ 39:48](https://youtu.be/amAN3-P47u4?t=2388)–[▶ 41:53](https://youtu.be/amAN3-P47u4?t=2513)）：兩項。第一項跟 $\varphi$ 無關，直接出 $2\pi$；$\theta$ 積分令 $x = \cos\theta$，從 $-1$ 積到 $+1$。第二項比較討厭，但 $\cos^2\varphi$ 從 0 積到 $2\pi$ 是 $\pi$，$\theta$ 積分就是直線加速那個（第 5 節）。結果：

$$
P^{\text{發}}_{\mathrm{rad}} = \frac{\mu_0q^2a^2}{6\pi c}\gamma^4
$$

直線加速是 $\gamma^6$，其他沒變；回旋加速是 $\gamma^4$。（講者在 [▶ 51:18](https://youtu.be/amAN3-P47u4?t=3078) 更正：第一項積分說成 log 積分是「胡說八道」，分母有三次方，不是 log。第二項有沒有寫錯，「麻煩學生自己去抓包」。）第 154 集開頭講者再更正：一位學生發現第二個積分把常數拿出去時漏寫了一個因子；下面的驗算已含該因子。

> 以下**不是逐字稿內容**，是兩個積分的驗算：
> $$\int_{-1}^{1}\frac{dx}{\left(1 - \beta x\right)^3} = \frac{1}{2\beta}\left[\frac{1}{\left(1 - \beta\right)^2} - \frac{1}{\left(1 + \beta\right)^2}\right] = \frac{2}{\left(1 - \beta^2\right)^2} = 2\gamma^4$$
> 所以第一項給 $2\pi\cdot2\gamma^4 = 4\pi\gamma^4$；第二項給 $\frac{1}{\gamma^2}\cdot\pi\cdot\frac{4}{3}\gamma^6 = \frac{4\pi}{3}\gamma^4$。相減 $\frac{8\pi}{3}\gamma^4$，乘上 $\frac{\mu_0q^2a^2}{16\pi^2c}$ 即上式。

**$\gamma$ 很厲害**（[▶ 41:21](https://youtu.be/amAN3-P47u4?t=2481)）：$\gamma \geq 1$ 而且沒有上限：速率接近光速時 $\beta \to 1^-$，分母趨近 $0^+$，$\gamma \to \infty$。

---

## 4. 高能物理喜歡哪一種

[▶ 41:53](https://youtu.be/amAN3-P47u4?t=2513)

**背景**（[▶ 41:53](https://youtu.be/amAN3-P47u4?t=2513)–[▶ 44:35](https://youtu.be/amAN3-P47u4?t=2675)）：「我們」指做高能物理實驗的人：用高速粒子對撞研究宇宙物質最基本的組成與交互作用。對撞之前要先把帶電粒子加速到非常接近光速——花了一大堆功夫，其實是一大堆錢。從經濟的角度，當然希望已經加速的粒子在做加速度運動時，電磁輻射的能量損失越少越好。由能量守恆，動能的損耗率就是 $P^{\text{發}}_{\mathrm{rad}}$——這就是研究「發」而不是「收」的原因。

【口頭】「這個『發』要不要寫得好一點？因為待會要過年了，取一個好兆頭，討個吉利。」

**表面上的比較**（[▶ 44:35](https://youtu.be/amAN3-P47u4?t=2675)–[▶ 46:10](https://youtu.be/amAN3-P47u4?t=2770)）：$\gamma^4 < \gamma^6$，好像回旋加速損失較少、應該喜歡回旋加速。但做高能物理的人的喜好**相反**：喜歡直線加速。因為用相同的 $a$ 比較不公平。

**公平的比法：相同的力**（[▶ 46:10](https://youtu.be/amAN3-P47u4?t=2770)–[▶ 48:14](https://youtu.be/amAN3-P47u4?t=2894)）：講者先道歉——本課不講特殊相對論，相對論力學的公式大家還看不懂，下學期特殊相對論課約第 10、11 週會講到，先接受：

$$
\vec{F} = \frac{d\vec{p}}{dt},\qquad \vec{p} = \gamma m_0\vec{v}
$$

$m_0$ 是靜止質量；速率遠低於光速時退化為熟悉的牛頓第二定律。代入可推得直線加速與回旋加速時 $F$ 與 $a$ 的關係。

> 以下**不是逐字稿內容**，是依上式推論的關係：$\frac{d\gamma}{dt} = \gamma^3\frac{\vec{v}\cdot\vec{a}}{c^2}$，所以 $\vec{F} = \gamma m_0\vec{a} + \gamma^3m_0\frac{\vec{v}\cdot\vec{a}}{c^2}\vec{v}$。直線加速（$\vec{a} \parallel \vec{v}$）：$F = \gamma^3m_0a$；回旋加速（$\vec{a} \perp \vec{v}$）：$F = \gamma m_0a$。

**結果**（[▶ 48:14](https://youtu.be/amAN3-P47u4?t=2894)–[▶ 49:46](https://youtu.be/amAN3-P47u4?t=2986)）：

$$
P^{\text{發}}_{\text{直線}} = \frac{\mu_0q^2}{6\pi c}\frac{F^2}{m_0^2},\qquad P^{\text{發}}_{\text{回旋}} = \frac{\mu_0q^2}{6\pi c}\frac{\gamma^2F^2}{m_0^2}
$$

直線加速沒有 $\gamma$ 因子，回旋加速多一個 $\gamma^2$。為什麼要用相同的 $F$ 比？$F$ 加在點電荷上、對它做正功、源源不斷提供動能，$F$ 的大小就是做實驗的人的付出——花的錢。所以用相同的 $F$ 比才公平，比出來喜歡直線加速。這就是為什麼現在高能物理實驗的加速器盡量做成直線加速，盡量避免回旋加速（避免不了再說）。

---

## 5. 提醒與積分的做法

[▶ 49:46](https://youtu.be/amAN3-P47u4?t=2986)

**「瞬間」即可**（[▶ 49:46](https://youtu.be/amAN3-P47u4?t=2986)–[▶ 50:47](https://youtu.be/amAN3-P47u4?t=3047)）：直線加速不是說點電荷整個過程都一直直線加速；只要在某個 $t_r$ 瞬間 $\vec{a} \parallel \vec{v}$，那個瞬間的式子就適用。回旋加速同理：只要在 $t_r$ 瞬間 $\vec{a} \perp \vec{v}$。

**一般情況**（[▶ 50:47](https://youtu.be/amAN3-P47u4?t=3047)–[▶ 51:18](https://youtu.be/amAN3-P47u4?t=3078)）：上節課說一般情況的 $P^{\text{發}}$ 是兩項之和（交叉項做完 $\varphi$ 積分為零）。套公式時不要犯糊塗：$\gamma^6$ 那項的 $a$ 是 $a_\parallel$，$\gamma^4$ 那項的 $a$ 是 $a_\perp$：

$$
P^{\text{發}}_{\mathrm{rad}} = \frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right)
$$

**積分的做法**（[▶ 52:18](https://youtu.be/amAN3-P47u4?t=3138)–[▶ 54:32](https://youtu.be/amAN3-P47u4?t=3272)）：講者實現諾言，用一張壁報紙展示（請攝影同學把鏡頭固定，讓學生看 10 秒鐘）：

$$
\int_0^\pi\frac{\sin^3\theta}{\left(1 - \beta\cos\theta\right)^5}d\theta = \int_{-1}^{1}\frac{1 - x^2}{\left(1 - \beta x\right)^5}dx = \frac{4}{3}\gamma^6
$$

兩次分部積分就搞定，不難。中間把 $\beta$ 放在分母，所以那幾步不適用 $\beta = 0$；但 $\beta = 0$ 時分母是 1，積分直接是 $\frac{4}{3}$。最後的結果也適用 $\beta = 0$：$\gamma = 1$ 時正好是 $\frac{4}{3}$。

> 以下**不是逐字稿內容**：壁報紙內容字幕沒有念出，是依兩次分部積分推論的過程（$\beta \neq 0$）。令 $u = 1 - x^2$、$dv = \left(1 - \beta x\right)^{-5}dx$，$v = \frac{1}{4\beta}\left(1 - \beta x\right)^{-4}$；邊界項在 $x = \pm1$ 為零：
> $$\int_{-1}^{1}\frac{1 - x^2}{\left(1 - \beta x\right)^5}dx = \frac{1}{2\beta}\int_{-1}^{1}\frac{x}{\left(1 - \beta x\right)^4}dx$$
> 再分部一次（$u = x$，$v = \frac{1}{3\beta}\left(1 - \beta x\right)^{-3}$）：
> $$= \frac{1}{2\beta}\left\{\frac{1}{3\beta}\left[\frac{1}{\left(1 - \beta\right)^3} + \frac{1}{\left(1 + \beta\right)^3}\right] - \frac{1}{3\beta}\cdot\frac{1}{2\beta}\left[\frac{1}{\left(1 - \beta\right)^2} - \frac{1}{\left(1 + \beta\right)^2}\right]\right\}$$
> 用 $\frac{1}{\left(1 - \beta\right)^3} + \frac{1}{\left(1 + \beta\right)^3} = \frac{2 + 6\beta^2}{\left(1 - \beta^2\right)^3}$ 與 $\frac{1}{\left(1 - \beta\right)^2} - \frac{1}{\left(1 + \beta\right)^2} = \frac{4\beta}{\left(1 - \beta^2\right)^2}$，整理得 $\frac{1}{6\beta^2}\cdot\frac{\left(2 + 6\beta^2\right) - 2\left(1 - \beta^2\right)}{\left(1 - \beta^2\right)^3} = \frac{4}{3}\frac{1}{\left(1 - \beta^2\right)^3} = \frac{4}{3}\gamma^6$。

【課本補充】Griffiths Prob. 11.17 討論帶電粒子以等速率 $v$ 做半徑 $R$ 的圓周運動時，為抵消輻射反作用所需的額外力與功率。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 代數說法 | $\frac{\partial t}{\partial t_r} = 1 - \hat{\mathscr{R}}\cdot\vec{\beta}$ | 與畫圖法相同 |
| 直線加速角分布 | $\frac{\mu_0q^2a^2}{16\pi^2c}\frac{\sin^2\theta}{\left(1 - \beta\cos\theta\right)^5}$ | $\vec{\beta}\times\dot{\vec{\beta}} = 0$ |
| 往前傾 | $\theta < 90^\circ$ 分母 $< 1$ | 前後以 $\vec{v}$ 為準 |
| 直線總功率 | $\frac{\mu_0q^2a^2}{6\pi c}\gamma^6$ | $\int\frac{\sin^3\theta}{\left(1 - \beta\cos\theta\right)^5}d\theta = \frac{4}{3}\gamma^6$ |
| 回旋角分布 | 與 $\varphi$ 有關 | $\theta = \frac{\pi}{2}$ 時 $\perp\vec{a}$ 最大 |
| 回旋總功率 | $\frac{\mu_0q^2a^2}{6\pi c}\gamma^4$ | $\int\frac{dx}{\left(1 - \beta x\right)^3} = 2\gamma^4$ |
| 相對論力 | $F_\parallel = \gamma^3m_0a$，$F_\perp = \gamma m_0a$ | $\vec{p} = \gamma m_0\vec{v}$ |
| 公平比較 | 直線 $\propto F^2$，回旋 $\propto\gamma^2F^2$ | 用相同的 $F$（花的錢） |
| 一般情況 | $\frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right)$ | 只要 $t_r$ 瞬間成立 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 輻射往前傾 | 第 154 集：天線陣列的方向性 |
| 相對論力學、$\gamma$ | 下學期特殊相對論（第 155–156 集起） |

---

## 附：本集一句話總結

> **點電荷的動能損失取決於發射功率：直線加速時 $P = \frac{\mu_0q^2a^2}{6\pi c}\gamma^6$、輻射往 $\vec{v}$ 的前方傾；回旋加速時 $P = \frac{\mu_0q^2a^2}{6\pi c}\gamma^4$、沒有軸對稱；但用相同的力公平比較（$F_\parallel = \gamma^3m_0a$、$F_\perp = \gamma m_0a$），回旋加速多損失 $\gamma^2$ 倍——所以高能物理加速器盡量做成直線加速。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」18-2 錄影逐字稿（whisper large-v3-turbo，54:34）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §11.2.1 整理。*
