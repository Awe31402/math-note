---
course: 電磁學（三）（中興大學物理系）
episode: 144
lecture: 電磁學（三）15-2 電偶極輻射（續）
date: 2022-01-07（YouTube 上傳日）
video: https://youtu.be/NHB072ozIsI
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.2（pp. 467–471，Eqs. 11.12–11.17 與 Eq. 11.18 前的 ∇V、∂A/∂t 計算）（PDF pp. 486–490）
---

# 第 144 集 · 電磁學（三）15-2：電偶極輻射（續）——純量勢丟掉 $1/r^2$ 項、向量勢分子分母的泰勒展開（學生抓到漏掉的 2）、積分拆半與變數變換、八項兩兩相消、輻射區的 $\vec{A}$、改用球座標（軸對稱）、$\nabla\phi$ 與 $\partial_t\vec{A}$ [▶ 影片](https://youtu.be/NHB072ozIsI)

← 上一集：[143（電偶極輻射）](143-electric-dipole-radiation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[145（電偶極輻射（再續））](145-electric-dipole-radiation-3.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 144 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（45:00，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`08:28`–`11:28`（「谢谢大家／请不吝点赞…／词曲 李宗盛／字幕志愿者…」）、`15:36` 句尾至 `17:17`（「請多連結尾／准备／好…」）、`26:43` 句尾至`29:16`（「优优独播剧场…」）、`32:17` 句尾至 `33:07`、`35:42` 句尾至 `38:28`（「蟹肉／谢谢观看／加油／好」）、`41:33` 句尾至 `42:06`（「있으면 Si sacan／四向 三向」）、`43:17`。這些時段講者在寫板書，沒有內容可還原；板書公式依前後文與 Griffiths §11.1.2 補出並標明。其餘：**場點距離 $r$ 幾乎都被聽成「二／2」**——「$1/r^2$」→ 二平方分之一、「$1/r$」→ 二分之一、「$t - r/c$」→ t 減 c 分之 2、「$\phi\left(\vec{r}, t\right)$」→ Fee of R7、「$\partial/\partial r$」→ 对二曲偏为分；「近似」→ 做鏡子（推定）；「純量勢」→ 纯量式／纯亮式／存量；「向量勢」→ 向量式；「後見之明」→ 后见之名；「電偶極」→ 电偶级／电欧极／电钮机；「場點」→ 长点；「泰勒展開」→ 菜类展开；「和角公式」→ 和差化机（講者口誤或聽錯，實際用的是 $\sin\left(\alpha + \delta\right)$ 和角公式）；「線度」→ 限度；「積分積掉」→ 积分基调；「負號」→ 符号；「上下限」→ 上下线；「被積函數」→ 背积函数；「三角函數」→ G函数（推定）；「$s/2$」→ 2S／1分之1s（推定）；「乘在一起／乘進去」→ 存在一起／沉进去；「$4\pi$」→ 四开／四拍；「沒希望」→ 能希望（推定）；「輻射場」→ 辐射厂；「球座標系」→ 求坐标系／求作标系；「子午面」→ 子五面；「方位角 $\varphi$」→ C角度／P角度／V方向；「偏微分」→ 偏尾分／篇围／片围／偏尾酸；「連鎖律」→ 连锁率；「$\partial/\partial t$」→ 对HT的偏尾；「倒簡單」→ 道简单；「輻射電場」→ 辐射键长／辐射电厂。

> 接續第 143 集。純量勢最後一步：$\phi$ 裡的 $1/r^2$ 項再取梯度只會更快衰減，對輻射無貢獻，丟掉，只留 $\phi \approx -\frac{p_0\omega\cos\theta}{4\pi\epsilon_0 cr}\sin\left[\omega\left(t - r/c\right)\right]$。向量勢 $\vec{A} = -\frac{\mu_0q_0\omega}{4\pi}\vec{e}_z\int_{-s/2}^{s/2}\frac{\sin\left[\omega\left(t - \mathscr{R}/c\right)\right]}{\mathscr{R}}dz'$ 硬算不好算，在輻射區把分母、分子分別泰勒展開（學生抓到交叉項漏了一個 2）。積分拆成 $\left[0, s/2\right]$ 與 $\left[-s/2, 0\right]$，後者換 $z' \to -z'$，兩積分合併後乘出八項、四項兩兩相消；存活項中 $1/r^2$ 的再丟掉，剩下的被積函數與 $z'$ 無關，積分只乘上 $s/2$，得 $\vec{A} \approx -\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - r/c\right)\right]\vec{e}_z$。問題對 $z$ 軸有軸對稱，改用球座標：$\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$；$\phi$、$\vec{A}$ 都與方位角 $\varphi$ 無關，所以場也會如此。最後開始算 $\vec{E} = -\nabla\phi - \partial_t\vec{A}$：$\partial_r$ 打到 $\sin$ 裡的 $r$ 那一項（連鎖律出 $\omega/c$）**不可以漏掉**；$\partial_t\vec{A}$ 很簡單。下節課寫出輻射電場與磁場。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 純量勢：丟掉 1/r² 項](#1-純量勢丟掉-1r²-項)
- [2. 向量勢：分母與分子的展開](#2-向量勢分母與分子的展開)
- [3. 積分拆半、八項相消、得到 A](#3-積分拆半八項相消得到-a)
- [4. 改用球座標：軸對稱](#4-改用球座標軸對稱)
- [5. 開始算 E：∇φ 與 ∂A/∂t](#5-開始算-eφ-與-at)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| $\phi$ 丟 $1/r^2$ 項 | [▶ 00:00](https://youtu.be/NHB072ozIsI?t=0) | Eq. 11.12 → 11.14（p. 469） |
| $\vec{A}$ 的展開 | [▶ 02:05](https://youtu.be/NHB072ozIsI?t=125) | Eq. 11.16（p. 469） |
| 輻射區的 $\vec{A}$ | [▶ 11:58](https://youtu.be/NHB072ozIsI?t=718) | Eq. 11.17（p. 470） |
| 球座標、軸對稱 | [▶ 29:46](https://youtu.be/NHB072ozIsI?t=1786) | p. 470 |
| $\nabla\phi$、$\partial_t\vec{A}$ | [▶ 38:28](https://youtu.be/NHB072ozIsI?t=2308) | p. 470（Eq. 11.18 前） |

本集都在輻射區 $s \ll \lambda \ll r$ 計算（$\lambda \sim c/\omega$），全程 Lorenz 規範。

---

## 1. 純量勢：丟掉 1/r² 項

[▶ 00:00](https://youtu.be/NHB072ozIsI?t=0)

上一集把 $\phi$ 的分子分母用兩個小參數泰勒展開，把 $s$ 和 $q_0$ 乘在一起變成 $p_0 = q_0s$，整理成兩項（[▶ 00:32](https://youtu.be/NHB072ozIsI?t=32)）：

$$
\phi\left(\vec{r}, t\right) \approx \frac{p_0\cos\theta}{4\pi\epsilon_0}\left[\frac{1}{r^2}\cos\left[\omega\left(t - \frac{r}{c}\right)\right] - \frac{\omega}{cr}\sin\left[\omega\left(t - \frac{r}{c}\right)\right]\right]
$$

「哎呀，這邊還有一個 $1/r^2$，該扔掉的東西沒有扔乾淨。」後見之明：它對電磁輻射沒有貢獻，只留 $1/r$ 那一項（[▶ 01:04](https://youtu.be/NHB072ozIsI?t=64)–[▶ 02:05](https://youtu.be/NHB072ozIsI?t=125)）：

$$
\phi\left(\vec{r}, t\right) \approx -\frac{p_0\omega\cos\theta}{4\pi\epsilon_0c}\frac{1}{r}\sin\left[\omega\left(t - \frac{r}{c}\right)\right]
$$

**為什麼可以丟**：輻射電場要對 $\phi$ 取負梯度。連 $1/r$ 那項取梯度都有一部分會變成 $1/r^2$、不是輻射電場；本來就是 $1/r^2$ 的那項更應該扔掉。

---

## 2. 向量勢：分母與分子的展開

[▶ 02:05](https://youtu.be/NHB072ozIsI?t=125)

**Step 1：出發點**（[▶ 02:05](https://youtu.be/NHB072ozIsI?t=125)–[▶ 02:37](https://youtu.be/NHB072ozIsI?t=157)）：第一節課（第 143 集）得到 $J_z$ 含矩形函數 $j_z\left(z\right)$（$\left|z\right| < s/2$ 為 1、其餘為 0）；$\delta\left(x'\right)\delta\left(y'\right)$ 把兩個積分做掉：

$$
\vec{A}\left(\vec{r}, t\right) = -\frac{\mu_0q_0\omega}{4\pi}\vec{e}_z\int_{-s/2}^{s/2}\frac{\sin\left[\omega\left(t - \frac{1}{c}\left|\vec{r} - z'\vec{e}_z\right|\right)\right]}{\left|\vec{r} - z'\vec{e}_z\right|}dz'
$$

硬算不好算。場點放在輻射區，分母、分子各自泰勒展開。

**Step 2：距離平方**：

$$
\left|\vec{r} - z'\vec{e}_z\right|^2 = r^2 - 2rz'\cos\theta + z'^2
$$

【課堂討論】（[▶ 03:09](https://youtu.be/NHB072ozIsI?t=189)–[▶ 04:44](https://youtu.be/NHB072ozIsI?t=284)）講者正要講快一點時，一位學生指出：中間應該是**減 2**。講者：「對對對，你說的對，因為交叉項有兩項長得一模一樣，所以這邊有減 2。」並當場改正分母的式子。

**Step 3：分母**（[▶ 04:13](https://youtu.be/NHB072ozIsI?t=253)–[▶ 04:44](https://youtu.be/NHB072ozIsI?t=284)）：$-\frac{1}{2}$ 次方乘過來，負負得正，$\frac{1}{2}$ 和 2 消掉：

$$
\frac{1}{\left|\vec{r} - z'\vec{e}_z\right|} = \frac{1}{r}\left(1 - \frac{2z'\cos\theta}{r} + \cdots\right)^{-1/2} \approx \frac{1}{r}\left(1 + \frac{z'\cos\theta}{r}\right)
$$

**Step 4：分子 $\sin$ 括號裡的距離**（[▶ 04:44](https://youtu.be/NHB072ozIsI?t=284)–[▶ 05:46](https://youtu.be/NHB072ozIsI?t=346)）：這裡沒漏掉 2；現在是 $+\frac{1}{2}$ 次方：

$$
\left|\vec{r} - z'\vec{e}_z\right| \approx r\left(1 - \frac{z'\cos\theta}{r}\right) = r - z'\cos\theta
$$

點點點都是後見之明扔掉的高階項。

**Step 5：代進 $\sin$**（[▶ 05:46](https://youtu.be/NHB072ozIsI?t=346)–[▶ 06:48](https://youtu.be/NHB072ozIsI?t=408)）：令

$$
\alpha \equiv \omega\left(t - \frac{r}{c}\right),\qquad \delta \equiv \frac{\omega z'\cos\theta}{c}
$$

則 $\sin\left[\omega\left(t - \frac{r - z'\cos\theta}{c}\right)\right] = \sin\left(\alpha + \delta\right) = \sin\alpha\cos\delta + \cos\alpha\sin\delta$。

**Step 6：$\delta$ 是小參數**（[▶ 06:48](https://youtu.be/NHB072ozIsI?t=408)–[▶ 07:48](https://youtu.be/NHB072ozIsI?t=468)）：$z'$ 只在 $\left[-s/2, s/2\right]$ 積分，比 $s$ 還小；$s$ 是電偶極的線度，三個長度尺度中最短（要近似理想電偶極）；分母的 $c/\omega$ 是電磁波波長的尺度。所以 $\delta \sim s/\lambda \ll 1$：
- $\cos\delta = 1 - \frac{\delta^2}{2!} + \cdots \approx 1$（後見之明連平方項都忽略）
- $\sin\delta = \delta - \frac{\delta^3}{3!} + \cdots \approx \delta$（只取一次方項）

$$
\sin\left(\alpha + \delta\right) \approx \sin\alpha + \frac{\omega z'\cos\theta}{c}\cos\alpha
$$

（把 $\frac{\omega z'\cos\theta}{c}$ 寫在 $\cos$ 前面，看得比較清楚，否則會弄錯。）

---

## 3. 積分拆半、八項相消、得到 A

[▶ 11:58](https://youtu.be/NHB072ozIsI?t=718)

**Step 1：拆成兩半**（[▶ 11:58](https://youtu.be/NHB072ozIsI?t=718)–[▶ 13:33](https://youtu.be/NHB072ozIsI?t=813)）：小技巧——積分故意拆成 $\left[0, s/2\right]$ 與 $\left[-s/2, 0\right]$。後者做變數變換 $z' \to -z'$：被積函數裡的 $z'$ 變 $-z'$（減號變加號），上下限變成從 $s/2$ 到 0，出一個負號；把上下限顛倒，負號又不見：

$$
\int_{-s/2}^{s/2}f\left(z'\right)dz' = \int_0^{s/2}\left[f\left(z'\right) + f\left(-z'\right)\right]dz'
$$

**Step 2：第二個積分比照辦理**（[▶ 13:33](https://youtu.be/NHB072ozIsI?t=813)–[▶ 15:06](https://youtu.be/NHB072ozIsI?t=906)、[▶ 17:47](https://youtu.be/NHB072ozIsI?t=1067)–[▶ 19:17](https://youtu.be/NHB072ozIsI?t=1157)）：黑板最右邊處理好 $f\left(z'\right)$ 的分子分母；$f\left(-z'\right)$ 只要把 $z'$ 前面多加一個負號：

$$
f\left(\pm z'\right) \approx \frac{1}{r}\left(1 \pm \frac{z'\cos\theta}{r}\right)\left(\sin\alpha \pm \frac{\omega z'\cos\theta}{c}\cos\alpha\right)
$$

講者順便更正：上一塊黑板 $q$ 的右下角忘了寫 0，補上就行（[▶ 14:36](https://youtu.be/NHB072ozIsI?t=876)、[▶ 20:17](https://youtu.be/NHB072ozIsI?t=1217)）。

**Step 3：八項兩兩相消**（[▶ 19:17](https://youtu.be/NHB072ozIsI?t=1157)–[▶ 23:22](https://youtu.be/NHB072ozIsI?t=1402)）：兩個括號各兩項，乘出來每個積分四項、共八項。帶 $z'$ 一次方的項正負相反、兩兩相消；存活的四項兩兩相同，「何必寫兩次呢，乘以 2」，2 和 $4\pi$ 消成 $2\pi$。過程中講者又發現漏了分母的 $c$，補上（[▶ 21:49](https://youtu.be/NHB072ozIsI?t=1309)）：

$$
f\left(z'\right) + f\left(-z'\right) \approx \frac{2}{r}\sin\alpha + \frac{2\omega z'^2\cos^2\theta}{cr^2}\cos\alpha
$$

**Step 4：再丟 $1/r^2$ 項**（[▶ 23:56](https://youtu.be/NHB072ozIsI?t=1436)–[▶ 24:32](https://youtu.be/NHB072ozIsI?t=1472)）：「又來了，$1/r^2$，沒希望貢獻到輻射場了」，後見之明省略。

**Step 5：積分**（[▶ 24:32](https://youtu.be/NHB072ozIsI?t=1472)–[▶ 26:43](https://youtu.be/NHB072ozIsI?t=1603)）：剩下的被積函數裡沒有任何東西跟 $z'$ 有關，等於常數，拿出去，積分只多乘一個 $\frac{s}{2}$：

$$
\vec{A}\left(\vec{r}, t\right) \approx -\frac{\mu_0q_0\omega}{4\pi}\vec{e}_z\cdot\frac{2}{r}\sin\alpha\cdot\frac{s}{2}
= -\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_z
$$

$s$ 已經和 $q_0$ 乘在一起變成 $p_0$，表面上看不到了；負號還在。

【口頭】計算過程中一路找小參數、一路做泰勒展開；一路上看起來沒希望貢獻到輻射場的項通通隨手扔掉，最後發現還沒扔乾淨的也扔掉。

【課本補充】Griffiths（Eq. 11.17）更直接：積分本身已帶一個因子 $d$（本集的 $s$），保留到 $d$ 的一次方時，可把被積函數換成它在中心 $z' = 0$ 的值。結果相同。課本也指出 Eq. 11.17 只用到近似 1、2（$d \ll r$、$d \ll \lambda$），**沒有用到**近似 3（$r \gg \lambda$）。

> 以下**不是逐字稿內容**，是依上式推論的說明：講者丟掉的 $\frac{\omega z'^2\cos^2\theta}{cr^2}$ 項，積分後正比於 $\frac{\omega s^3}{cr^2}$，比保留項多了 $\frac{s^2}{\lambda r}$ 量級的小因子，所以既是 $1/r^2$ 項、也是 $s$ 的高階項，和 Griffiths「只留 $d$ 的一次方」一致。

---

## 4. 改用球座標：軸對稱

[▶ 29:46](https://youtu.be/NHB072ozIsI?t=1786)

**$\vec{A}$ 沿 $z$ 方向**（[▶ 29:46](https://youtu.be/NHB072ozIsI?t=1786)–[▶ 30:16](https://youtu.be/NHB072ozIsI?t=1816)）：因為 $\vec{J}$ 沿 $z$ 方向，又用 Lorenz 規範的 $\vec{A}$ 表達式。

**軸對稱**（[▶ 30:16](https://youtu.be/NHB072ozIsI?t=1816)–[▶ 30:46](https://youtu.be/NHB072ozIsI?t=1846)）：這個電偶極輻射問題繞著 $z$ 軸轉圈不變。後見之明：用球座標的變數與單位向量重寫 $\vec{A}$ 比較方便。

**$\vec{e}_z$ 的分解**（[▶ 30:46](https://youtu.be/NHB072ozIsI?t=1846)–[▶ 32:17](https://youtu.be/NHB072ozIsI?t=1937)）：可用代數方法，也可用幾何法：畫出三維圖，從側面看**子午面**（含 $z$ 軸與場點的平面），$\vec{e}_r$、$\vec{e}_\theta$ 都在這個面內，$\vec{e}_z$ 沒有 $\vec{e}_\varphi$ 方向的分量：

$$
\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta
$$

**Step 1：代入**（[▶ 33:37](https://youtu.be/NHB072ozIsI?t=2017)–[▶ 34:41](https://youtu.be/NHB072ozIsI?t=2081)）：

$$
\vec{A}\left(\vec{r}, t\right) \approx -\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - \frac{r}{c}\right)\right]\left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right)
$$

包括負號的這一串乘 $\cos\theta$ 是 $A_r$；乘 $\sin\theta$ 時負負得正，是 $A_\theta$；$A_\varphi = 0$。

**Step 2：與方位角無關**（[▶ 34:41](https://youtu.be/NHB072ozIsI?t=2081)–[▶ 35:42](https://youtu.be/NHB072ozIsI?t=2142)）：上一塊黑板的 $\phi$ 和這一塊的 $\vec{A}$ 都與球座標的方位角 $\varphi$ 無關——因為問題本身有 $z$ 軸軸對稱。所以待會兒套公式算出的輻射電場、輻射磁場，可以打包票也與 $\varphi$ 無關，完全呈現軸對稱。

---

## 5. 開始算 E：∇φ 與 ∂A/∂t

[▶ 38:28](https://youtu.be/NHB072ozIsI?t=2308)

$$
\vec{E} = -\nabla\phi - \frac{\partial\vec{A}}{\partial t}
$$

**符號撞車**（[▶ 39:00](https://youtu.be/NHB072ozIsI?t=2340)–[▶ 39:30](https://youtu.be/NHB072ozIsI?t=2370)）：講者道歉：球座標的方位角和純量勢用同一個符號，「我沒有辦法了，請大家自己分辨」。本筆記把方位角寫成 $\varphi$、純量勢寫成 $\phi$。

**Step 1：球座標梯度**（[▶ 39:30](https://youtu.be/NHB072ozIsI?t=2370)）：

$$
\nabla\phi = \frac{\partial\phi}{\partial r}\vec{e}_r + \frac{1}{r}\frac{\partial\phi}{\partial\theta}\vec{e}_\theta + \frac{1}{r\sin\theta}\frac{\partial\phi}{\partial\varphi}\vec{e}_\varphi
$$

軸對稱 ⇒ 最後一項為零，只需算前兩項。

**Step 2：$\partial_r$ 有兩項**（[▶ 39:30](https://youtu.be/NHB072ozIsI?t=2370)–[▶ 41:03](https://youtu.be/NHB072ozIsI?t=2463)）：$\phi$ 已只剩 $\frac{1}{r}$ 那項。
- 對 $\frac{1}{r}$ 偏微得 $-\frac{1}{r^2}$：後見之明不是輻射電場，扔掉。
- 但對 $r$ 偏微**還有一項**：連鎖律打到 $\sin$ 裡的 $r$，$\sin$ 變 $\cos$，再出一個 $-\frac{\omega}{c}$。這一項是 $\frac{1}{r}$，**不能扔掉，很容易被漏掉，不可以漏掉**；漏掉它就叫做錯。

**Step 3：$\theta$ 分量**（[▶ 41:03](https://youtu.be/NHB072ozIsI?t=2463)–[▶ 41:33](https://youtu.be/NHB072ozIsI?t=2493)）：$\phi$ 本來就是 $\frac{1}{r}$，再乘梯度公式的 $\frac{1}{r}$，變成 $\frac{1}{r^2}$，後見之明也扔掉。

**結果**（[▶ 42:47](https://youtu.be/NHB072ozIsI?t=2567)）：兩項 $1/r^2$ 都扔掉：

$$
\nabla\phi \approx \frac{p_0\omega^2}{4\pi\epsilon_0c^2}\frac{\cos\theta}{r}\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_r
$$

> 以下**不是逐字稿內容**：板書結果字幕沒有念出，依 Step 2 的連鎖律寫出：$\frac{\partial}{\partial r}\sin\left[\omega\left(t - \frac{r}{c}\right)\right] = -\frac{\omega}{c}\cos\left[\omega\left(t - \frac{r}{c}\right)\right]$，和 $\phi$ 前面的負號負負得正；與 Griffiths p. 470 的結果一致。

**Step 4：$\partial_t\vec{A}$**（[▶ 42:47](https://youtu.be/NHB072ozIsI?t=2567)–[▶ 44:52](https://youtu.be/NHB072ozIsI?t=2692)）：這倒簡單，直接偏微到 $\sin$ 括號裡的 $t$，$\sin$ 變 $\cos$、多一個 $\omega$；$\vec{e}_z$ 仍寫成球座標：

$$
\frac{\partial\vec{A}}{\partial t} \approx -\frac{\mu_0p_0\omega^2}{4\pi r}\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right)
$$

下節課開始推導輻射電場與輻射磁場。

> 以下**不是逐字稿內容**，是依上兩式推論的預告（對應 Griffiths Eq. 11.18）：用 $\frac{1}{\epsilon_0c^2} = \mu_0$，$-\nabla\phi$ 的 $\vec{e}_r$ 分量正好和 $-\partial_t\vec{A}$ 的 $\vec{e}_r$ 分量抵消，只剩橫向的 $\vec{e}_\theta$ 分量：
> $$\vec{E} \approx -\frac{\mu_0p_0\omega^2}{4\pi}\frac{\sin\theta}{r}\cos\left[\omega\left(t - \frac{r}{c}\right)\right]\vec{e}_\theta$$

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 輻射區 $\phi$ | $-\frac{p_0\omega\cos\theta}{4\pi\epsilon_0cr}\sin\left[\omega\left(t - r/c\right)\right]$ | 丟掉 $1/r^2$ 項 |
| 距離平方 | $r^2 - 2rz'\cos\theta + z'^2$ | 交叉項有兩項，係數 2 |
| 分母 | $\frac{1}{r}\left(1 + \frac{z'\cos\theta}{r}\right)$ | $-\frac{1}{2}$ 次方展開 |
| 分子距離 | $r - z'\cos\theta$ | $+\frac{1}{2}$ 次方展開 |
| $\sin$ 展開 | $\sin\alpha + \delta\cos\alpha$，$\delta = \frac{\omega z'\cos\theta}{c}$ | $\delta \sim s/\lambda \ll 1$ |
| 拆半 | $\int_{-s/2}^{s/2}f = \int_0^{s/2}\left[f\left(z'\right) + f\left(-z'\right)\right]$ | $z'$ 奇次項相消 |
| 輻射區 $\vec{A}$ | $-\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - r/c\right)\right]\vec{e}_z$ | 被積函數與 $z'$ 無關，乘 $s/2$ |
| $\vec{e}_z$ | $\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$ | 子午面幾何 |
| 軸對稱 | $\phi$、$\vec{A}$、$\vec{E}$、$\vec{B}$ 與 $\varphi$ 無關 | 繞 $z$ 軸轉不變 |
| $\nabla\phi$ | $\frac{p_0\omega^2\cos\theta}{4\pi\epsilon_0c^2r}\cos\left[\cdots\right]\vec{e}_r$ | $\partial_r$ 打到 $\sin$ 裡的 $r$，不可漏 |
| $\partial_t\vec{A}$ | $-\frac{\mu_0p_0\omega^2}{4\pi r}\cos\left[\cdots\right]\left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right)$ | 直接對 $t$ 偏微 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\nabla\phi$、$\partial_t\vec{A}$ | 第 145 集：輻射電場、輻射磁場（Griffiths Eqs. 11.18–11.19） |
| 一路丟 $1/r^2$ 項 | 第 145 集起的 $\vec{B} = \nabla\times\vec{A}$、Poynting 向量與輻射功率；磁偶極輻射 |
| 軸對稱、球座標 | 磁偶極輻射（$\vec{A}$ 沿 $\vec{e}_\varphi$） |

---

## 附：本集一句話總結

> **在輻射區 $s \ll \lambda \ll r$，把推遲勢的分母、分子泰勒展開，並一路丟掉 $1/r^2$ 項，得到電偶極的 $\phi \approx -\frac{p_0\omega\cos\theta}{4\pi\epsilon_0cr}\sin\left[\omega\left(t - r/c\right)\right]$ 與 $\vec{A} \approx -\frac{\mu_0p_0\omega}{4\pi r}\sin\left[\omega\left(t - r/c\right)\right]\vec{e}_z$；改用球座標 $\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$ 後，因軸對稱一切與 $\varphi$ 無關；算 $\nabla\phi$ 時，對 $r$ 偏微打到 $\sin$ 裡的那一項給出 $1/r$，不可以漏掉。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。另註：講者於 [第 145 集](145-electric-dipole-radiation-3.md) 開場 `00:00` 訂正本集尾段計算純量勢梯度時黑板左側漏寫梯度符號 $\nabla$；本筆記已直接給出正確的 $\nabla\phi$ 表達式。）

---

*筆記依據中興大學物理系「電磁學（三）」15-2 錄影逐字稿（whisper large-v3-turbo，45:00）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §11.1.2 整理。*
