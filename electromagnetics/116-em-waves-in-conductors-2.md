---
course: 電磁學（三）（中興大學物理系）
episode: 116
lecture: 電磁學（三）6-1 電磁波在導體中的傳播（續）
date: 2021-11-01（YouTube 上傳日）
video: https://youtu.be/xlvGqrlEn-k
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1（pp. 412–415，Eqs. 9.124–9.137）、§9.4.3 Eq. 9.150（群速度）（PDF pp. 431–434）
---

# 第 116 集 · 電磁學（三）6-1：電磁波在導體中的傳播（續）——假設夾角 θ 求解複波向量的實部 α 與虛部 β、絕緣體特例、振盪方向與衰減方向、相速率與色散、θ = 0 時 E 與 B 的相對相位角、良導體極限 45°、理想導體不是超導體、群速率 [▶ 影片](https://youtu.be/xlvGqrlEn-k)

← 上一集：[115（電磁波在導體中的傳播）](115-em-waves-in-conductors-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[117（電磁波在導體中的傳播（再續））](117-em-waves-in-conductors-3.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 116 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（56:40，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`08:37`–`09:07`（「谢谢观看／感谢观看」）、`11:40`–`12:32`（「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」）、`19:46` 句尾「谢谢大家」、`21:39`–`22:10`（「终于选了他们的背景／继续疏所在那里 ена里没有开车 会选天再мер」）、`25:42`–`27:10`（「有我們一回／今天不 Model 好 剪曲」）、`32:52`、`38:03`–`38:33`、`40:36`–`43:26`（「冷淋／谢谢大家」）、`46:43`–`49:13`（「羽毛」「以上で終わります」）、`54:06`–`54:36`。這些時段講者在寫板書或等學生提問，沒有內容可還原。其餘：「電磁學（三）這門課」→ 我次學三著門課；「導體」→ 倒體；「單頻均勻平面電磁行波」→ 單品之名平面電磁型波／電磁情報；「角頻率」→ OMG比較頻率；「各向同性」→ 各项同性；「向量」→ 效量／上量；「有虛部」→ A有虚部；「實部／虛部」→ 实步／十步／石部／虚步（多處，含 `27:52`「K的十步向量跟K的十步向量」應為實部與虛部）；「推導」→ 推倒；「先天上」→ 线天上；「實數」→ 时数／正式数；「鈍角」→ 顿角；「取值」→ 曲直；「未知數」→ 位置数；「已知」→ 亚光（推定）；「等式」→ 等时；「平方相加」→ 平方相将；「左邊」→ 左算；「括號」→ 关号／挂号；「開根號」→ 开灯号；「$\epsilon$」→ Y；「$\sigma_c$」→ SigmaC；「絕緣介質」→ 折缘戒指／绝人界；「特例」→ 测理；「實數值向量」→ 石柱的向量；「振幅」→ 政府／振伏／正伏；「複數值向量」→ 负数值向量；「大括號」→ 花瓜糊（推定）；「簡諧振盪」→ 减协震荡／剪辑震荡／解写震荡／减携震荡；「單位向量」→ 单北向量；「相速率／相速度」→ 像素率／像速率／像素度／像素柱；「建造的現象」→ 没有建造的现象（應為「沒有見到的現象」）；「$\hat{e}_\beta$」→ 1β；「振盪」→ 正道；「相位角因子」→ 相位较因词；「根號」→ 更耗；「相位角」→ 向位／上位角／相位叫；「$\phi$」→ c角度／P角度／负一角度；「表達式」→ 表达事物；「$\vec{E}$ 跟 $\vec{B}$」→ 1跟b；「良導體」→ 两导体／粮导体／量导体；「電阻」→ 电子（33:52）；「Meissner 效應」→ 蛮什么效应；「先聲明」→ 先升迷；「量綱」→ 量刚／量钢／量方；「趨向於正無窮大」→ 趋上于症不穷大；「$\arctan 1$」→ Arctangin 1；「群速率」→ 群素率；「波包」→ 播报（片名）；「偏微分」→ 片尾分；「分母」→ 分路。

> 接續第 115 集：導體中的單頻均勻平面行波，$\vec{k}\cdot\vec{k} = \omega^2\mu\epsilon + i\omega\mu\sigma_c$，令 $\vec{k} = \vec{\alpha} + i\vec{\beta}$，兩向量夾角 $\theta$，三個未知數只有兩條方程。**退而求其次**：兩條方程右側都是正實數，所以 $\theta$ 不可以是鈍角或直角，只能在 $\left[0, \frac{\pi}{2}\right)$；**假設 $\theta$ 取某個已知值**（例如由實驗量到），就能解出 $\alpha$、$\beta$。學生指正了開根號的範圍。絕緣體 $\sigma_c = 0$ 時 $\beta = 0$，一切恢復正常。**物理圖像**：沿 $\vec{\alpha}$ 方向做簡諧振盪傳播、沿 $\vec{\beta}$ 方向振幅指數衰減，兩方向夾角 $\theta$；相速率 $\omega/\alpha$ 和 $\omega$ 有關，所以導體中有**色散**；由法拉第定律 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$，複數 $\vec{k}$ 讓 $\vec{E}$ 和 $\vec{B}$ 之間有相對相位角。**最簡單情況 $\theta = 0$**：相位角 $\phi = \arctan\frac{\beta}{\alpha}$。**良導體極限**要用無量綱的 $\frac{\sigma_c}{\epsilon\omega}$（$\tilde{\epsilon}$ 虛部比實部）比大小，而且同一導體對不同 $\omega$ 表現不同——良導體是相對的觀念；此極限下 $\alpha \approx \beta \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$，$\phi \to 45^\circ$。理想導體（$\sigma_c \to \infty$）不是超導體，超導體要用量子理論。最後算良導體極限的相速率與群速率，兩者都很慢，不會超光速。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 三個未知數、兩條方程：假設夾角 θ](#1-三個未知數兩條方程假設夾角-θ)
- [2. 解出 α 與 β；絕緣體特例](#2-解出-α-與-β絕緣體特例)
- [3. 物理圖像：振盪方向、衰減方向、相速率與色散](#3-物理圖像振盪方向衰減方向相速率與色散)
- [4. E 與 B 的相對相位角（θ = 0）](#4-e-與-b-的相對相位角θ--0)
- [5. 良導體極限：無量綱比值、45°、理想導體不是超導體](#5-良導體極限無量綱比值45理想導體不是超導體)
- [6. 相速率與群速率](#6-相速率與群速率)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 假設 $\theta$、解 $\alpha$ $\beta$ | [▶ 00:00](https://youtu.be/xlvGqrlEn-k?t=0) | Eqs. 9.124–9.126（pp. 413–414；課本直接取沿 $z$ 傳播，即 $\theta = 0$） |
| 振盪／衰減方向、色散 | [▶ 11:09](https://youtu.be/xlvGqrlEn-k?t=669) | Eqs. 9.127、9.129（pp. 413–414） |
| $\vec{E}$、$\vec{B}$ 相對相位角 | [▶ 22:57](https://youtu.be/xlvGqrlEn-k?t=1377) | Eqs. 9.132–9.137（pp. 414–415） |
| 良導體極限 45° | [▶ 33:22](https://youtu.be/xlvGqrlEn-k?t=2002) | Prob. 9.20(c)（p. 415） |
| 相速率、群速率 | [▶ 49:43](https://youtu.be/xlvGqrlEn-k?t=2983) | Eq. 9.150（§9.4.3） |

---

## 1. 三個未知數、兩條方程：假設夾角 θ

[▶ 00:00](https://youtu.be/xlvGqrlEn-k?t=0)

**複習**（[▶ 00:00](https://youtu.be/xlvGqrlEn-k?t=0)–[▶ 02:05](https://youtu.be/xlvGqrlEn-k?t=125)）：在線性、均勻、各向同性且滿足歐姆定律的導體內，單頻均勻平面行波的 $\vec{k}\cdot\vec{k}$ 有虛部（第 115 集）。把 $\vec{k}$ 寫成實部向量加 $i$ 乘虛部向量，$\vec{k} = \vec{\alpha} + i\vec{\beta}$（$\vec{\alpha}$、$\vec{\beta}$ 各自是實數值向量）。推導過程看不出任何理由要求 $\vec{\alpha}$、$\vec{\beta}$ 同方向，所以先天上有個夾角 $\theta$。比對實部、虛部：

$$
\begin{cases}
\alpha^2 - \beta^2 = \omega^2\mu\epsilon & \text{(1)}\\[4pt]
2\alpha\beta\cos\theta = \omega\mu\sigma_c & \text{(2)}
\end{cases}
$$

（$\alpha \equiv \left|\vec{\alpha}\right|$、$\beta \equiv \left|\vec{\beta}\right|$。）糟糕：三個未知數 $\alpha$、$\beta$、$\theta$，只有兩條等式。

**Step 1：$\theta$ 的範圍**（[▶ 02:36](https://youtu.be/xlvGqrlEn-k?t=156)–[▶ 03:37](https://youtu.be/xlvGqrlEn-k?t=217)）：兩式右側都是大於 0 的實數。尤其式 (2)：
- $\theta$ 不可以是鈍角——鈍角的 $\cos$ 是負的，負實數不會等於正實數；
- $\theta$ 也不可以是直角——$\cos 90^\circ = 0$，0 也不等於正實數。

所以 $0 \le \theta < \frac{\pi}{2}$。另外式 (1) 右側大於 0，所以 $\alpha > \beta$。

**Step 2：退而求其次**（[▶ 04:08](https://youtu.be/xlvGqrlEn-k?t=248)–[▶ 05:10](https://youtu.be/xlvGqrlEn-k?t=310)）：不得已，以下**假設** $\theta$ 在 $\left[0, \frac{\pi}{2}\right)$ 內取某個值 $\theta_0$（為了不寫下標，後面仍寫 $\theta$）。為什麼取這個值目前不知道，「將來會知道，放心」；但它等於多少我知道。這樣只剩兩個未知數、兩條等式，可以解。

---

## 2. 解出 α 與 β；絕緣體特例

[▶ 05:10](https://youtu.be/xlvGqrlEn-k?t=310)

**Step 1：平方相加**（[▶ 05:10](https://youtu.be/xlvGqrlEn-k?t=310)–[▶ 07:30](https://youtu.be/xlvGqrlEn-k?t=450)）：式 (2) 把 $\cos\theta$ 除過去，得 $2\alpha\beta = \frac{\omega\mu\sigma_c}{\cos\theta}$。兩式平方相加，左側 $\left(\alpha^2 - \beta^2\right)^2 + 4\alpha^2\beta^2 = \left(\alpha^2 + \beta^2\right)^2$。提出共同因子 $\omega^4\epsilon^2\mu^2$，開根號取正根：

$$
\alpha^2 + \beta^2 = \omega^2\mu\epsilon\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega\cos\theta}\right)^2}
\qquad\text{(3)}
$$

（講者寫 $\sigma$ 時順口改成 $\sigma_c$：「什麼叫 Sigma，胡說八道，是 conducting 的導體電導率 $\sigma_c$」。）

**Step 2：(3) ± (1)**（[▶ 07:30](https://youtu.be/xlvGqrlEn-k?t=450)–[▶ 08:01](https://youtu.be/xlvGqrlEn-k?t=481)）：相加得 $2\alpha^2$，相減得 $2\beta^2$，除 2 開根號：

$$
\boxed{
\alpha = \omega\sqrt{\frac{\epsilon\mu}{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega\cos\theta}\right)^2} + 1\right]^{1/2},\qquad
\beta = \omega\sqrt{\frac{\epsilon\mu}{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega\cos\theta}\right)^2} - 1\right]^{1/2}
}
$$

$\theta$ 暫時當成也許是做實驗的人量到 $\vec{\alpha}$、$\vec{\beta}$ 的夾角，把數值告訴我，代進去就得 $\alpha$、$\beta$（[▶ 09:37](https://youtu.be/xlvGqrlEn-k?t=577)、[▶ 10:09](https://youtu.be/xlvGqrlEn-k?t=609)）。

【課堂討論】（[▶ 13:02](https://youtu.be/xlvGqrlEn-k?t=782)–[▶ 14:32](https://youtu.be/xlvGqrlEn-k?t=872)）學生指出板書開根號的範圍不對：除 2 後開根號要罩住全部，所以「根號裡面還有根號」——最外面的根號裡是 $\left(1 + \sqrt{\cdots}\right)$ 或 $\left(-1 + \sqrt{\cdots}\right)$。講者把大括號拿掉、補上根號：「這個學生非常好，這些都可以加分的，學生上課專心聽講，能夠抓出我的錯誤，很好。」（字幕中學生的名字不寫進筆記。）

**特例：絕緣介質**（[▶ 10:09](https://youtu.be/xlvGqrlEn-k?t=609)、[▶ 10:39](https://youtu.be/xlvGqrlEn-k?t=639)、[▶ 14:32](https://youtu.be/xlvGqrlEn-k?t=872)）：$\sigma_c = 0$，$\sqrt{1} = 1$，$-1 + 1 = 0$，所以 $\beta = 0$，$\alpha = \omega\sqrt{\epsilon\mu}$。$\vec{k}$ 只剩實部，一切恢復正常。所以在導體中（$\sigma_c > 0$），$\vec{k}$ 才有虛部向量，它和 $\sigma_c$ 有關。

---

## 3. 物理圖像：振盪方向、衰減方向、相速率與色散

[▶ 11:09](https://youtu.be/xlvGqrlEn-k?t=669)

把 $\vec{k} = \vec{\alpha} + i\vec{\beta}$ 代入 $e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}$（$i \cdot i = -1$）（[▶ 15:03](https://youtu.be/xlvGqrlEn-k?t=903)）：

$$
\vec{E} = \vec{E}_0\,e^{-\vec{\beta}\cdot\vec{r}}\,e^{i\left(\vec{\alpha}\cdot\vec{r} - \omega t\right)}
$$

**簡諧振盪部分**（[▶ 15:34](https://youtu.be/xlvGqrlEn-k?t=934)–[▶ 17:07](https://youtu.be/xlvGqrlEn-k?t=1027)）：暫時不管衰減因子，一切回復正常，只是實部向量 $\vec{\alpha}$ 扮演以前絕緣體中 $\vec{k}$ 的角色。傳播方向是 $\vec{\alpha}$ 的方向；

$$
\text{相速率 } v = \frac{\omega}{\alpha},\qquad
\text{相速度 } \vec{v} = \frac{\omega}{\alpha}\,\frac{\vec{\alpha}}{\alpha} = \frac{\omega}{\alpha^2}\vec{\alpha}
$$

小心：單位向量不能只寫 $\vec{\alpha}$，要除以自己的長度，和前面的因子合併成平方。

**色散**（[▶ 17:07](https://youtu.be/xlvGqrlEn-k?t=1027)–[▶ 18:44](https://youtu.be/xlvGqrlEn-k?t=1124)）：$\alpha$ 除了前面有個 $\omega$，$\omega$ 還跑進根號裡；代入後前面的 $\omega$ 消掉，根號裡的 $\omega$ 還在——**相速率和角頻率有關**。這是以前在絕緣介質內沒見過的現象：電磁波在導體內傳播**有色散**（dispersion），將來再講。

**衰減部分**（[▶ 18:44](https://youtu.be/xlvGqrlEn-k?t=1124)–[▶ 21:39](https://youtu.be/xlvGqrlEn-k?t=1299)）：振幅衰減的方向是 $\vec{\beta}$ 的方向。故意寫成 $e^{-\beta\,\hat{e}_\beta\cdot\vec{r}}$，$\hat{e}_\beta\cdot\vec{r}$ 是 $\vec{r}$ 在衰減方向上的投影量。畫圖：導體內電磁波沿 $\vec{\alpha}$ 方向簡諧振盪、沿 $\vec{\beta}$ 方向衰減，兩者夾角 $\theta$；原點選好後，某點的 $\vec{r}$ 在 $\vec{\beta}$ 軸上的（垂直）投影就是衰減要用的距離。

---

## 4. E 與 B 的相對相位角（θ = 0）

[▶ 22:57](https://youtu.be/xlvGqrlEn-k?t=1377)

**另一件複雜的事**（[▶ 22:57](https://youtu.be/xlvGqrlEn-k?t=1377)–[▶ 24:33](https://youtu.be/xlvGqrlEn-k?t=1473)）：由法拉第定律的變形（「這門課法拉第定律被我們用了好多次，很重要」）

$$
\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0
$$

現在 $\vec{k}$ 有虛部，會提供一個相位角因子，使導體內 $\vec{E}$ 和 $\vec{B}$ 之間有**相對相位角**——這也是絕緣介質中沒有的現象，「怪事連連」。

**一般情況不好分析**（[▶ 24:33](https://youtu.be/xlvGqrlEn-k?t=1473)、[▶ 29:59](https://youtu.be/xlvGqrlEn-k?t=1799)）：$\vec{\alpha}$、$\vec{\beta}$ 方向不一定一致，相對相位角因子很複雜。【口頭】「我的天啊，複雜，我說不定會出一個期中考題目讓學生去分析一下。」講者認為 $\vec{\alpha}$、$\vec{\beta}$ 方向不一致時，$\vec{E}$ 和 $\vec{B}$ 不同分量之間的相對相位角數值會不一樣。

**最簡單情況 $\theta = 0$**（[▶ 27:52](https://youtu.be/xlvGqrlEn-k?t=1672)–[▶ 30:29](https://youtu.be/xlvGqrlEn-k?t=1829)）：$\vec{\alpha}$、$\vec{\beta}$ 同方向（為什麼 $\theta = 0$ 還是不知道）。$\alpha$、$\beta$ 式中的 $\cos^2\theta = 1$，稍微簡化（沒簡化多少）。振盪方向和衰減方向一致，令 $\vec{k} = \left(\alpha + i\beta\right)\hat{e}$，相對相位角純粹來自 $\alpha + i\beta$。用複數的指數表示法：

$$
\alpha + i\beta = \sqrt{\alpha^2 + \beta^2}\,e^{i\phi},\qquad
\phi = \arctan\frac{\beta}{\alpha}
$$

所以 $\vec{B}_0 = \frac{\sqrt{\alpha^2 + \beta^2}}{\omega}e^{i\phi}\,\hat{e}\times\vec{E}_0$，整個 $\vec{E}$ 和整個 $\vec{B}$ 之間的相對相位角就是 $\phi$。$\frac{\beta}{\alpha}$ 的共同因子消掉，只剩兩個大根號相除再取 $\arctan$：

$$
\phi = \arctan\sqrt{\frac{\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega}\right)^2} - 1}{\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega}\right)^2} + 1}}
$$

**絕緣體極限**（[▶ 31:32](https://youtu.be/xlvGqrlEn-k?t=1892)、[▶ 32:06](https://youtu.be/xlvGqrlEn-k?t=1926)）：$\sigma_c = 0$ ⇒ $\beta = 0$ ⇒ $\phi = \arctan 0 = 0$，電場和磁場同相位——「廢話，又回到簡單情況」。有意思的是另一個極限：良導體極限。

【課本補充】Griffiths Eqs. 9.132–9.137（pp. 414–415）：$\tilde{k} = Ke^{i\phi}$，$K = \sqrt{k^2 + \kappa^2} = \omega\sqrt{\epsilon\mu\sqrt{1 + \left(\frac{\sigma}{\epsilon\omega}\right)^2}}$，$\delta_B - \delta_E = \phi$；課本說「磁場落後電場」，並給出 $\frac{B_0}{E_0} = \frac{K}{\omega}$。

---

## 5. 良導體極限：無量綱比值、45°、理想導體不是超導體

[▶ 33:22](https://youtu.be/xlvGqrlEn-k?t=2002)

**理想導體不是超導體**（[▶ 33:22](https://youtu.be/xlvGqrlEn-k?t=2002)–[▶ 34:55](https://youtu.be/xlvGqrlEn-k?t=2095)）：【口頭】良導體極限取到最後變成理想導體（perfect conductor）——$\sigma_c$ 大到無窮大。觀念上不要把理想導體和超導體（superconductor）混為一談：超導體電阻也是零（電導率正無窮大），但它還有 Meissner 效應，性質比理想導體更豐富。這門課是古典電磁學，沒有量子化，先天上沒辦法講超導體；電磁波在超導體內的傳播要用量子理論探討。

**良導體要用無量綱的量比大小**（[▶ 34:55](https://youtu.be/xlvGqrlEn-k?t=2095)–[▶ 37:28](https://youtu.be/xlvGqrlEn-k?t=2248)）：直觀上良導體極限是「$\sigma_c$ 很大」，但嚴格說不應這樣講。$\sigma_c$ 有量綱，任何有量綱的物理量，數值大小會隨單位選取不同而不同。要比大小得找**無量綱**的量——它的數值是多少就是多少，和單位無關，例如圓周率（圓周比直徑，用公分、公尺或英尺都一樣）。導體的 $\tilde{\epsilon} = \epsilon + i\frac{\sigma_c}{\omega}$（第 115 集），實部和虛部量綱相同，所以良導體極限應看

$$
\frac{\mathrm{Im}\,\tilde{\epsilon}}{\mathrm{Re}\,\tilde{\epsilon}} = \frac{\sigma_c}{\epsilon\omega} \gg 1
\qquad\left(\text{甚至} \to +\infty\text{：理想導體}\right)
$$

**良導體是相對的觀念**（[▶ 39:03](https://youtu.be/xlvGqrlEn-k?t=2343)–[▶ 40:36](https://youtu.be/xlvGqrlEn-k?t=2436)）：【口頭】固定看一個導體，單位選定後 $\sigma_c$ 就固定了；但可以把不同角頻率的電磁波打進去。同一個導體，對 $\omega$ 很大（振盪很快）和 $\omega$ 很小（振盪很慢）的電磁波，表現出的導電能力高低不一樣。所以一個導體是不是良導體，也和電磁波的角頻率有關，是相對的觀念。

**良導體極限下的 $\alpha$、$\beta$ 與 45°**（[▶ 43:56](https://youtu.be/xlvGqrlEn-k?t=2636)–[▶ 46:03](https://youtu.be/xlvGqrlEn-k?t=2763)）：$\theta = 0$ 時，根號裡 $\left(\frac{\sigma_c}{\epsilon\omega}\right)^2$ 那項相對最重要，其他可忽略；$\beta$ 裡「$-1 + \sqrt{1 + \cdots}$」的 $-1$ 變得不重要。所以 $\alpha$、$\beta$ 都趨向同一個極限值：

$$
\alpha \approx \beta \approx \omega\sqrt{\frac{\epsilon\mu}{2}}\sqrt{\frac{\sigma_c}{\epsilon\omega}} = \sqrt{\frac{\omega\mu\sigma_c}{2}}
$$

$\vec{k}$ 實部和虛部的大小近乎相同，$\frac{\beta}{\alpha} \to 1$，

$$
\phi = \arctan 1 = 45^\circ
$$

良導體內傳播的單頻均勻平面行波，電場和磁場的相對相位角是 45°。「為什麼不是 90 度是 45 度？奇怪——也不奇怪，就是這個樣子。」

【課本補充】Griffiths Prob. 9.20（p. 415）：(a)(b) 不良導體與良導體的趨膚深度（良導體為 $\lambda/2\pi$），(c) 證明良導體中磁場落後電場 45° 並求振幅比。

---

## 6. 相速率與群速率

[▶ 49:43](https://youtu.be/xlvGqrlEn-k?t=2983)

仍在 $\theta = 0$ 的情況，先看一般式再看良導體極限。

**相速率**（[▶ 50:13](https://youtu.be/xlvGqrlEn-k?t=3013)–[▶ 51:14](https://youtu.be/xlvGqrlEn-k?t=3074)）：直接由簡諧振盪的相位角看，$v = \frac{\omega}{\alpha}$，代 $\alpha$ 的一般式（表達式複雜，沒關係）。良導體極限下 $\alpha \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$：

$$
v \approx \sqrt{\frac{2\omega}{\mu\sigma_c}} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\frac{2\epsilon\omega}{\sigma_c}}
$$

$\frac{\sigma_c}{\epsilon\omega}$ 很大，反過來 $\frac{\epsilon\omega}{\sigma_c}$ 很小，所以良導體中相速率很慢，絕對比光速慢很多。

**群速度**（[▶ 51:14](https://youtu.be/xlvGqrlEn-k?t=3074)–[▶ 53:24](https://youtu.be/xlvGqrlEn-k?t=3204)）：

$$
\vec{v}_g = \frac{\partial\omega}{\partial\alpha}\,\hat{e}_\alpha,\qquad
v_g = \frac{\partial\omega}{\partial\alpha} = \frac{1}{\partial\alpha/\partial\omega}
$$

（這裡的 $\alpha$ 就是正常情況下的 $k$。）【口頭】「自從有了教學經驗以後，我是不太敢對大三學生講群速度的表達式為什麼長這樣。」以前教量子物理（一），講物質波的真面目是波包、波包的運動速度是群速度時，才會推導；對大三學生還是太難，先接受。有興趣可看講者以前錄的量子力學系列教學影片中講「波包」的那一部。

**群速率的計算**（[▶ 53:24](https://youtu.be/xlvGqrlEn-k?t=3204)、[▶ 55:06](https://youtu.be/xlvGqrlEn-k?t=3306)、[▶ 55:37](https://youtu.be/xlvGqrlEn-k?t=3337)）：$\frac{\partial\omega}{\partial\alpha}$ 不好算，改算分母 $\frac{\partial\alpha}{\partial\omega}$（$\alpha$ 的表達式可對 $\omega$ 偏微分），麻煩出在根號裡那個 $\omega$。良導體極限下算出來的倒數也很慢——「放心，不會超光速」。

> 以下**不是逐字稿內容**，是依良導體極限式推論的結果：$\alpha \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$，$\frac{\partial\alpha}{\partial\omega} = \frac{1}{2}\sqrt{\frac{\mu\sigma_c}{2\omega}}$，所以
> $$
> v_g \approx 2\sqrt{\frac{2\omega}{\mu\sigma_c}} = 2v
> $$
> 群速率是相速率的兩倍，兩者都遠小於光速。

【口頭】**為什麼群速率不能超光速**（[▶ 56:08](https://youtu.be/xlvGqrlEn-k?t=3368)）：群速率是傳播能量的速率，能傳播能量就能傳播資訊，傳播資訊的速度不可以超光速；相速率超光速倒無所謂——不過剛才發現，相速率其實也不會超光速。

【課本補充】Griffiths §9.4.3 Eq. 9.150：$v_g = \frac{d\omega}{dk}$；註腳 19 指出特殊情況下群速度也可能超過 $c$（如反常色散附近），那時群速度不再代表能量傳播速度。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 兩條方程 | $\alpha^2 - \beta^2 = \omega^2\mu\epsilon$，$2\alpha\beta\cos\theta = \omega\mu\sigma_c$ | $\vec{k}\cdot\vec{k}$ 比對實虛部 |
| $\theta$ 範圍 | $0 \le \theta < \frac{\pi}{2}$；$\alpha > \beta$ | 右側皆正 |
| $\alpha$、$\beta$ | $\omega\sqrt{\frac{\epsilon\mu}{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon\omega\cos\theta}\right)^2} \pm 1\right]^{1/2}$ | 平方相加得 $\alpha^2 + \beta^2$ |
| 絕緣體 | $\sigma_c = 0$ ⇒ $\beta = 0$ | 一切恢復正常 |
| 波形 | $\vec{E}_0e^{-\vec{\beta}\cdot\vec{r}}e^{i\left(\vec{\alpha}\cdot\vec{r} - \omega t\right)}$ | 振盪沿 $\vec{\alpha}$、衰減沿 $\vec{\beta}$ |
| 相速度 | $\vec{v} = \frac{\omega}{\alpha^2}\vec{\alpha}$；$v$ 依賴 $\omega$ ⇒ 色散 | $\omega$ 在根號裡 |
| 相位角（$\theta = 0$） | $\phi = \arctan\frac{\beta}{\alpha}$ | $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ |
| 良導體判準 | $\frac{\sigma_c}{\epsilon\omega} \gg 1$ | 無量綱；與 $\omega$ 有關 |
| 良導體極限 | $\alpha \approx \beta \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$，$\phi = 45^\circ$ | $-1$ 可忽略 |
| 相速率（良導體） | $v \approx \sqrt{\frac{2\omega}{\mu\sigma_c}} \ll c$ | $v = \omega/\alpha$ |
| 群速率（良導體，推論） | $v_g = \frac{1}{\partial\alpha/\partial\omega} \approx 2v$ | 改算 $\partial\alpha/\partial\omega$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 為什麼 $\theta = 0$（「將來會知道」） | 第 117 集起（待講） |
| $\frac{1}{\beta}$：振幅衰減的長度 | 趨膚深度（skin depth） |
| 色散、群速度 | 色散介質中的電磁波 |
| 導體中 $\vec{E}$、$\vec{B}$ 的相位差 | 導體表面的反射 |

---

## 附：本集一句話總結

> **導體中 $\vec{k} = \vec{\alpha} + i\vec{\beta}$ 的兩條方程不夠解三個未知數，只好假設夾角 $\theta$（只能在 $\left[0, \frac{\pi}{2}\right)$）來解 $\alpha$、$\beta$；波沿 $\vec{\alpha}$ 振盪、沿 $\vec{\beta}$ 衰減，相速率依賴 $\omega$ 而有色散；$\theta = 0$ 時 $\vec{E}$、$\vec{B}$ 相差 $\phi = \arctan\frac{\beta}{\alpha}$，在以無量綱 $\frac{\sigma_c}{\epsilon\omega} \gg 1$ 判定的良導體極限下趨於 45°，相速率與群速率都遠小於光速。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」6-1 錄影逐字稿（whisper large-v3-turbo，56:40）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4 整理。*
