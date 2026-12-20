---
course: 電磁學（三）（中興大學物理系）
episode: 154
lecture: 電磁學（三）18-3 天線和天線陣列的電磁輻射
date: 2022-01-28（YouTube 上傳日）
video: https://youtu.be/ve1NWmgGDuY
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. 沒有天線陣列專節；本集以第 11.1.2 節電偶極輻射（Eqs. 11.15、11.18）為基礎（PDF pp. 488–489）
---

# 第 154 集 · 電磁學（三）18-3：天線和天線陣列的電磁輻射——直線天線是無窮多個首尾相連的理想電偶極、複數表示、領先項的泰勒分析、短天線、縱向與橫向排列的天線陣列、平行線近似與等比級數、陣列因子 $\left|Z\right|^2$；學期結束（輻射阻尼未講） [▶ 影片](https://youtu.be/ve1NWmgGDuY)

← 上一集：[153（點電荷的電磁輻射）](153-radiation-from-point-charges-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[155（電磁學規律的羅倫茲協變性）](PROGRESS.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 154 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（55:51，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`08:48` 句尾至 `10:54`、`13:28` 句尾至 `16:07`（「詞曲 李宗盛／以上で終わります／15-30按鍋」）、`22:53` 句尾至 `24:51`（「issa 集中」）、`26:54` 句尾至 `29:50`（「因為我們先薄的病毒 bajo magari是盤子…小鑷子 憊 Finanz」）、`36:32` 句尾至 `37:29`（「我先去装了」）、`40:36` 句尾至 `41:20`、`45:01` 句尾至 `49:36`（「加油／不得认色／检查一下／帮助／compliment」）。本集講者也說時間不夠、部分分析先跳過；板書公式依前後文補出並標明。其餘：「取實部」→ 试补／取十步／取时步；「複數表示」→ 负数表示；「電偶極」→ 电偶级／电欧器／电偶旗／电污器；「電荷守恆」→ 电荷手痕；「電流強度」→ 电流长度；「場點」→ 长点；「常向量」→ 长向量／乘向量／长数（「常數」）；「絕對值」→ 绝对借；「$\frac{1}{2}$ 次方」→ 1分之1次方（推定）；「領先項」→ 领弦项／领前项／领弦像／领先上；「$\frac{1}{r}$」→ 二分之一（`r` 聽成「二」）；「場點」→ 场景；「簡諧振盪」→ 剪辑正道／剪辙震荡；「$2\pi$」→ 二拍；「分母」→ 分五；「這傢伙」→ 家户／加坡；「縱向排列」→ 中上排列／中向排链；「橫向排列」→ 横上排列；「天線陣列」→ 天线阵链；「短天線」→ 转天线；「排列」→ 抬脸；「起始點」→ 其实点；「等比級數」→ 等比奇数／等比极数；「角分布」→ 角株／较分布；「全同」→ 全铜；「壁報紙」→ 必报纸；「線性疊加」→ 可线性叠张；「泰勒展開」→ 态度展开；「$e^{-i\omega t}$」→ exponential 4i Omega；「耽誤」→ 干务；「Poynting 向量」→ pointing向量。另：`00:00` 與 `52:44` 字幕各出現一位學生的名字，依規定不寫入筆記。

> 先更正上一集：回旋加速總功率的第二個積分漏寫一個常數因子（學生發現）。本集重點：**任何直線型天線都可以看成大量（其實是無窮多個）首尾相連的近乎理想電偶極**——電磁學是線性的、可線性疊加，所以掌握電偶極輻射，原則上就掌握了天線輻射。本集（只有本集）又啟用複數表示：電偶極的輻射電場寫成 $\tilde{\vec{E}}_{\mathrm{rad}}\left(\vec{r}\right)e^{-i\omega t}$，並用電荷守恆把 $p_0$ 換成電流強度 $I_0$。直線天線的總輻射場是沿天線軸 $s'$ 的積分；$\mathscr{R}$、$\theta'$、$\vec{e}_{\theta'}$ 在積分中都會變，要把 $\frac{1}{\mathscr{R}}$、$e^{ik\mathscr{R}}$、$\sin\theta'\,\vec{e}_{\theta'}$ 三者泰勒展開取**領先項**（後兩者取 $O\left(1\right)$ 項），得 $\tilde{\vec{E}} \propto \frac{e^{ikr}}{r}\sin\theta\,\vec{e}_\theta\int I_0\left(s'\right)e^{-iks'\cos\theta}ds'$。**短天線**（長度 $\ll \lambda$）：$I_0$ 近似常數，積分 ≈ 長度乘中心值，回到電偶極。**天線陣列**：$N$ 個全同短天線，縱向（沿天線軸）或橫向排列；場點很遠，用**平行線近似**，相鄰距離差 $l\cos\theta$（橫向是 $l\sin\theta\sin\varphi$），求和是等比級數，陣列因子 $\left|Z\right|^2 = \frac{\sin^2\left(Nx/2\right)}{\sin^2\left(x/2\right)}$，極大值 $N^2$。角分布 = 單一組成分子的 $\sin^2\theta$ × 只跟排列幾何有關的 $\left|Z\right|^2$。學期到此結束，輻射阻尼來不及講。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正上一集](#1-更正上一集)
- [2. 天線＝首尾相連的電偶極](#2-天線首尾相連的電偶極)
- [3. 直線天線的領先項](#3-直線天線的領先項)
- [4. 短天線](#4-短天線)
- [5. 縱向排列的天線陣列](#5-縱向排列的天線陣列)
- [6. 橫向排列與陣列因子的意義](#6-橫向排列與陣列因子的意義)
- [7. 學期結束](#7-學期結束)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正 | [▶ 00:00](https://youtu.be/ve1NWmgGDuY?t=0) | — |
| 天線＝電偶極疊加 | [▶ 01:03](https://youtu.be/ve1NWmgGDuY?t=63) | Eqs. 11.15、11.18 |
| 領先項 | [▶ 05:41](https://youtu.be/ve1NWmgGDuY?t=341)、補充 [▶ 49:36](https://youtu.be/ve1NWmgGDuY?t=2976) | — |
| 短天線 | [▶ 19:17](https://youtu.be/ve1NWmgGDuY?t=1157) | — |
| 縱向陣列 | [▶ 22:22](https://youtu.be/ve1NWmgGDuY?t=1342) | — |
| 橫向陣列 | [▶ 41:20](https://youtu.be/ve1NWmgGDuY?t=2480) | — |

---

## 1. 更正上一集

[▶ 00:00](https://youtu.be/ve1NWmgGDuY?t=0)

一位學生發現：上一集（第 153 集）回旋加速總功率的兩個積分，第一個沒問題；第二個積分把常數拿出去時，「這個因子應該跟過來」，漏寫了。$\sin^2\theta$ 一樣改寫成 $1 - \cos^2\theta$，積分就是上一集壁報紙上算的 $\frac{4}{3}\gamma^6$（[▶ 00:00](https://youtu.be/ve1NWmgGDuY?t=0)–[▶ 01:03](https://youtu.be/ve1NWmgGDuY?t=63)）。

---

## 2. 天線＝首尾相連的電偶極

[▶ 01:03](https://youtu.be/ve1NWmgGDuY?t=63)

**最大的重點**（[▶ 01:03](https://youtu.be/ve1NWmgGDuY?t=63)–[▶ 01:33](https://youtu.be/ve1NWmgGDuY?t=93)）：任何直線型天線都可以看成大量——事實上可能是無窮多個——**首尾相連的近乎理想電偶極**組成。為什麼可以？因為電磁學理論是線性的，可線性疊加。

**複數表示**（[▶ 01:33](https://youtu.be/ve1NWmgGDuY?t=93)–[▶ 02:34](https://youtu.be/ve1NWmgGDuY?t=154)）：只有這一節課又啟用複數表示。近乎理想電偶極的輻射電場中，$\cos\left[\omega\left(t - \mathscr{R}/c\right)\right]$ 寫成複指數，最後物理場取實部。$\vec{p}_0 = q_0s\,\vec{e}_s$，$s$ 是很小的距離，$\vec{e}_s$ 是 $\vec{p}_0$ 方向的單位向量。時變部分 $e^{-i\omega t}$ 暫時不管、只管空間部分，記為 $\tilde{\vec{E}}_{\mathrm{rad}}\left(\vec{r}\right)$；磁場也一樣。

**換成電流強度**（[▶ 02:34](https://youtu.be/ve1NWmgGDuY?t=154)–[▶ 03:04](https://youtu.be/ve1NWmgGDuY?t=184)）：天線裡流著電流，強度 $I_0$。把電偶極強度和電流強度連上關係，**一定要用到電荷守恆**（$I = \frac{dq}{dt}$）。

> 以下**不是逐字稿內容**：板書式子字幕沒有念出，依第 146 集的電偶極輻射場與電荷守恆補出（採 $e^{-i\omega t}$、$k = \omega/c$ 的慣例；整體相位依慣例可能差一個正負號）。由 $q = q_0e^{-i\omega t}$ 得 $I = \dot{q} = -i\omega q_0e^{-i\omega t}$，所以 $p_0\omega^2 = q_0s\omega^2 = i\omega I_0s$：
> $$\tilde{\vec{E}}_{\mathrm{rad}}\left(\vec{r}\right) = -\frac{i\mu_0\omega I_0s}{4\pi}\frac{\sin\theta}{\mathscr{R}}e^{ik\mathscr{R}}\vec{e}_\theta,\qquad \tilde{\vec{B}}_{\mathrm{rad}} = \frac{1}{c}\hat{\mathscr{R}}\times\tilde{\vec{E}}_{\mathrm{rad}}$$

**直線天線**（[▶ 03:04](https://youtu.be/ve1NWmgGDuY?t=184)–[▶ 05:41](https://youtu.be/ve1NWmgGDuY?t=341)）：天線所在的軸叫 **$s$ 軸**（不叫 $z$ 軸，方向可任意），一個又一個理想電偶極沿它排列。天線振盪的角頻率 $\omega$ 就是每個電偶極的角頻率。總輻射場是每個電偶極輻射場的加總。注意：天線上不同位置的電流強度可以不一樣，所以 $I_0 = I_0\left(s'\right)$；天線總長 $s$，$s'$ 從 $-\frac{s}{2}$ 到 $+\frac{s}{2}$，應該做積分：

$$
\tilde{\vec{E}}_{\mathrm{rad}}\left(\vec{r}\right) = -\frac{i\mu_0\omega}{4\pi}\int_{-s/2}^{s/2}I_0\left(s'\right)\frac{\sin\theta'}{\mathscr{R}}e^{ik\mathscr{R}}\vec{e}_{\theta'}\,ds'
$$

這個積分嚴格來說不好做：$\vec{\mathscr{R}}$ 與 $\mathscr{R}$ 都是 $s'$ 的函數。

---

## 3. 直線天線的領先項

[▶ 05:41](https://youtu.be/ve1NWmgGDuY?t=341)

**幾何**（[▶ 05:41](https://youtu.be/ve1NWmgGDuY?t=341)–[▶ 07:16](https://youtu.be/ve1NWmgGDuY?t=436)）：基準點選在天線中心（$s' = 0$）。$\vec{r}$ 是場點到基準點的位置向量——在積分中**固定**，是常向量；$\vec{\mathscr{R}} = \vec{r} - s'\vec{e}_s$ 在積分中會變，它與 $\vec{e}_s$ 的夾角 $\theta'$ 也會變；$\vec{r}$ 與 $\vec{e}_s$ 的夾角 $\theta$ 不變。

**目標**（[▶ 07:16](https://youtu.be/ve1NWmgGDuY?t=436)–[▶ 08:48](https://youtu.be/ve1NWmgGDuY?t=528)）：要的是輻射場，應與 $\frac{1}{r}$ 成正比。

$$
\mathscr{R} = \left(r^2 + s'^2 - 2rs'\cos\theta\right)^{1/2}
$$

（講者先寫成 $\cos\theta'$，更正為 $\cos\theta$：$\vec{e}_s\cdot\vec{r}/r$ 是常數。）$\frac{s'}{r}$、$\frac{s}{r}$ 都是小參數。

**三個東西都要展開**（[▶ 10:54](https://youtu.be/ve1NWmgGDuY?t=654)–[▶ 13:28](https://youtu.be/ve1NWmgGDuY?t=808)、[▶ 16:07](https://youtu.be/ve1NWmgGDuY?t=967)–[▶ 19:17](https://youtu.be/ve1NWmgGDuY?t=1157)）：被積函數裡的 ① $\frac{1}{\mathscr{R}}$、② $e^{ik\mathscr{R}}$、③ $\sin\theta'\,\vec{e}_{\theta'}$（最複雜）。① 的領先項已經是 $\frac{1}{r}$，所以 ② 和 ③ 只能取數量級是 1 的項，再貢獻 $\frac{1}{r}$ 就沒希望了：

$$
\text{①}\ \frac{1}{\mathscr{R}} \approx \frac{1}{r},\qquad \text{②}\ e^{ik\mathscr{R}} \approx e^{ikr}e^{-iks'\cos\theta},\qquad \text{③}\ \sin\theta'\,\vec{e}_{\theta'} \approx \sin\theta\,\vec{e}_\theta
$$

（① 在電偶極輻射時示範過。）提醒：$r$ 是場點到中心的距離，不是草寫的 $\mathscr{R}$；$\theta$、$\vec{e}_\theta$ 在積分中都不變——**不要把 $\theta'$ 和 $\theta$ 搞混**；積分中只有 $\vec{e}_s$ 是常向量，$\theta'$ 與 $\vec{\mathscr{R}}$ 會變。

**③ 的分析**（講者在最後補講，[▶ 49:36](https://youtu.be/ve1NWmgGDuY?t=2976)–[▶ 52:44](https://youtu.be/ve1NWmgGDuY?t=3164)）：前面已有一個 $\frac{1}{r}$，所以這裡要找 $\left(\frac{1}{r}\right)^0$ 的最低階項。$\hat{\mathscr{R}}\cdot\vec{e}_s = \cos\theta'$（不是 $\cos\theta$，麻煩在這），代入 $\vec{\mathscr{R}}$ 後保留零次方項，得

$$
\sin\theta'\,\vec{e}_{\theta'} = \cos\theta'\,\hat{\mathscr{R}} - \vec{e}_s \approx \cos\theta\,\vec{e}_r - \vec{e}_s = \sin\theta\,\vec{e}_\theta
$$

畫圖最清楚：$\cos\theta\,\vec{e}_r$ 是沿 $\vec{e}_r$、長度 $\cos\theta$ 的向量；加上 $-\vec{e}_s$，合成沿 $\vec{e}_\theta$、長度 $\sin\theta$。講者說前面可能正負號弄錯了，「不是負號是正號，前面那個負號幫我改掉」。

> 以下**不是逐字稿內容**，是依 $\vec{e}_s = \cos\theta'\,\hat{\mathscr{R}} - \sin\theta'\,\vec{e}_{\theta'}$（第 144 集 $\vec{e}_z$ 分解）推論的第一個等號；② 的展開與第 144 集 $\left|\vec{r} - z'\vec{e}_z\right| \approx r - z'\cos\theta$ 相同。

**結果**（[▶ 18:47](https://youtu.be/ve1NWmgGDuY?t=1127)–[▶ 19:17](https://youtu.be/ve1NWmgGDuY?t=1157)）：高次項通通扔掉（不是輻射場），只要做

$$
\tilde{\vec{E}}_{\mathrm{rad}}\left(\vec{r}\right) \approx -\frac{i\mu_0\omega}{4\pi r}e^{ikr}\sin\theta\,\vec{e}_\theta\int_{-s/2}^{s/2}I_0\left(s'\right)e^{-iks'\cos\theta}ds'
$$

函數形式 $I_0\left(s'\right)$ 有了，這個積分原則上可以做；形式複雜的話真正做起來不好做。

【口頭】黑板最左邊那個不擦，用來提醒：電偶極輻射的用處不只在電偶極，也在天線——電偶極是天線的基本組成單位；掌握電偶極輻射再加上線性疊加，原則上就掌握天線輻射（[▶ 16:07](https://youtu.be/ve1NWmgGDuY?t=967)–[▶ 17:10](https://youtu.be/ve1NWmgGDuY?t=1030)）。

---

## 4. 短天線

[▶ 19:17](https://youtu.be/ve1NWmgGDuY?t=1157)

**定義**（[▶ 19:17](https://youtu.be/ve1NWmgGDuY?t=1157)–[▶ 20:20](https://youtu.be/ve1NWmgGDuY?t=1220)）：直線型短天線（簡稱短天線）：單頻簡諧振盪，天線總長度遠比波長 $\lambda = 2\pi c/\omega$ 短；波長又遠比場點到天線中心的距離短（輻射區）：

$$
s \ll \lambda \ll r
$$

**Step 1：$I_0$ 是常數**（[▶ 20:20](https://youtu.be/ve1NWmgGDuY?t=1220)–[▶ 21:21](https://youtu.be/ve1NWmgGDuY?t=1281)）：長度遠比波長短，沿天線走一遍 $I_0$ 的變化可以忽略，拿出積分外。（有 $i$ 是因為複數表示，物理場還要取實部。）

**Step 2：積分區間很窄**（[▶ 21:21](https://youtu.be/ve1NWmgGDuY?t=1281)–[▶ 22:22](https://youtu.be/ve1NWmgGDuY?t=1342)）：近似為長度乘上被積函數在中心 $s' = 0$ 的值，$e^{0} = 1$：

$$
\tilde{\vec{E}}_{\mathrm{rad}}^{\text{短}}\left(\vec{r}\right) \approx -\frac{i\mu_0\omega I_0s}{4\pi r}e^{ikr}\sin\theta\,\vec{e}_\theta
$$

$s$ 和 $I_0$ 乘在一起，方向 $\vec{e}_\theta$——正是一個電偶極。

---

## 5. 縱向排列的天線陣列

[▶ 22:22](https://youtu.be/ve1NWmgGDuY?t=1342)

天線陣列有各種排列方式，只介紹最簡單的兩種：**縱向排列**與**橫向排列**（為了省時間不寫文字，畫圖用嘴巴講）。

**設定**（[▶ 24:51](https://youtu.be/ve1NWmgGDuY?t=1491)–[▶ 26:54](https://youtu.be/ve1NWmgGDuY?t=1614)）：每一小段黃色就是一個短天線，沿 $s$ 軸首尾排成一列。$l$ 是相鄰兩個短天線中心的間距；每個短天線長 $s < l$（「廢話，要不然怎麼這樣排」）；共 $N$ 個，$N$ 可能很大，$Nl \gg l$。場點非常遠（輻射區）。為了簡單，每個短天線**全同**：同樣的 $I_0$、同樣的 $\omega$、同樣的長度 $s$。

**Step 1：線性疊加**（[▶ 26:54](https://youtu.be/ve1NWmgGDuY?t=1614)、[▶ 29:50](https://youtu.be/ve1NWmgGDuY?t=1790)–[▶ 31:41](https://youtu.be/ve1NWmgGDuY?t=1901)）：總輻射場是 $N$ 個短天線輻射場相加（仍是複數表示，只管空間部分，最後乘回時間部分再取實部）。套公式時不要犯糊塗：每個短天線的 $r_j$、$\theta_j$、$\vec{e}_{\theta_j}$ 都不一樣。嚴格做要泰勒分析；時間關係，粗略近似把 $\frac{1}{r_j}$、$\theta_j$、$\vec{e}_{\theta_j}$ 都換成起始點的值：

$$
\tilde{\vec{E}}_{\mathrm{rad}} \approx -\frac{i\mu_0\omega I_0s}{4\pi r}\sin\theta\,\vec{e}_\theta\sum_{j=0}^{N-1}e^{ikr_j}
$$

【課堂討論】（[▶ 31:41](https://youtu.be/ve1NWmgGDuY?t=1901)）一位學生指出板書漏了 $s$。講者：「$s$ 哪裡有？沒有了，對不對？被你抓包了。」

**Step 2：平行線近似**（[▶ 31:41](https://youtu.be/ve1NWmgGDuY?t=1901)–[▶ 34:26](https://youtu.be/ve1NWmgGDuY?t=2066)）：場點離中心很遠，從各短天線到場點的連線近似平行——等同把 $\theta_j$、$\vec{e}_{\theta_j}$ 近似為起始點的值。第一個短天線到場點的距離叫 $r$；往後每一個距離變短。相鄰兩個的差：間距 $l$ 乘上 $\sin\left(\frac{\pi}{2} - \alpha\right) = \cos\alpha$，而 $\alpha$ 就是 $\theta$：

$$
r_j = r - jl\cos\theta,\qquad j = 0, 1, \ldots, N - 1
$$

（最後一個是 $N - 1$ 不是 $N$；$N$ 很大時差不多。）

**Step 3：等比級數**（[▶ 34:26](https://youtu.be/ve1NWmgGDuY?t=2066)–[▶ 37:29](https://youtu.be/ve1NWmgGDuY?t=2249)）：提出共同因子 $e^{ikr}$，剩下的是等比級數，記為 $Z_{\text{縱}}$：

$$
\sum_{j=0}^{N-1}e^{ikr_j} = e^{ikr}Z_{\text{縱}},\qquad Z_{\text{縱}} = \sum_{j=0}^{N-1}e^{ijx},\quad x = -kl\cos\theta
$$

**Step 4：角分布**（[▶ 37:29](https://youtu.be/ve1NWmgGDuY?t=2249)–[▶ 39:34](https://youtu.be/ve1NWmgGDuY?t=2374)）：單頻簡諧振盪、複數表示，要的是一個週期的時間平均：

$$
\langle\vec{S}\rangle = \frac{1}{2\mu_0}\mathrm{Re}\left(\tilde{\vec{E}}_{\mathrm{rad}}\times\tilde{\vec{B}}_{\mathrm{rad}}^*\right)
$$

代入後，與角度無關的係數先不管：

$$
\frac{dP}{d\Omega} \propto \sin^2\theta\,\left|Z_{\text{縱}}\right|^2 = \sin^2\theta\,\frac{\sin^2\left(\frac{Nkl\cos\theta}{2}\right)}{\sin^2\left(\frac{kl\cos\theta}{2}\right)}
$$

$\sin^2\theta$ 來自每一個電偶極本來的角分布；$\left|Z\right|^2$ 取絕對值後，前面的相位因子絕對值為 1 不見了。

**Step 5：分析**（[▶ 39:34](https://youtu.be/ve1NWmgGDuY?t=2374)–[▶ 40:36](https://youtu.be/ve1NWmgGDuY?t=2436)）：
- 與 $\varphi$ 無關：縱向排列當然是軸對稱，很合理。
- $\left|Z\right|^2$ 的極大值出現在括號裡的東西為零，即 $\cos\theta = 0$、$\theta = \frac{\pi}{2}$：以中心為基準、與軸線垂直的平面（軸線取 $z$ 軸就是 $xy$ 平面），那些方向輻射功率最大。

**壁報紙**（[▶ 52:44](https://youtu.be/ve1NWmgGDuY?t=3164)–[▶ 54:15](https://youtu.be/ve1NWmgGDuY?t=3255)）：講者請攝影同學調整鏡頭，展示 $Z$ 因子的算法：縱向 $x = -kl\cos\theta$、橫向 $x = -kl\sin\theta\sin\varphi$；等比級數求和，前面拉出一個 $e^{i\left(N-1\right)x/2}$ 類的相位因子，取絕對值後為 1 扔掉。極大值在 $x \to 0$：分子分母各取泰勒展開的領先項，極限是 $N$，所以 $\left|Z\right|^2$ 的極大值是 $N^2$。

> 以下**不是逐字稿內容**：壁報紙內容字幕沒有念出，依等比級數推論的過程：
> $$Z = \sum_{j=0}^{N-1}e^{ijx} = \frac{e^{iNx} - 1}{e^{ix} - 1} = e^{i\left(N-1\right)x/2}\frac{\sin\left(Nx/2\right)}{\sin\left(x/2\right)},\qquad \lim_{x \to 0}\frac{\sin\left(Nx/2\right)}{\sin\left(x/2\right)} = \lim_{x \to 0}\frac{Nx/2}{x/2} = N$$
> 極大值 $N^2$ 表示 $N$ 個天線在那些方向**同相**疊加：場是單一天線的 $N$ 倍，強度是 $N^2$ 倍（不是 $N$ 倍）。

---

## 6. 橫向排列與陣列因子的意義

[▶ 41:20](https://youtu.be/ve1NWmgGDuY?t=2480)

**設定**（[▶ 41:20](https://youtu.be/ve1NWmgGDuY?t=2480)–[▶ 42:20](https://youtu.be/ve1NWmgGDuY?t=2540)）：$N$ 個全同短天線**並排**（各自平行於 $s$ 軸，沿垂直方向排開），相鄰中心的垂直距離 $l$；每個電流強度 $I_0$、長度 $s$、角頻率 $\omega$，時間部分都是 $e^{-i\omega t}$。每個短天線都是小電偶極，計算過程一模一樣：套公式、做泰勒展開取領先項、算 $Z$。

**Step 1：不同之處**（[▶ 42:20](https://youtu.be/ve1NWmgGDuY?t=2540)–[▶ 43:28](https://youtu.be/ve1NWmgGDuY?t=2608)）：現在 $\alpha$ 不是 $\theta$。取排列方向為 $y$ 軸：

$$
\cos\alpha = \hat{\vec{e}}_r\cdot\vec{e}_y = \sin\theta\sin\varphi
$$

所以 $Z_{\text{橫}}$ 和 $Z_{\text{縱}}$ 長相一模一樣，唯一要把 $\cos\theta$ 換成 $\sin\theta\sin\varphi$：

$$
\frac{dP}{d\Omega} \propto \sin^2\theta\,\frac{\sin^2\left(\frac{Nkl\sin\theta\sin\varphi}{2}\right)}{\sin^2\left(\frac{kl\sin\theta\sin\varphi}{2}\right)}
$$

> 以下**不是逐字稿內容**，是依上式推論的分析：橫向排列不再軸對稱。$\left|Z\right|^2$ 在 $\sin\theta\sin\varphi = 0$ 時取極大 $N^2$；配合 $\sin^2\theta$，最強的方向是 $\theta = \frac{\pi}{2}$、$\varphi = 0, \pi$，也就是同時垂直於天線（$s$ 軸）與排列方向（$y$ 軸）的 $\pm x$ 方向。

**兩個來源**（[▶ 43:28](https://youtu.be/ve1NWmgGDuY?t=2608)–[▶ 44:31](https://youtu.be/ve1NWmgGDuY?t=2671)）：不管縱向或橫向，天線陣列輻射的角分布因子有兩部分：
1. **組成分子本身的特色**：全同短天線（近乎理想電偶極），貢獻 $\sin^2\theta$；
2. **$\left|Z\right|^2$**：純粹來自陣列怎麼分布、跟分布的幾何有關，與組成分子的性質無關。

---

## 7. 學期結束

[▶ 54:15](https://youtu.be/ve1NWmgGDuY?t=3255)

電磁學（三）整個學期的課只能到這裡結束——時間不夠，**輻射阻尼**（radiation damping）來不及講；將來有機會會找時間補錄。今天講得太倉促、不好的地方，將來會修正或乾脆重新錄製教學影片。這學期時間實在不夠，連本來要考期末考的今天都拿來講課，課還是講不完（[▶ 54:15](https://youtu.be/ve1NWmgGDuY?t=3255)–[▶ 55:49](https://youtu.be/ve1NWmgGDuY?t=3349)）。

【課本補充】Griffiths §11.2.2（Radiation Reaction）處理的就是輻射阻尼（Abraham–Lorentz 公式），本課沒有講到。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 核心觀念 | 直線天線 = 無窮多個首尾相連的理想電偶極 | 線性疊加 |
| 電偶極（複數） | $\tilde{\vec{E}} = -\frac{i\mu_0\omega I_0s}{4\pi}\frac{\sin\theta}{\mathscr{R}}e^{ik\mathscr{R}}\vec{e}_\theta$ | 電荷守恆 $I = \dot{q}$ |
| 領先項 | $\frac{1}{\mathscr{R}} \to \frac{1}{r}$，$e^{ik\mathscr{R}} \to e^{ikr}e^{-iks'\cos\theta}$，$\sin\theta'\vec{e}_{\theta'} \to \sin\theta\,\vec{e}_\theta$ | 後兩者取 $O\left(1\right)$ |
| 直線天線 | $\propto\frac{e^{ikr}}{r}\sin\theta\,\vec{e}_\theta\int I_0\left(s'\right)e^{-iks'\cos\theta}ds'$ | 不要混淆 $\theta'$、$\theta$ |
| 短天線 | $s \ll \lambda \ll r$，$I_0$ 常數 | 積分 ≈ 長度 × 中心值 |
| 平行線近似 | $r_j = r - jl\cos\alpha$ | 縱向 $\cos\alpha = \cos\theta$，橫向 $\sin\theta\sin\varphi$ |
| 陣列因子 | $\left|Z\right|^2 = \frac{\sin^2\left(Nx/2\right)}{\sin^2\left(x/2\right)}$，$x = -kl\cos\alpha$ | 等比級數 |
| 極大 | $\left|Z\right|^2_{\max} = N^2$ | $x \to 0$ |
| 週期平均 | $\langle\vec{S}\rangle = \frac{1}{2\mu_0}\mathrm{Re}\left(\tilde{\vec{E}}\times\tilde{\vec{B}}^*\right)$ | 複數表示 |
| 角分布 | 組成分子 $\sin^2\theta$ × 幾何 $\left|Z\right|^2$ | 兩個來源 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 電磁學（三）結束 | 第 155 集起：電磁學（四）相對論電動力學 |
| 輻射阻尼（未講） | 講者說將來補錄 |

---

## 附：本集一句話總結

> **直線天線是無窮多個首尾相連的理想電偶極的線性疊加：取 $\frac{1}{\mathscr{R}}$、$e^{ik\mathscr{R}}$、$\sin\theta'\vec{e}_{\theta'}$ 的領先項後，輻射場 $\propto\frac{e^{ikr}}{r}\sin\theta\,\vec{e}_\theta\int I_0e^{-iks'\cos\theta}ds'$，短天線就回到電偶極；$N$ 個全同短天線排成陣列時，平行線近似讓求和變成等比級數，角分布 = 單一電偶極的 $\sin^2\theta$ × 只跟排列幾何有關的陣列因子 $\frac{\sin^2\left(Nx/2\right)}{\sin^2\left(x/2\right)}$（極大 $N^2$）。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」18-3 錄影逐字稿（whisper large-v3-turbo，55:51）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §11.1.2 整理。*
