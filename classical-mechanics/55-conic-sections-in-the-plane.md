---
course: 理論力學（二）（中興大學物理系，林立）
episode: 55
lecture: 3-2（關於平面中的二次曲線）
date: —
video: https://youtu.be/468iKDXaZWQ
notes: 課本 `Thornton & Marion` Ch. 8 §8.7 (pp. 300–302)
---

# 第 55 集 · 3-2：關於平面中的二次曲線 [▶ 影片](https://youtu.be/468iKDXaZWQ)

← 上一集：[54](54-elliptical-orbits.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[56](56-keplers-third-law-and-closed-orbits.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 55 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:31，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.7, pp. 300–302
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\varepsilon$」聽成「Y／IPSO／1次龍／Epsilon」、「$E$」聽成「1／一」、「$r_3$」聽成「R3」、「量綱」聽成「量剛」、「正圓」聽成「正元／正緣」、「拋物線」聽成「泡物線／毫無線」、「雙曲線」聽成「雙曲／防禦」、「漸近線」聽成「漸進線」、「斜率」聽成「邪律」、「柯伊伯帶（古柏帶）」聽成「捕駁帶」、「判別式」聽成「判別室」、「複變函數論／複數球面」聽成「負辨函數論／負數球面」、「橫截面」聽成「捷面／橫捷面」、「一葉」聽成「一頁」、「圓錐體」聽成「圓錐」等。04:30–06:29、11:45–12:52、19:20–20:32、40:45–42:19 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集先替[第 54 集](54-elliptical-orbits.md)的橢圓軌道收尾（推導出只與半長軸有關的能量公式 $E = -\frac{k}{2a}$ 與直角座標標準式），再完整分析開放型的**拋物線軌道**（$E = 0, \varepsilon = 1$）與**雙曲線軌道**（$E > 0, \varepsilon > 1$），並對比兩者在漸近線上的根本差異；下半場則專題複習**平面中的二次曲線**，介紹旋轉後的判別式 $\Delta = B^2 - AC$，並用「移動焦點（經由複數球面北極）」與「平面截雙圓錐面」兩種直覺視角，將圓、橢圓、拋物線、雙曲線融會貫通。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 橢圓軌道收尾：能量公式與直角座標形式](#1-橢圓軌道收尾能量公式與直角座標形式)
  - [1.1 半長軸、半短軸與能量只取決於半長軸](#11-半長軸半短軸與能量只取決於半長軸)
  - [1.2 轉成直角座標標準式](#12-轉成直角座標標準式)
- [2. 開放型軌道：拋物線與雙曲線](#2-開放型軌道拋物線與雙曲線)
  - [2.1 拋物線軌道](#21-拋物線軌道)
  - [2.2 雙曲線軌道與漸近線](#22-雙曲線軌道與漸近線)
- [3. 太陽系天體與真實宇宙軌道的思考題](#3-太陽系天體與真實宇宙軌道的思考題)
- [4. 平面中的二次曲線專講](#4-平面中的二次曲線專講)
  - [4.1 標準式、一般二次式與判別式](#41-標準式一般二次式與判別式)
  - [4.2 統一視角一：移動焦點與複數球面無窮遠點](#42-統一視角一移動焦點與複數球面無窮遠點)
  - [4.3 統一視角二：平面截雙圓錐面](#43-統一視角二平面截雙圓錐面)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 橢圓軌道收尾 | [▶ 00:00](https://youtu.be/468iKDXaZWQ?t=0) | $a = \frac{k}{2\lvert E\rvert}$、$b = \frac{\lvert l\rvert}{\sqrt{2\mu\lvert E\rvert}}$；推得 $E = -\frac{k}{2a}$ 與正圓特例 $E = -\frac{k}{2r}$；直角座標標準式 | §8.7 Eqs. (8.42)–(8.43), Fig. 8-9 (pp. 301–302) |
| 拋物線軌道 | [▶ 06:29](https://youtu.be/468iKDXaZWQ?t=389) | $E = 0 \implies \varepsilon = 1$；化為 $y^2 = -2r_3\left(x - \frac{r_3}{2}\right)$；半無限且無漸近線 | §8.7 Fig. 8-8 (p. 301) |
| 雙曲線軌道 | [▶ 12:52](https://youtu.be/468iKDXaZWQ?t=772) | $E > 0 \implies \varepsilon > 1$；直角座標標準式；角度上限 $\bar\theta$ 與漸近線斜率 | §8.7 Fig. 8-8 (p. 301) |
| 太陽系分類與思考題 | [▶ 20:32](https://youtu.be/468iKDXaZWQ?t=1232) | 總結四種能量情形、太陽系天體與冥王星；再提新台幣一元打賭（為何看不到正圓與拋物線） | — |
| 平面二次曲線與判別式 | [▶ 25:36](https://youtu.be/468iKDXaZWQ?t=1536) | 軸不正時的一般二次式；判別式 $\Delta = B^2 - AC$；思考題：為何不含 $D, F, G$ | — |
| 兩種幾何統一視角 | [▶ 36:32](https://youtu.be/468iKDXaZWQ?t=2192) | 視角一：固定一焦點、移動另一焦點經複數球面北極；視角二：平面截雙圓錐面 | §8.7 (p. 300 簡述圓錐截線) |

---

## 1. 橢圓軌道收尾：能量公式與直角座標形式

### 1.1 半長軸、半短軸與能量只取決於半長軸

[▶ 00:00](https://youtu.be/468iKDXaZWQ?t=0)

延續[第 54 集](54-elliptical-orbits.md)對束縛軌道（$-\dfrac{\mu k^2}{2l^2} \le E < 0$，$l \neq 0$）的結果：

$$
r_3 = \frac{l^2}{\mu k} > 0, \qquad \varepsilon = \sqrt{1 - \frac{2\lvert E\rvert l^2}{\mu k^2}}, \qquad 0 \le \varepsilon < 1
$$

將 $r_3$ 與 $1 - \varepsilon^2 = \dfrac{2\lvert E\rvert l^2}{\mu k^2}$ 代入半長軸 $a = \dfrac{r_3}{1 - \varepsilon^2}$ 與半短軸 $b = a\sqrt{1 - \varepsilon^2}$（對應課本 Eqs. (8.42)–(8.43), p. 301）：

$$
\boxed{a = \frac{r_3}{1 - \varepsilon^2} = \frac{k}{2\lvert E\rvert}, \qquad b = a\sqrt{1 - \varepsilon^2} = \frac{\lvert l\rvert}{\sqrt{2\mu\lvert E\rvert}}\quad \left(l \neq 0\right)}
$$

> **黑板筆誤更正**：影片 00:40 時黑板原寫正確的 $b = \dfrac{l}{\sqrt{2\mu\lvert E\rvert}}$，但 00:55 處老師誤以為漏寫平方而口述並將分子改成 $l^2$。以下**不是逐字稿內容**，是依代數與量綱驗證的：
> $$b = \frac{k}{2\lvert E\rvert}\sqrt{\frac{2\lvert E\rvert l^2}{\mu k^2}} = \frac{\lvert l\rvert}{\sqrt{2\mu\lvert E\rvert}}$$
> 且檢查量綱：$\left[l\right] = ML^2T^{-1}$，$\left[\sqrt{\mu\lvert E\rvert}\right] = \sqrt{M \cdot ML^2T^{-2}} = MLT^{-1}$，相除得 $\left[\dfrac{l}{\sqrt{2\mu\lvert E\rvert}}\right] = L$（正確，與課本 Eq. (8.43) 一致）；若分子為 $l^2$ 則量綱為 $ML^3T^{-1} \neq L$。黑板下方亦加註思考括弧：「$l = 0 \implies b = 0$，這表示什麼？」——即無角動量時橢圓壓扁為通過力心的直線段。

由 $a = \dfrac{k}{2\lvert E\rvert}$ 並代入 $E = -\lvert E\rvert < 0$，立得**橢圓軌道（含正圓特例）極為實用的總能量公式**[▶ 01:36](https://youtu.be/468iKDXaZWQ?t=96)：

$$
\boxed{E = -\frac{k}{2a}\qquad \left(k > 0\right)}
$$

**物理重點**：束縛軌道的總能量**只取決於半長軸 $a$**，與偏心率 $\varepsilon$（橢圓多扁）無關！
- **特例：正圓軌道**（$E = \min = -\dfrac{\mu k^2}{2l^2} \implies \varepsilon = 0$）：此時 $a = b = r_3 = r = \text{常數}$，立刻回到高中物理熟悉的圓軌道總能量公式：
  $$
  \boxed{E = -\frac{k}{2r}\qquad \left(r = r_3 = \text{常數}\right)}
  $$

---

### 1.2 轉成直角座標標準式

[▶ 02:36](https://youtu.be/468iKDXaZWQ?t=156)

將極座標軌道方程 $\dfrac{r_3}{r} = 1 + \varepsilon\cos\theta$（$0 \le \varepsilon < 1$）代入 $r = \sqrt{x^2 + y^2}$ 與 $\cos\theta = \dfrac{x}{\sqrt{x^2 + y^2}}$，整理配方後即化為大家熟悉的直角座標橢圓標準式（完整推導見[第 54 集 §3](54-elliptical-orbits.md#3-畫出軌道)）：

$$
\boxed{\frac{\left(x + \dfrac{\varepsilon r_3}{1 - \varepsilon^2}\right)^2}{a^2} + \frac{y^2}{b^2} = 1}
$$

- **橢圓中心**：$\left(-\dfrac{\varepsilon r_3}{1 - \varepsilon^2},\, 0\right) = \left(-a\varepsilon,\, 0\right)$，位於原點左側。
- **焦點到中心的距離**：由 $r_{\max} = \dfrac{r_3}{1 - \varepsilon}$ 減去半長軸 $a = \dfrac{r_3}{1 - \varepsilon^2}$ 得
  $$
  r_{\max} - a = \frac{r_3}{1 - \varepsilon} - \frac{r_3}{1 - \varepsilon^2} = \frac{\varepsilon r_3}{1 - \varepsilon^2} = a\varepsilon
  $$
  剛好印證原點（太陽／恆星所在位置）就是橢圓的右側焦點，至此完成**克卜勒行星運動第一定律**的完整證明！

---

## 2. 開放型軌道：拋物線與雙曲線

### 2.1 拋物線軌道

[▶ 06:29](https://youtu.be/468iKDXaZWQ?t=389)

對應能量圖中 $E = 0$ 的情形（沿用[第 52 集](52-keplers-first-law-orbit-types.md)編號為情形 ③；老師本集黑板由上而下改編為 ②），代入 $\varepsilon = \sqrt{1 + \dfrac{2El^2}{\mu k^2}}$ 得 $\varepsilon = 1$。

> 【口頭】[▶ 06:50](https://youtu.be/468iKDXaZWQ?t=410) **術語精準提醒**：老師提醒，當 $0 \le \varepsilon < 1$ 時，$\varepsilon$ 具有橢圓**偏心率（離心率）**的幾何意義；但當 $\varepsilon = 1$（拋物線）或 $\varepsilon > 1$（雙曲線）時，不要再口誤說成「偏心率等於 1」，此時把 $\varepsilon$ 純粹看成軌道方程裡的一個參數較妥當（課本則統稱所有二次曲線的 $\varepsilon$ 為 eccentricity）。

將 $\varepsilon = 1$ 代入軌道方程得

$$
\boxed{\frac{r_3}{r} = 1 + \cos\theta}
$$

代入 $r = \sqrt{x^2 + y^2}$、$\cos\theta = \dfrac{x}{\sqrt{x^2 + y^2}}$ 化為直角座標 [▶ 07:45](https://youtu.be/468iKDXaZWQ?t=465)：

$$
r_3 = r + x \implies \left(r_3 - x\right)^2 = x^2 + y^2 \implies r_3^2 - 2r_3 x + x^2 = x^2 + y^2
$$

$$
\boxed{y^2 = -2r_3\left(x - \frac{r_3}{2}\right)\qquad \left(r_3 > 0\right)}
$$

因為 $r_3 > 0$，右側係數 $-2r_3 < 0$，這是一條**頂點在 $\left(\dfrac{r_3}{2},\, 0\right)$、開口向左的拋物線**！

**極座標定性描點與幾何特色**[▶ 08:32](https://youtu.be/468iKDXaZWQ?t=512)：
- $\theta = 0$：$\dfrac{r_3}{r} = 2 \implies r = \dfrac{r_3}{2}$（頂點／近日點；比同 $r_3$ 的橢圓近日點 $\frac{r_3}{1+\varepsilon}$ 更靠近原點）。
- $\theta = \dfrac{\pi}{2}, \dfrac{3\pi}{2}$：$\cos\theta = 0 \implies r = r_3$（與同 $r_3$ 的橢圓、雙曲線**共同通過** $\left(0, \pm r_3\right)$！）。
- $\dfrac{\pi}{2} < \theta < \pi$：$\cos\theta \in \left(-1, 0\right)$，$1 + \cos\theta > 0$ 且隨 $\theta \to \pi^-$ 趨近 $0^+$，因此 $r$ 持續增大但**始終保持有限**。
- $\theta = \pi$：$1 + \cos\pi = 0 \implies r \to +\infty$。

**關鍵特徵**：拋物線是**半無限（開放）軌道**（右界有限、左端延伸至無窮遠），且只有在角度精確抵達 $\theta = \pi$ 時距離才發散——這正是**拋物線沒有漸近線（asymptote）**的幾何表現 [▶ 11:09](https://youtu.be/468iKDXaZWQ?t=669)。

---

### 2.2 雙曲線軌道與漸近線

[▶ 12:52](https://youtu.be/468iKDXaZWQ?t=772)

對應 $E > 0$ 的情形（沿用[第 52 集](52-keplers-first-law-orbit-types.md)編號為情形 ④；老師本集黑板由上而下改編為 ①），代入得 $\varepsilon = \sqrt{1 + \dfrac{2El^2}{\mu k^2}} > 1$。極座標軌道方程形式不變：

$$
\frac{r_3}{r} = 1 + \varepsilon\cos\theta \qquad \left(\varepsilon > 1\right)
$$

轉成直角座標標準式（黑板直接給出結果）[▶ 13:24](https://youtu.be/468iKDXaZWQ?t=804)：

$$
\boxed{\frac{\left(x - \dfrac{r_3\varepsilon}{\varepsilon^2 - 1}\right)^2}{\left(\dfrac{r_3}{\varepsilon^2 - 1}\right)^2} - \frac{y^2}{\left(\dfrac{r_3}{\sqrt{\varepsilon^2 - 1}}\right)^2} = 1}
$$

> 以下**不是逐字稿內容**，是依極座標與直角座標轉換推導上述標準式的：
> 由 $r_3 = r + \varepsilon x$ 移項平方得 $x^2 + y^2 = r_3^2 - 2\varepsilon r_3 x + \varepsilon^2 x^2$，整理為 $\left(\varepsilon^2 - 1\right)x^2 - 2\varepsilon r_3 x - y^2 = -r_3^2$。兩邊同除 $\varepsilon^2 - 1 > 0$ 並對 $x$ 配方：
> $$\left(x - \frac{r_3\varepsilon}{\varepsilon^2 - 1}\right)^2 - \frac{y^2}{\varepsilon^2 - 1} = \frac{r_3^2\varepsilon^2}{\left(\varepsilon^2 - 1\right)^2} - \frac{r_3^2}{\varepsilon^2 - 1} = \frac{r_3^2}{\left(\varepsilon^2 - 1\right)^2}$$
> 兩邊再同除 $\dfrac{r_3^2}{\left(\varepsilon^2 - 1\right)^2}$，即得上列雙曲線標準式！中心在 $\left(\dfrac{r_3\varepsilon}{\varepsilon^2 - 1},\, 0\right)$（原點右側），吸引型軌道（$r > 0$）對應雙曲線的**左葉**。

**極座標定性描點、禁區角與漸近線**[▶ 14:25](https://youtu.be/468iKDXaZWQ?t=865)：
- $\theta = 0$：$r = \dfrac{r_3}{1 + \varepsilon} < \dfrac{r_3}{2}$（比同 $r_3$ 的拋物線更靠近原點）。
- $\theta = \dfrac{\pi}{2}, \dfrac{3\pi}{2}$：$r = r_3$（同樣經過 $\left(0, \pm r_3\right)$）。
- **檢驗 $\theta = \pi$**：$\dfrac{r_3}{r} = 1 - \varepsilon < 0 \implies r < 0$，違反距離非負！這代表 $\theta = \pi$ 沒有幾何意義。
- **極限角度 $\bar\theta$（漸近線方向）**[▶ 16:00](https://youtu.be/468iKDXaZWQ?t=960)：在第二象限必存在臨界角 $\bar\theta$ 使得分母歸零：
  $$
  1 + \varepsilon\cos\bar\theta = 0 \quad\Longrightarrow\quad \boxed{\cos\bar\theta = -\frac{1}{\varepsilon},\qquad \frac{\pi}{2} < \bar\theta < \pi}
  $$
  > **黑板筆誤更正**：影片 17:00 黑板右側一行誤將此式寫成 $\frac{r_3}{r} = 1 - \varepsilon\cos\bar\theta \equiv 0$（正負號筆誤），應為 $1 + \varepsilon\cos\bar\theta = 0$，才能得到老師緊接著口述的「第二象限角 $\cos\bar\theta = -\frac{1}{\varepsilon} < 0$」。

  所有滿足 $\bar\theta < \theta \le \pi$（以及對稱的 $-\pi \le \theta < -\bar\theta$）的角度都會使 $r < 0$ 而**無幾何意義**；當 $\theta \to \bar\theta^-$ 時，$r \to +\infty$。

**雙曲線與拋物線的核心差異**[▶ 18:06](https://youtu.be/468iKDXaZWQ?t=1086)：
- **共同點**：皆為無界（開放）曲線。
- **差異點**：**拋物線沒有漸近線；雙曲線有漸近線**！而且雙曲線的漸近線斜率正好由 $\bar\theta$ 決定（$\tan\bar\theta = -\sqrt{\varepsilon^2 - 1}$），畫圖時務必記得**漸近線是從雙曲線的中心點出發，而不是從焦點（原點）出發** [▶ 18:20](https://youtu.be/468iKDXaZWQ?t=1100)。

---

## 3. 太陽系天體與真實宇宙軌道的思考題

[▶ 20:32](https://youtu.be/468iKDXaZWQ?t=1232)

老師重畫有效位能 $U_{\text{eff}}\left(r\right)$ 與四條能量線（沿用[第 52 集](52-keplers-first-law-orbit-types.md)編號：① $\min < E < 0$ 橢圓、② $E = \min$ 正圓、③ $E = 0$ 拋物線、④ $E > 0$ 雙曲線；注意老師從第 54 集起在黑板上改由能量高到低編號，即把雙曲、拋物、橢圓、正圓依次標成 ①、②、③、④），總結太陽系與系外行星系統中的各類天體：
- **恆星**（太陽）位居焦點；**八大行星、小行星、衛星、人造衛星、週期彗星**（如哈雷彗星）屬封閉軌道（①、②），才能討論公轉週期。
- **一次性造訪彗星**（一生中只造訪太陽系一次）屬開放軌道（③、④）。

> 【口頭】[▶ 21:32](https://youtu.be/468iKDXaZWQ?t=1292) 老師順帶聊到冥王星（Pluto）從九大行星被「貶」為矮行星：因為它的大小、性質與極大的軌道偏心率都像古柏帶（Kuiper belt）天體；老師幽默笑說最受傷害的大概是占星學家，過去替人算命要看出生時太陽、月亮甚至冥王星的位置，現在冥王星被除名了不知該怎麼辦。

> 【口頭】**思考題（新台幣一元打賭）**[▶ 23:36](https://youtu.be/468iKDXaZWQ?t=1416)：老師再次立下賭注——不論在太陽系或任何系外行星系統，實際觀測上**絕對找不到正圓軌道（②）與拋物線軌道（③）**，只能看到橢圓（①）與雙曲線（④），並提示「答案就寫在能量圖裡」（非逐字稿推論解答詳見[第 53 集 §4](53-keplers-first-law-second-half.md#4-課尾思考題為何真實宇宙不會出現正圓與拋物線軌道)：正圓與拋物線各對應連續能量軸上的孤立單點，測度為零）。

---

## 4. 平面中的二次曲線專講

### 4.1 標準式、一般二次式與判別式

[▶ 25:36](https://youtu.be/468iKDXaZWQ?t=1536)

因行星與彗星軌道正好涵蓋平面上全部三大類**二次曲線（conic sections / quadratic curves）**——橢圓（含正圓特例）、拋物線、雙曲線——老師替大家複習平面二次曲線的通論（原屬物理數學二內容）。「二次」是指用平面直角座標寫出方程時，變數 $x, y$ 最高出現二次項。

高中學過的簡潔標準式（中心或頂點在原點或 $\left(x_0, y_0\right)$）：

$$
\frac{\left(x - x_0\right)^2}{a^2} - \frac{\left(y - y_0\right)^2}{b^2} = 1\text{（雙曲線）},\qquad
\left(y - y_0\right)^2 = \pm 4c\left(x - x_0\right)\text{（拋物線）},\qquad
\frac{\left(x - x_0\right)^2}{a^2} + \frac{\left(y - y_0\right)^2}{b^2} = 1\text{（橢圓／圓）}
$$

**重要前提**[▶ 28:25](https://youtu.be/468iKDXaZWQ?t=1705)：這些標準式之所以乾淨、不含 $xy$ 交叉項，是因為**直角座標軸 $x, y$ 剛好選得與曲線的長短軸或對稱軸平行／垂直**！一旦座標軸選「歪」了（與對稱軸夾了任意角度），三類二次曲線的方程一律變成最一般的二次形式 [▶ 30:22](https://youtu.be/468iKDXaZWQ?t=1822)：

$$
\boxed{Ax^2 + 2Bxy + Cy^2 + Dx + Fy + G = 0}
$$

**判別式（discriminant）**[▶ 30:55](https://youtu.be/468iKDXaZWQ?t=1855)：

$$
\boxed{\Delta \equiv B^2 - AC}
$$

> **係數慣例注意**[▶ 31:15](https://youtu.be/468iKDXaZWQ?t=1875)：因為老師故意把 $xy$ 項係數寫成 $2B$，判別式是 $B^2 - AC$（沒有 $4$）；若課本寫成 $Ax^2 + Bxy + Cy^2 + \cdots = 0$，判別式就會多一個 $4$（$B^2 - 4AC$）。

因為可以證明 **$\Delta$ 在座標變換（平移與旋轉）下，其正負號與是否為零永遠不變**（正的永遠正、負的永遠負、零永遠是零），直接對應三類二次曲線（33:00 老師口誤說反後當場更正）：

| 判別式 $\Delta = B^2 - AC$ | 二次曲線類型 | 標準軸檢驗（$B = 0$ 時 $\Delta = -AC$） |
|---|---|---|
| $\Delta > 0$ | **雙曲線** | $A, C$ 異號（如 $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$） |
| $\Delta = 0$ | **拋物線** | $A$ 或 $C$ 之一為 $0$（如 $y^2 - 4cx = 0$） |
| $\Delta < 0$ | **橢圓（含正圓）** | $A, C$ 同號（如 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$） |

> **課堂思考題**[▶ 34:05](https://youtu.be/468iKDXaZWQ?t=2045)：一般二次方程共有六個係數 $A, B, C, D, F, G$，為何判別式 $\Delta = B^2 - AC$ **完全不涉及 $D, F, G$**？也就是說，只要 $A, B, C$ 固定，無論 $D, F, G$ 怎麼變動，橢圓仍是橢圓、拋物線仍是拋物線、雙曲線仍是雙曲線，為什麼？

> 以下**不是逐字稿內容**，是依座標平移與二次型線性代數推論的：
> 1. 將二次式改寫為矩陣形式 $\vec{r}^T M \vec{r} + \vec{d}^T \vec{r} + G = 0$，其中對稱矩陣 $M = \begin{pmatrix} A & B \\ B & C \end{pmatrix}$，其行列式恰為 $\det M = AC - B^2 = -\Delta$。
> 2. **線性項 $D, F$ 只決定座標平移**（配方把原點移到中心或頂點時，只會改變常數項，完全不改變二次型矩陣 $M$）；**常數項 $G$ 只決定圖形的整體縮放比例**（若剛好取到特殊值則成為退化二次曲線，例如橢圓縮成單點或無實解、雙曲線退化成兩條相交直線）。
> 3. **旋轉座標軸**相當於對 $M$ 做正交相似變換 $R^T M R$，這保持 $M$ 的特徵值 $\lambda_1, \lambda_2$ 及行列式 $\det M = \lambda_1\lambda_2 = -\Delta$ 不變。曲線究竟是封閉（兩特徵值同號，$\Delta < 0$）、單向開放無漸近線（一特徵值為零，$\Delta = 0$）還是兩葉有漸近線（兩特徵值異號，$\Delta > 0$），完全由最高次項的二次型 $M$ 決定，故與 $D, F, G$ 無關。

---

### 4.2 統一視角一：移動焦點與複數球面無窮遠點

[▶ 36:32](https://youtu.be/468iKDXaZWQ?t=2192)

可以用**移動其中一個焦點**的連續變形，直覺理解三大類二次曲線如何彼此過渡：

1. **正圓**：想像成兩個焦點**重合**在圓心。
2. **正圓 $\to$ 橢圓**：固定右側焦點不動，把左側焦點一路向左拉開；兩焦點距離越遠，橢圓越扁、越細長。
3. **橢圓 $\to$ 拋物線**[▶ 38:09](https://youtu.be/468iKDXaZWQ?t=2289)：持續把左側焦點推到**無窮遠點**！在普通 $xy$ 平面上，無窮遠看似四面八方一整圈，但在複變函數論（物理數學三）的**複數球面（黎曼球面，Riemann sphere）**上，所有方向的無窮遠對應同一個點——**球面的北極**。當左焦點抵達北極（無窮遠點）時，橢圓就在左端打開成為**拋物線**。
4. **拋物線 $\to$ 雙曲線**[▶ 39:15](https://youtu.be/468iKDXaZWQ?t=2355)：讓這個焦點繼續跨過複數球面的北極往下走，回到 $xy$ 平面時，它就會**從右側無窮遠處繞回來**！這會把開放曲線的另一端拉出第二葉，拋物線隨即變形為**雙曲線**。

---

### 4.3 統一視角二：平面截雙圓錐面

[▶ 42:19](https://youtu.be/468iKDXaZWQ?t=2539)

第二個經典視角正是「圓錐曲線（conic section）」得名的由來：取一個垂直於黑板平面的截平面，去切一個圓錐面（或上下頂點相接的**雙圓錐面**），依截平面相對底面的傾斜程度，截痕依序變成四種曲線：

| 截平面與圓錐底面的角度 | 截出的曲線 | 備註 |
|---|---|---|
| 平行於底面 | **正圓** | 最對稱的特例 |
| 略微傾斜（傾角小於母線傾角） | **橢圓** | 截痕仍封閉 |
| 剛好平行於圓錐的母線（斜邊） | **拋物線** | 截痕往單側開放延伸 |
| 更加陡峭（傾角大於母線傾角） | **雙曲線** | 同時截到上下兩個對頂圓錐面，產生雙曲線的**兩葉** |

---

## 5. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 幾何意義 |
|---|---|---|
| 橢圓能量與半軸 | $a = \dfrac{k}{2\lvert E\rvert}$，$b = \dfrac{\lvert l\rvert}{\sqrt{2\mu\lvert E\rvert}}$，$E = -\dfrac{k}{2a}$ | 能量只取決於 $a$；正圓特例 $E = -\dfrac{k}{2r}$ |
| 橢圓直角標準式 | $\dfrac{\left(x + a\varepsilon\right)^2}{a^2} + \dfrac{y^2}{b^2} = 1$ | 中心 $\left(-a\varepsilon, 0\right)$，太陽在右側焦點 $\left(0, 0\right)$ |
| 拋物線軌道（$E = 0, \varepsilon = 1$） | $\dfrac{r_3}{r} = 1 + \cos\theta \iff y^2 = -2r_3\left(x - \dfrac{r_3}{2}\right)$ | 開口向左，頂點 $\left(\frac{r_3}{2}, 0\right)$，開放且**無漸近線** |
| 雙曲線軌道（$E > 0, \varepsilon > 1$） | $\dfrac{\left(x - \frac{r_3\varepsilon}{\varepsilon^2-1}\right)^2}{\left(\frac{r_3}{\varepsilon^2-1}\right)^2} - \dfrac{y^2}{\left(\frac{r_3}{\sqrt{\varepsilon^2-1}}\right)^2} = 1$ | 開放且**有漸近線**（自中心出發）；$\cos\bar\theta = -\dfrac{1}{\varepsilon}$ |
| 一般二次曲線判別式 | $Ax^2 + 2Bxy + Cy^2 + Dx + Fy + G = 0$，$\Delta = B^2 - AC$ | $\Delta > 0$ 雙曲、$\Delta = 0$ 拋物、$\Delta < 0$ 橢圓；符號在座標變換下不變 |
| 兩種幾何統一視角 | ① 移動焦點過複數球面北極；② 平面截雙圓錐面 | 圓 $\to$ 橢圓 $\to$ 拋物線 $\to$ 雙曲線的連續過渡 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 橢圓的半長軸 $a$、半短軸 $b$ 與面積 $\pi ab$ | [第 56 集（3-3）](56-keplers-third-law-and-closed-orbits.md)：結合等面積定律導出克卜勒第三定律（$T^2 \propto a^3$）與軌道封閉性 |
| 雙曲線軌道與漸近線角度 $\bar\theta$ | 第 69–70 集（8-1、8-2）：拉塞福散射（反平方力下的開放雙曲軌道與散射角） |

---

## 附：本集一句話總結

> **束縛橢圓的總能量只看半長軸（$E = -\frac{k}{2a}$）；開放軌道中拋物線（$E = 0$）無漸近線而雙曲線（$E > 0$）有漸近線，三者合為平面二次曲線，可由判別式 $\Delta = B^2 - AC$、移動焦點（經複數球面北極）與平面截雙圓錐面三種方式統一理解。**

---

*筆記依據林立教授「理論力學（二）」3-2 錄影逐字稿（whisper large-v3-turbo，45:31）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§8.7 整理。*
