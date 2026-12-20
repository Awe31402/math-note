---
course: 電磁學（三）（中興大學物理系）
episode: 128
lecture: 電磁學（三）10-1 中空圓柱形波導管
date: 2021-12-07（YouTube 上傳日）
video: https://youtu.be/oGqQnIOT0uw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1–§9.5.2（pp. 425–429，求解程序；課本未處理圓形橫截面）、Prob. 9.28（p. 431）（PDF pp. 444–448、450）
---

# 第 128 集 · 電磁學（三）10-1：中空圓柱形波導管——第 125 集勘誤、TE₀₀ 論證是否適用其他橫截面、長方形波導管結果複習、平面極座標的分離變數、角度的幾何意義要求分離常數為 $n^2$、整數階 Bessel 方程、捨棄在軸上發散的解、TM 主邊界條件 $J_n\left(k_Tb\right) = 0$ [▶ 影片](https://youtu.be/oGqQnIOT0uw)

← 上一集：[127（求解 TE 型行波）](127-solving-te-modes-rectangular-waveguide.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[129（中空圓柱形波導管（續））](129-hollow-circular-waveguide-2.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 128 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（54:59，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`08:13` 句尾至 `12:06`（「谢谢观看／请不吝点赞…／等一下／你好／披露」）、`17:55`、`23:21` 句尾、`27:53`–`29:51`（「在想要的距離 有種 conclusion 各位議員」）、`31:57` 句尾至 `35:14`（「2」）、`41:23`–`42:23`（「詞曲 李宗盛」）、`44:51`–`45:21`（「4 reinforcement 6 reinforcement … troisième … 12バロ」）、`48:11`、`52:30`–`53:28`（「當然 喝酒」）。這些時段講者在寫板書或等學生提問，沒有內容可還原；`18:25`–`21:47` 分離變數的中間步驟也只念了一部分。其餘：「TE 型」→ 七一型／T1型／T1形；「TM 型」→ TN型／TN形；「橫截面」→ 横界面／横尖面；「大括號」→ 大瓜糊；「這一項」→ 证券（推定）；「教學影片」→ 教训影片；「TE₀₀ 模」→ T100模／7100模；「TEM」→ T1MP（推定）；「思考問題」同前；「中空軸線型波導管」→ 中空九线型波导罐；「TM$_{mn}$／TE$_{mn}$」→ TMM模／TEMN模／TNMM模；「$k_x$」→ KX变数；「實數」→ 时数；「實部」→ 尸部／实步；「Maxwell 方程」→ max rule方程；「中空的」→ 中空号；「波導管」→ 波刀管／波道管；「電磁行波」→ 电磁形波；「梯度」→ t度；「直角座標系」→ 直角度标系；「極座標」→ 级做标／齐坐标；「$\phi$」→ C／P／F／V／飞；「正圓」→ 正元；「第一部曲」→ 第一部去；「Helmholtz」→ Helm Post；「偏微」→ 偏围；「自變數」→ 字变数；「不用的」→ 量悟客的（推定）；「正實數」→ 正式数；「$\sin$、$\cos$」→ 酸、口酸；「$\phi_0$」→ 第一吹头（推定）；「整數階」→ 整数接／整数皆；「常微分方程」→ 常维分方程；「解」→ 件／简；「電場」→ 电厂；「縱向」→ 综上；「$E_z$、$B_z$」→ EC、BC；「求解」→ 抽解／球件；「矩形」→ 举形；「$n$ 階 Bessel 函數」→ NJ贝塞尔函数；「定義域」→ 定义率；「縱軸」→ 中轴；「函數曲線」→ 函数区限；「振幅」→ 震浮；「物理數學」→ 物数；「第 $l$ 個」→ DL个。

> 先**更正第 125 集**（9-1 的 `35:50`–`36:10`）：寫 TE 型「$B_\perp = 0$」邊界條件時，大括號裡明明是 $\vec{B}$ 的**橫向**分量，不應該出現 $B_z$ 的縱向項——一位學生下課來問，講者回去才想通，「他的質疑是對的」。**思考問題**：第 127 集證明 TE₀₀（即 TEM）不存在時畫的是長方形，那個論證是否適用任何形狀的橫截面（例如正圓）？**複習**長方形波導管：$k_x = \frac{m\pi}{a}$、$k_y = \frac{n\pi}{b}$、$k_z^2 = \omega^2\epsilon\mu - k_T^2$ 要為正才有行波（否則只衰減，引出截止頻率）；TM$_{mn}$ 從 11 開始，TE$_{mn}$ 從 10 或 01 開始；完整解要補上 $e^{i\left(k_zz - \omega t\right)}$ 並取實部。**中空圓柱形波導管**：橫截面正圓（半徑 $b$），單連通；三部曲形式一模一樣，只是橫向平面用**平面極座標** $\left(s, \phi\right)$。學生指出板書 TM 的 $\vec{E}_T$、$\vec{B}_T$ 寫反了。第一部曲用分離變數 $W = R\left(s\right)\Phi\left(\phi\right)$：分離常數 $C$ 由 **$\phi$ 角的幾何意義**（$\phi$ 加 $2\pi$ 是同一點）一步到位決定——必須是 $n^2$（$n$ 整數），$\Phi = \cos n\phi$，$n = 0, 1, 2, \ldots$；$R$ 滿足**整數階 Bessel 方程**，第二類解在 $s = 0$（$z$ 軸上）發散，物理量不發散所以捨棄，$W = DJ_n\left(k_Ts\right)\cos n\phi$。TM 型跳到第三部曲：$E_z$ 平行管壁，$E_z\left(b, \phi\right) = 0$ 對所有 $\phi$ ⇒ $J_n\left(k_Tb\right) = 0$，$k_Tb$ 必須是 $J_n$ 的某一個零點。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 勘誤與思考問題](#1-勘誤與思考問題)
- [2. 複習：長方形波導管的 TM 與 TE 模](#2-複習長方形波導管的-tm-與-te-模)
- [3. 中空圓柱形波導管的設定](#3-中空圓柱形波導管的設定)
- [4. 第一部曲：平面極座標的分離變數](#4-第一部曲平面極座標的分離變數)
- [5. 角度部分：分離常數必須是 n²](#5-角度部分分離常數必須是-n²)
- [6. 徑向部分：整數階 Bessel 方程](#6-徑向部分整數階-bessel-方程)
- [7. TM 型：主邊界條件 Jₙ(k_T b) = 0](#7-tm-型主邊界條件-jₙk_t-b--0)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 勘誤、思考問題 | [▶ 00:00](https://youtu.be/oGqQnIOT0uw?t=0) | Prob. 9.28（p. 431） |
| 長方形複習 | [▶ 03:03](https://youtu.be/oGqQnIOT0uw?t=183) | Eqs. 9.184–9.187（pp. 428–429） |
| 圓形設定、極座標 | [▶ 07:43](https://youtu.be/oGqQnIOT0uw?t=463) | —（課本未處理） |
| 分離變數、Bessel 方程 | [▶ 17:12](https://youtu.be/oGqQnIOT0uw?t=1032) | — |
| TM 主邊界條件 | [▶ 42:53](https://youtu.be/oGqQnIOT0uw?t=2573) | — |

---

## 1. 勘誤與思考問題

[▶ 00:00](https://youtu.be/oGqQnIOT0uw?t=0)

**勘誤：第 125 集（教學影片 9-1）`35:50`–`36:10`**（[▶ 00:00](https://youtu.be/oGqQnIOT0uw?t=0)–[▶ 02:03](https://youtu.be/oGqQnIOT0uw?t=123)）：講到 TE 型、長方形橫截面的邊界條件「磁場垂直管壁的分量在管壁上要為零」時，寫了 $\vec{B}_T$ 的式子再取垂直分量。TE 型 $B_z \ne 0$，但 $B_z$ 是平行管壁的分量；而大括號裡明明寫的是 $\vec{B}$ 的**橫向**分量，橫向分量怎麼會有縱向分量呢？所以那一項不應該有，打叉刪掉。一位學生下課來問，講者當時沒意識到他問什麼，回去才想到，「我必須承認他的質疑是有道理的」。（講者說忘了是哪位學生。）

**思考問題：第 127 集（9-3）的 TE₀₀ 論證**（[▶ 02:03](https://youtu.be/oGqQnIOT0uw?t=123)–[▶ 03:03](https://youtu.be/oGqQnIOT0uw?t=183)）：上週依 Griffiths Prob. 9.28 的提示論證 TE₀₀ 模其實就是 TEM，而將來會證明 TEM 不存在，所以 TE₀₀ 也不存在。論證時畫的橫截面是長方形——請回去想想：整個推導論證是否也適用於任何其他形狀的橫截面？（上次該給沒給，這次補給。）講到圓柱形時又提一次：橫截面正圓、單連通、仍是中空的，TE₀₀ 模存不存在？上次的論證適用嗎？（[▶ 08:13](https://youtu.be/oGqQnIOT0uw?t=493)）

---

## 2. 複習：長方形波導管的 TM 與 TE 模

[▶ 03:03](https://youtu.be/oGqQnIOT0uw?t=183)

**共同部分**（[▶ 03:03](https://youtu.be/oGqQnIOT0uw?t=183)–[▶ 04:35](https://youtu.be/oGqQnIOT0uw?t=275)）：

$$
k_x = \frac{m\pi}{a},\quad k_y = \frac{n\pi}{b},\quad k_T^2 = k_x^2 + k_y^2 > 0,\quad k_z^2 = \omega^2\epsilon\mu - k_T^2
$$

橫向場的表達式把 $k_T^2$ 除在分母，所以一定要大於零。要沿 $z$ 方向有電磁行波，$k_z^2$ 必須是正實數，$k_z$ 才是實數；$k_z^2$ 若為負，$k_z$ 是純虛數，沒有振盪、沒有行波，只是衰減——這會引出**截止頻率**的概念，接下來會講。

**模的起點**（[▶ 04:35](https://youtu.be/oGqQnIOT0uw?t=275)、[▶ 07:12](https://youtu.be/oGqQnIOT0uw?t=432)）：
- TM$_{mn}$：$m$、$n$ 從 1 開始（TM₁₁），任何一個為零都不行。
- TE$_{mn}$：從 10 或 01 開始，其中一個可以是零；兩個都是零（TE₀₀）上次論證了不存在。

**完整解**（[▶ 05:06](https://youtu.be/oGqQnIOT0uw?t=306)–[▶ 07:12](https://youtu.be/oGqQnIOT0uw?t=432)）：這次把 $e^{i\left(k_zz - \omega t\right)}$ 補回去寫成完整的解；最後的物理解是整個括號取實部，否則仍停留在複數表示式裡。TM 模 $B_z = 0$，列出 $E_z$、$E_x$、$E_y$、$B_x$、$B_y$；TE 模 $E_z = 0$，列出 $B_z$、$E_x$、$E_y$、$B_x$、$B_y$（見第 126、127 集）。養成好習慣：回去驗證解是否滿足四個 Maxwell 方程，交給學生。

接下來先不急著講截止頻率，先把中空圓柱形波導管的 TM、TE 模解一遍（[▶ 07:43](https://youtu.be/oGqQnIOT0uw?t=463)）。

---

## 3. 中空圓柱形波導管的設定

[▶ 07:43](https://youtu.be/oGqQnIOT0uw?t=463)

**幾何**（[▶ 07:43](https://youtu.be/oGqQnIOT0uw?t=463)、[▶ 08:13](https://youtu.be/oGqQnIOT0uw?t=493)）：圓柱體當然是軸線型的；中空圓柱形，所以橫截面是正圓，而且是**單連通**區域。

**三部曲一模一樣**（[▶ 12:36](https://youtu.be/oGqQnIOT0uw?t=756)–[▶ 13:38](https://youtu.be/oGqQnIOT0uw?t=818)）：以前的三部曲適用於任何形狀的橫截面（第 125 集）：
1. 解 $W$ 的二維 Helmholtz 方程（TM：$W = E_z$；TE：$W = B_z$）；
2. 代公式得橫向場；
3. 代主要邊界條件以及其他邊界條件（TM：$E_z = 0$；TE：$\frac{\partial B_z}{\partial n} = 0$）。

**【課堂討論】**（[▶ 14:09](https://youtu.be/oGqQnIOT0uw?t=849)–[▶ 15:10](https://youtu.be/oGqQnIOT0uw?t=910)）學生指出板書電場部分寫錯：TM 型的 $\vec{E}_T$ 直接取橫向平面中的梯度，$\vec{B}_T$ 才有外積；TE 型正好顛倒。「你很銳利哦，很好，非常好，這可以加分的。」正確的是（第 124 集）：

$$
\text{TM：}\ \vec{E}_T = \frac{ik_z}{k_T^2}\nabla_TE_z,\quad \vec{B}_T = \frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_z\times\nabla_TE_z;\qquad
\text{TE：}\ \vec{B}_T = \frac{ik_z}{k_T^2}\nabla_TB_z,\quad \vec{E}_T = -\frac{i\omega}{k_T^2}\vec{e}_z\times\nabla_TB_z
$$

**極座標**（[▶ 15:10](https://youtu.be/oGqQnIOT0uw?t=910)–[▶ 16:41](https://youtu.be/oGqQnIOT0uw?t=1001)）：唯一不同的是橫截面是正圓，所以依系統的幾何形狀與對稱性，在 $xy$ 平面選平面極座標：$s = \sqrt{x^2 + y^2}$、$\phi = \arctan\frac{y}{x}$。

$$
\nabla_T^2 = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2}{\partial\phi^2},\qquad
\nabla_T = \vec{e}_s\frac{\partial}{\partial s} + \vec{e}_\phi\frac{1}{s}\frac{\partial}{\partial\phi}
$$

【口頭】量綱檢查：Laplace 算符每一項的量綱都是 $\frac{1}{\text{長度}^2}$；$\nabla_T$ 每一項是 $\frac{1}{\text{長度}}$（[▶ 16:41](https://youtu.be/oGqQnIOT0uw?t=1001)）。

---

## 4. 第一部曲：平面極座標的分離變數

[▶ 17:12](https://youtu.be/oGqQnIOT0uw?t=1032)

有經驗的話一定知道這一樣可以變數分離；第二、三部曲一樣，會講得很快（[▶ 16:41](https://youtu.be/oGqQnIOT0uw?t=1001)、[▶ 17:12](https://youtu.be/oGqQnIOT0uw?t=1032)）。

**Step 1：拆解**（[▶ 18:25](https://youtu.be/oGqQnIOT0uw?t=1105)、[▶ 18:59](https://youtu.be/oGqQnIOT0uw?t=1139)）：$W\left(s, \phi\right) = R\left(s\right)\Phi\left(\phi\right)$ 代回 Helmholtz 方程；對 $s$ 偏微只動到 $R$，對 $\phi$ 偏微只動到 $\Phi$：

$$
\frac{\Phi}{s}\frac{d}{ds}\left(s\frac{dR}{ds}\right) + \frac{R}{s^2}\frac{d^2\Phi}{d\phi^2} + k_T^2R\Phi = 0
$$

**Step 2：分離**（[▶ 19:45](https://youtu.be/oGqQnIOT0uw?t=1185)–[▶ 21:47](https://youtu.be/oGqQnIOT0uw?t=1307)）：右側是零，兩側同除以 $R\Phi$，再同乘 $s^2$，把 $\Phi$ 那項搬到右邊：

$$
\frac{s}{R}\frac{d}{ds}\left(s\frac{dR}{ds}\right) + k_T^2s^2 = -\frac{1}{\Phi}\frac{d^2\Phi}{d\phi^2}
$$

**Step 3：兩邊都是常數**（[▶ 21:47](https://youtu.be/oGqQnIOT0uw?t=1307)–[▶ 24:13](https://youtu.be/oGqQnIOT0uw?t=1453)）：左側只牽涉 $s$ 與 $R\left(s\right)$，右側只牽涉 $\phi$ 與 $\Phi\left(\phi\right)$；$s$、$\phi$ 是平面極座標中兩個可以相互獨立任意取值的自變數，等式又總要成立，唯一可能是兩邊都是常數且相等，叫 $C$：

$$
\frac{d^2\Phi}{d\phi^2} = -C\,\Phi,\qquad
s\frac{d}{ds}\left(s\frac{dR}{ds}\right) + \left(k_T^2s^2 - C\right)R = 0
$$

---

## 5. 角度部分：分離常數必須是 n²

[▶ 24:13](https://youtu.be/oGqQnIOT0uw?t=1453)

$C$ 可以是正、零或負，要判斷。$\Phi$ 的方程比較好講，先講（[▶ 24:13](https://youtu.be/oGqQnIOT0uw?t=1453)）。

**$\phi$ 角有幾何意義**（[▶ 24:45](https://youtu.be/oGqQnIOT0uw?t=1485)–[▶ 26:49](https://youtu.be/oGqQnIOT0uw?t=1609)）：$\phi$ 是 $xy$ 平面中那一點和原點連線與 $x$ 軸的夾角。$\phi$ 變化 $2\pi$ 的整數倍是同一個角度，所以 $\left(s, \phi\right)$ 和 $\left(s, \phi + 2\pi\right)$ 是同一個點。解要符合這個幾何意義，勢必要求

$$
\Phi\left(\phi + 2\pi\right) = \Phi\left(\phi\right)
$$

**一步到位**（[▶ 26:49](https://youtu.be/oGqQnIOT0uw?t=1609)、[▶ 30:21](https://youtu.be/oGqQnIOT0uw?t=1821)–[▶ 31:57](https://youtu.be/oGqQnIOT0uw?t=1917)）：把握這一點，馬上判斷 $C$ 必須是正實數，而且是某個整數的平方 $n^2$：

- $C = n^2$：解 $A\cos n\phi + B\sin n\phi$，可合併寫成 $A'\cos\left[n\left(\phi - \phi_0\right)\right]$（用 $\sin$ 也可以，$\sin$ 與 $\cos$ 差 $\frac{\pi}{2}$ 的相位角），$n$ 是整數就滿足週期要求。
- $C < 0$：$-C > 0$，解是 $e^{\pm\sqrt{-C}\phi}$，沒辦法滿足週期要求，不對。
- $n = 0$ 看起來可以（見下）。

**整理**（[▶ 32:46](https://youtu.be/oGqQnIOT0uw?t=1966)–[▶ 33:46](https://youtu.be/oGqQnIOT0uw?t=2026)）：永遠可以重新選 $xy$ 平面中 $x$、$y$ 軸的方向，不失一般性讓 $\phi_0 = 0$（「寫它幹什麼，好麻煩」）：

$$
\Phi\left(\phi\right) = A'\cos n\phi,\qquad n = 0, 1, 2, \ldots
$$

- $n = 0$：$\cos 0 = 1$，$\Phi$ 是常數，滿足週期要求，可以。
- 係數不要是零（零解）。
- $n$ 為負整數那一系列給的是線性相關解，只取一個系列就行。

---

## 6. 徑向部分：整數階 Bessel 方程

[▶ 35:44](https://youtu.be/oGqQnIOT0uw?t=2144)

**Step 1**（[▶ 35:44](https://youtu.be/oGqQnIOT0uw?t=2144)、[▶ 36:14](https://youtu.be/oGqQnIOT0uw?t=2174)）：$C = n^2$ 代入徑向方程，展開整理：

$$
s^2\frac{d^2R}{ds^2} + s\frac{dR}{ds} + \left(k_T^2s^2 - n^2\right)R = 0
$$

各位在物理數學（一）應該遇過：這是**整數階 Bessel 函數**所滿足的方程，叫**整數階 Bessel 方程**。（令 $x = k_Ts$ 即化成標準形 $x^2R'' + xR' + \left(x^2 - n^2\right)R = 0$。）

**Bessel 方程與整數階**（[▶ 37:33](https://youtu.be/oGqQnIOT0uw?t=2253)–[▶ 38:34](https://youtu.be/oGqQnIOT0uw?t=2314)）：一般 Bessel 方程那個常數是正實數，不一定是整數的平方；剛好是整數的平方時相對特殊，特別稱為整數階 Bessel 方程。Bessel 方程是比較廣義的特殊函數方程。

**兩組線性獨立解**（[▶ 38:34](https://youtu.be/oGqQnIOT0uw?t=2314)–[▶ 39:06](https://youtu.be/oGqQnIOT0uw?t=2346)）：二階線性常微分方程有兩組線性獨立解，都叫整數階 Bessel 函數：
- **第一類** $J_n\left(k_Ts\right)$：在 $s = 0$ 不發散，是有限值；
- **第二類** $N_n\left(k_Ts\right)$（Neumann 函數）：在 $s = 0$ 數值發散。

$n = 0, 1, 2, 3, \ldots$ 一直上去。（第二類的符號 $N_n$ 是依慣例補上的，字幕未念出符號名。）

**捨棄第二類**（[▶ 39:06](https://youtu.be/oGqQnIOT0uw?t=2346)–[▶ 40:38](https://youtu.be/oGqQnIOT0uw?t=2438)）：現在是**中空**的，橫截面裡整個空間是單連通區域，都可以沿 $z$ 方向傳播電磁行波（TE、TM 隨便），所以會遇到 $s = 0$——剛好在 $z$ 軸上的點。後見之明：物理量（電場、磁場的任何分量）不發散，所以物理上不能取第二類解：

$$
\boxed{W\left(s, \phi\right) = D\,J_n\left(k_Ts\right)\cos n\phi,\qquad n = 0, 1, 2, \ldots,\quad D \ne 0}
$$

TM 型 $W = E_z$，TE 型 $W = B_z$。

> 以下**不是逐字稿內容**，是推論的補充：若是**同軸電纜**（橫截面是圓環、非單連通），$z$ 軸不在場的區域內，第二類解 $N_n$ 就不能捨棄——這也是講者強調「中空、單連通」的原因。

---

## 7. TM 型：主邊界條件 Jₙ(k_T b) = 0

[▶ 42:53](https://youtu.be/oGqQnIOT0uw?t=2573)

**分道揚鑣**（[▶ 42:53](https://youtu.be/oGqQnIOT0uw?t=2573)–[▶ 45:53](https://youtu.be/oGqQnIOT0uw?t=2753)）：第一部曲求解完畢，和長方形一樣通常先跳到第三部曲，代**主要的**（不是全部的）邊界條件；TM 走 TM 的路、TE 走 TE 的路。先講 TM——TE 先天上比較麻煩，先簡單後麻煩。主要邊界條件解決後，別的邊界條件到最後還要再檢查（養成良好習慣）。

**為什麼是 $E_z = 0$**（[▶ 46:23](https://youtu.be/oGqQnIOT0uw?t=2783)–[▶ 47:30](https://youtu.be/oGqQnIOT0uw?t=2850)）：管壁是理想導體，電場平行管壁的分量在管壁上為零。橫截面正圓、半徑 $b$（不要和長方形的邊長 $b$ 搞混），$\vec{e}_z$ 垂直黑板，$E_z$ 平行管壁，在管壁上處處為零：

$$
E_z\left(s = b, \phi\right) = 0\quad\left(0 \le \phi < 2\pi\right)
$$

**代入**（[▶ 48:41](https://youtu.be/oGqQnIOT0uw?t=2921)–[▶ 49:42](https://youtu.be/oGqQnIOT0uw?t=2982)）：$DJ_n\left(k_Tb\right)\cos n\phi = 0$ 對任何 $\phi$ 都要成立；$D$ 不可以是零（零解），所以任務落在 $J_n$ 身上：

$$
J_n\left(k_Tb\right) = 0
$$

$k_Tb$ 必須是 $n$ 階 Bessel 函數某一個零點的 $x$ 值。

**Bessel 函數的零點**（[▶ 49:42](https://youtu.be/oGqQnIOT0uw?t=2982)–[▶ 51:46](https://youtu.be/oGqQnIOT0uw?t=3106)）：$J_n\left(x\right)$ 的定義域 $x \ge 0$。函數曲線是振盪型的，一方面振盪、一方面振幅越來越小——物理數學教科書或任何普通的物理數學手冊都有，這是非常重要、常見的特殊函數，性質要記住。和 $\sin$、$\cos$ 很像，在正負之間振盪；但 $\sin$、$\cos$ 的振幅不變，Bessel 函數的振幅隨 $x$ 增加而衰減（講者口述「以 $\frac{1}{x}$ 的方式衰減」）。不管怎樣，有**無窮多個零點**，依 $x$ 從小到大排列：第一個零點、第二個零點……

**結果**（[▶ 51:46](https://youtu.be/oGqQnIOT0uw?t=3106)、[▶ 53:58](https://youtu.be/oGqQnIOT0uw?t=3238)）：$k_Tb$ 等於 $J_n$ 的某一個零點——也許是第 $m$ 個（或第 $l$ 個），記 $x_{nm}$：

$$
k_T = \frac{x_{nm}}{b},\qquad J_n\left(x_{nm}\right) = 0
$$

下節課接著講。

> 以下**不是逐字稿內容**，是推論的補充：
> - Bessel 函數大 $x$ 的標準漸近式是 $J_n\left(x\right) \approx \sqrt{\frac{2}{\pi x}}\cos\left(x - \frac{n\pi}{2} - \frac{\pi}{4}\right)$，振幅以 $\frac{1}{\sqrt{x}}$（而不是 $\frac{1}{x}$）的方式衰減；講者口述的「$\frac{1}{x}$」應是口誤或簡略說法。
> - 前幾個零點：$x_{01} \approx 2.405$、$x_{11} \approx 3.832$、$x_{21} \approx 5.136$、$x_{02} \approx 5.520$。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 第 125 集勘誤 | TE 的 $\vec{B}_T$ 大括號內不該有 $B_z$ 項 | 橫向分量沒有縱向項 |
| 長方形複習 | $k_z^2 = \omega^2\epsilon\mu - k_T^2 > 0$ 才有行波 | 引出截止頻率 |
| 模的起點 | TM 從 11；TE 從 10、01（無 TE₀₀） | |
| 極座標算符 | $\nabla_T^2 = \frac{1}{s}\partial_s\left(s\partial_s\right) + \frac{1}{s^2}\partial_\phi^2$ | 量綱 $1/\text{長度}^2$ |
| 分離 | $W = R\left(s\right)\Phi\left(\phi\right)$，乘 $s^2$ 後兩邊為常數 $C$ | |
| 角度 | $C = n^2$，$\Phi = \cos n\phi$，$n = 0, 1, 2, \ldots$ | $\phi$ 加 $2\pi$ 是同一點 |
| 徑向 | $s^2R'' + sR' + \left(k_T^2s^2 - n^2\right)R = 0$ | 整數階 Bessel 方程 |
| 捨棄 $N_n$ | $W = DJ_n\left(k_Ts\right)\cos n\phi$ | 中空、單連通；軸上不發散 |
| TM 主邊界條件 | $J_n\left(k_Tb\right) = 0$ ⇒ $k_T = x_{nm}/b$ | $E_z$ 平行管壁 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| TM 的橫向場與其餘邊界條件；TE 的 $J_n'\left(k_Tb\right) = 0$ | 第 129 集（中空圓柱形波導管（續）） |
| 截止頻率、「最低」模 | 之後講截止頻率時 |
| TE₀₀ 論證是否適用正圓（思考問題） | 待講 |

---

## 附：本集一句話總結

> **中空圓柱形波導管的求解三部曲和長方形一樣，只是在平面極座標中分離變數：$\phi$ 角加 $2\pi$ 是同一點，使分離常數必為 $n^2$、$\Phi = \cos n\phi$；徑向滿足整數階 Bessel 方程，因 $z$ 軸上物理量不發散而只取 $J_n$，故 $W = DJ_n\left(k_Ts\right)\cos n\phi$，TM 型的主邊界條件 $E_z\left(b, \phi\right) = 0$ 要求 $k_Tb$ 為 $J_n$ 的零點。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」10-1 錄影逐字稿（whisper large-v3-turbo，54:59）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5 整理。*
