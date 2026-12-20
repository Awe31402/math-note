---
course: 電磁學（二）（中興大學物理系）
episode: 97
lecture: 電磁學（二）15-1 靜磁學的平等性
date: 2021-06-10（YouTube 上傳日）
video: https://youtu.be/6P_o88ZpkI4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2 畢奧—沙伐定律與兩封閉穩恆電流迴路間之安培作用力（牛頓第三定律對稱形式）
---

# 第 97 集 · 電磁學（二）15-1：靜磁學的平等性（兩封閉穩恆電流迴路互施磁力 $\vec{F}_{12} = -\vec{F}_{21}$ 嚴謹證明與四大基本作用力平等觀）[▶ 影片](https://youtu.be/6P_o88ZpkI4)

← 上一集：[096（例題四）](096-example-4.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[098（靜磁與靜電的對比）](098-magnetostatics-vs-electrostatics.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 97 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（22:49，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭預告電磁學（三）及四大基本作用力觀點
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「靜電學的互易性」→ 静电学的互裔性／互异性、「磁荷」→ 词荷／词赫／磁鹤／词合、「共振腔」→ 共振枪、「畢奧—沙伐定律」→ 比奥沙瓦定律／Dil-Sava／Bilsava、「$d\vec{r}_1$」→ DRE／D21、「$d\vec{r}_2$」→ D22、「花括弧」→ 花瓜壶、「草寫的 $\vec{\mathscr{r}}$」→ 曹写的R／槽写的R、「內積」→ DOT／Bot、「$\cos$」→ 扣算、「單位向量 $\vec{e}_{\mathscr{r}}$」→ 1槽写的2、「上限減下限」→ 上线减下线、「荷」→ 赫。

---

## 本集概要

1. **從靜電學的平等性出發**：回顧庫侖靜電定律中兩點電荷 $q_1, q_2$ 地位平等（$\vec{F}_{12} = -\vec{F}_{21}$），其通俗物理意涵為「**電荷如何發射電場，就如何接收電場——既是發射器，又是接收器**」（後續並發展為靜電學的互易性）。
2. **靜磁學的平等性（兩封閉穩恆電流迴路）**：因自然界尚未發現磁荷，靜磁學的平等性改由兩個通有穩恆電流的封閉迴路 $L_1\left(I_1\right)$ 與 $L_2\left(I_2\right)$ 體現。結合畢奧—沙伐定律與羅倫茲磁力，將 $\vec{F}_{12}$ 寫為雙重封閉線積分，展開三重外積後，利用「改變積分順序 + 暫時固定 $\vec{r}_2$ + 定義 $\vec{\mathscr{r}} = \vec{r}_1 - \vec{r}_2$」嚴謹證明不對稱項積分為零，導得完全對稱的公式 $\vec{F}_{12} = -\vec{F}_{21}$。
3. **跨章節與四大基本作用力展望**：預告本週第三節課（第 100 集）將於「兩迴路間之磁通量（互感）」再次見證靜磁平等性、下學年《電磁學（三）》將於電磁波發射／接收（RLC 天線迴路）見證電磁波平等性；並提升至物理學全景：自然界**四大基本作用力**（電磁、萬有引力、強、弱）的「荷」皆同時是該作用力的發射器與接收器。

---

## 1. 複習靜電學的平等性與電磁波預告

[▶ 00:00](https://youtu.be/6P_o88ZpkI4?t=0)

- **靜電學的平等性**：最初體現於庫侖靜電定律——兩點電荷 $q_1, q_2$ 地位完全平等：
  $$\vec{F}_{12} = -\vec{F}_{21}$$
  - **下標讀法（從右往左讀）** [▶ 00:31](https://youtu.be/6P_o88ZpkI4?t=31)：$\vec{F}_{12}$ 指「第 2 個點電荷加諸於第 1 個點電荷的靜電力」，$\vec{F}_{21}$ 指「第 1 個點電荷加諸於第 2 個點電荷的靜電力」。
  - 靜電學的互易性（reciprocity）骨子裡即是靜電學的平等性。
  - **最通俗的物理意涵** [▶ 01:34](https://youtu.be/6P_o88ZpkI4?t=94)：**電荷如何發射電場，就如何接收電場**；電荷既是電場的發射器（產生電場作用於他者），又是電場的接收器（感受他者電場而受力）。
- **為何靜磁學沒有「庫侖靜磁力定律」？** [▶ 02:36](https://youtu.be/6P_o88ZpkI4?t=156)：若自然界存在磁荷，應有類似庫侖定律的形式；但迄今自然界尚未找到磁荷，因此靜磁學的平等性必須體現在**兩個通有穩恆電流的封閉迴路**之間。
- 【口頭】**《電磁學（三）》預告** [▶ 03:06](https://youtu.be/6P_o88ZpkI4?t=186)：下學年講授電磁波（真空／介質傳播、界面入反折射、波導管、共振腔、電／磁偶極與點電荷輻射）時，亦將看到電磁波的平等性——一個裝置（基本上為 RLC 電流迴路）**如何發射電磁波，就如何接收電磁波**。

---

## 2. 兩封閉穩恆電流迴路間的磁力與嚴謹證明

[▶ 04:37](https://youtu.be/6P_o88ZpkI4?t=277)

### 2.1 物理設定與 $\vec{F}_{12}$ 積分式

考慮兩個通有穩恆電流的封閉迴路：
- 迴路 $L_1$ 通有穩恆電流 $I_1$，迴路 $L_2$ 通有穩恆電流 $I_2$；
- 慣例將迴路繞行方向選為與電流方向一致（此時 $I_1, I_2 > 0$；若刻意取反，電流值取負即可）。

1. **迴路 $L_2$ 在空間任一點 $\vec{r}$ 產生的靜磁場**（畢奧—沙伐定律）[▶ 05:38](https://youtu.be/6P_o88ZpkI4?t=338)：
   $$\vec{B}_2\left(\vec{r}\right) = \frac{\mu_0 I_2}{4\pi}\oint_{L_2} \frac{d\vec{r}_2 \times \left(\vec{r} - \vec{r}_2\right)}{\left|\vec{r} - \vec{r}_2\right|^3}$$
2. **迴路 $L_2$ 施加於迴路 $L_1$ 的總磁力 $\vec{F}_{12}$**（下標從右往左讀；將 $\vec{r} = \vec{r}_1$ 代入 $\vec{B}_2$）[▶ 06:38](https://youtu.be/6P_o88ZpkI4?t=398)：
   $$\vec{F}_{12} = I_1\oint_{L_1} d\vec{r}_1 \times \vec{B}_2\left(\vec{r}_1\right) = \frac{\mu_0 I_1 I_2}{4\pi}\oint_{L_1}\oint_{L_2} \frac{d\vec{r}_1 \times \left[d\vec{r}_2 \times \left(\vec{r}_1 - \vec{r}_2\right)\right]}{\left|\vec{r}_1 - \vec{r}_2\right|^3}$$

### 2.2 展開三重外積

[▶ 08:39](https://youtu.be/6P_o88ZpkI4?t=519) 利用向量三重積恆等式 $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C}$ 拆成兩項：
$$\vec{F}_{12} = \frac{\mu_0 I_1 I_2}{4\pi}\oint_{L_1}\oint_{L_2} \frac{\left[d\vec{r}_1\cdot\left(\vec{r}_1 - \vec{r}_2\right)\right]d\vec{r}_2}{\left|\vec{r}_1 - \vec{r}_2\right|^3} - \frac{\mu_0 I_1 I_2}{4\pi}\oint_{L_1}\oint_{L_2} \frac{\left(d\vec{r}_1\cdot d\vec{r}_2\right)\left(\vec{r}_1 - \vec{r}_2\right)}{\left|\vec{r}_1 - \vec{r}_2\right|^3}$$

- **第二項**：交換下標 $1 \leftrightarrow 2$ 時，$d\vec{r}_1\cdot d\vec{r}_2$ 不變、$\vec{r}_1 - \vec{r}_2$ 變號、分母不變，**已經明顯呈現 $1$ 與 $2$ 地位平等**！
- **第一項**：表面上對 $1, 2$ 不對稱，但我們即將證明**第一項恆為零**。

### 2.3 證明第一項積分為零

[▶ 10:13](https://youtu.be/6P_o88ZpkI4?t=613)

1. **對調積分順序**：因雙重積分收斂（兩迴路不相交），可先對 $L_1$（$d\vec{r}_1$）積分、再對 $L_2$（$d\vec{r}_2$）積分：
   $$\oint_{L_2} d\vec{r}_2 \left[\oint_{L_1} \frac{d\vec{r}_1\cdot\left(\vec{r}_1 - \vec{r}_2\right)}{\left|\vec{r}_1 - \vec{r}_2\right|^3}\right]$$
2. **關鍵觀察：對 $L_1$ 積分時，$\vec{r}_2$ 暫時固定不動** [▶ 11:16](https://youtu.be/6P_o88ZpkI4?t=676)：
   - 定義相對位置向量 $\vec{\mathscr{r}} \equiv \vec{r}_1 - \vec{r}_2$；
   - 因 $\vec{r}_2$ 固定，故微分變化量滿足 $d\vec{r}_1 = d\left(\vec{r}_1 - \vec{r}_2\right) = d\vec{\mathscr{r}}$；
   - 等價於將座標原點平移至固定點 $\vec{r}_2$，於新原點建立球座標觀察 $\vec{\mathscr{r}}$ 的變化 [▶ 14:21](https://youtu.be/6P_o88ZpkI4?t=861)。
3. **化簡分子 $d\vec{\mathscr{r}}\cdot\vec{\mathscr{r}} = \mathscr{r}\,d\mathscr{r}$**（代數與幾何雙重視角）[▶ 14:52](https://youtu.be/6P_o88ZpkI4?t=892)：
   - **純代數法**：寫 $\vec{\mathscr{r}} = \mathscr{r}\,\vec{e}_{\mathscr{r}}$，在球座標下 $d\vec{\mathscr{r}} = d\mathscr{r}\,\vec{e}_{\mathscr{r}} + \mathscr{r}\,d\theta\,\vec{e}_\theta + \mathscr{r}\sin\theta\,d\phi\,\vec{e}_\phi$，與 $\vec{\mathscr{r}}$ 取內積立得 $d\vec{\mathscr{r}}\cdot\vec{\mathscr{r}} = \mathscr{r}\,d\mathscr{r}$；
   - **幾何直觀**：$\left|d\vec{\mathscr{r}}\right|\cos\alpha$ 即微小位移向量 $d\vec{\mathscr{r}}$ 在徑向 $\vec{e}_{\mathscr{r}}$ 上的投影，恰好就是長度 $\mathscr{r}$ 的微分變化量 $d\mathscr{r}$，再乘上 $\left|\vec{\mathscr{r}}\right| = \mathscr{r}$ 即得 $\mathscr{r}\,d\mathscr{r}$。
4. **沿封閉迴路 $L_1$ 積分得零** [▶ 16:24](https://youtu.be/6P_o88ZpkI4?t=984)：
   $$\oint_{L_1} \frac{d\vec{\mathscr{r}}\cdot\vec{\mathscr{r}}}{\mathscr{r}^3} = \oint_{L_1} \frac{\mathscr{r}\,d\mathscr{r}}{\mathscr{r}^3} = \oint_{L_1} \frac{d\mathscr{r}}{\mathscr{r}^2} = \left[-\frac{1}{\mathscr{r}}\right]_{\text{沿封閉迴路 } L_1} = 0$$
   因沿封閉迴路繞回起點，上下限之 $\mathscr{r}$ 值完全相同，相減為零！再對 $L_2$ 積分自然仍為零。

### 2.4 結論：靜磁學的平等性

[▶ 17:27](https://youtu.be/6P_o88ZpkI4?t=1047) 第一項消失後，留下的結果明確展現兩迴路地位平等（符合牛頓第三定律）：
$$\vec{F}_{12} = -\frac{\mu_0 I_1 I_2}{4\pi}\oint_{L_1}\oint_{L_2} \frac{\left(d\vec{r}_1\cdot d\vec{r}_2\right)\left(\vec{r}_1 - \vec{r}_2\right)}{\left|\vec{r}_1 - \vec{r}_2\right|^3} = -\vec{F}_{21}$$

> **通俗物理意涵** [▶ 18:30](https://youtu.be/6P_o88ZpkI4?t=1110)：通有穩恆電流的封閉迴路作為靜磁場的源，**如何發射靜磁場，就如何接收靜磁場——既是靜磁場的發射器，又是靜磁場的接收器**。

---

## 3. 延伸展望：互感磁通量與四大基本作用力之平等性

[▶ 19:01](https://youtu.be/6P_o88ZpkI4?t=1141)

1. **靜磁平等性的另一種體現（預告第 100 集）**：在同樣兩組通有穩恆電流的封閉迴路 $L_1, L_2$ 中，彼此產生的靜磁場穿過對方迴路所圍曲面形成的**磁通量**（互感係數），亦將呈現完全平等的對稱性（$M_{12} = M_{21}$），留待本週第三節課詳述。
2. **自然界四大基本作用力的共通精神** [▶ 20:36](https://youtu.be/6P_o88ZpkI4?t=1236)：
   - 依物理學史發現先後，自然界已知四種基本作用力：**電磁作用力、萬有引力、強作用力、弱作用力**；
   - 每種基本作用力皆有其對應的源，統稱為「**荷**」（charge）——在電磁力中為電荷與封閉迴路電流，在萬有引力中為「引力荷」（課堂思考題：誰是引力荷？）；
   - **所有四種基本作用力皆呈現同樣的平等性**：對應的「荷」既是該作用力的發射器，又是該作用力的接收器——**如何發射，就如何接收**。

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」15-1 錄影逐字稿（whisper large-v3-turbo，22:49）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §5.2 整理。*
