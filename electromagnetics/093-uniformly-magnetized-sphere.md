---
course: 電磁學（二）（中興大學物理系）
episode: 93
lecture: 電磁學（二）14-1 均勻磁化球
date: 2021-06-04（YouTube 上傳日）
video: https://youtu.be/gP3kkKOj38I
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.1 Example 6.1（pp. 275–276，Eq. 6.16；PDF pp. 294–295）、§5.4.1 Example 5.11（pp. 245–247）與 §6.3 線性拆解架構
---

# 第 93 集 · 電磁學（二）14-1：均勻磁化球（上週勘誤、均勻磁化嚴格定義、場量線性拆解與磁純量勢 $W$、套用例題十一求解）[▶ 影片](https://youtu.be/gP3kkKOj38I)

← 上一集：[092（界面上的連接條件）](092-magnetic-boundary-conditions-in-media.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[094（例題一和例題二）](094-examples-1-and-2.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 93 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（59:49，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充、自訂正或批評課本說法
> - `【課本補充】` 課本對應位置或對照資訊
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「均勻磁化球」→ 均匀词画球／均匀瓷画球、「介質」→ 戒指、「磁偶極」→ 词偶级／词欧极／磁烤器、「線電流」→ 限电流、「常向量場」→ 长向量长／长相量场、「體電流」→ 体磁化电流（正常）／發散、「順磁／反磁」→ 顺词／反词、「亥姆霍茲定理」→ Helm-Holtz／HomePods／helm host、「磁向量勢」→ 磁向量式／词向量式、「磁輔助場」→ 磁辅助长／词辅助场、「磁化率 $\chi_m$」→ KiM、「帕松方程」→ prosome／Poson 方程、「拉普拉斯方程」→ Laplace function、「線性拆解」→ 陷阱拆解、「例題十一」→ 立体11、「$\vec{e}_\phi$」→ 1V方向、「$\vec{B}_{\text{外}}$」→ BY／Y加进磁场、「場點／源點」→ 长点／圆点。

---

## 本集概要

1. **上週勘誤（第 088 集 `36:35–39:40`）**：小正圓球體 $\Omega_L$ 內部的電流迴路 $L$ **不是**一條在球內彎來彎去的單一封閉迴路，而是 $N \sim 10^6\text{–}10^8$ 個微小真實磁偶極迴路 $\ell_1, \ell_2, \dots, \ell_N$ 的總和，故積分對各小迴路求和即得總磁偶極矩 $\vec{m} = \sum_{i=1}^N \vec{m}_i$。另提醒上週有幾處將「梯度」口誤為「散度」、「場點」口誤為「源點」。
2. **均勻磁化球題設與記號更新**：半徑 $R$ 的正圓球體呈現均勻磁化 $\vec{M}$，未給介質性質亦未給外加磁場，僅求磁化電流產生之 $\vec{B}_M$。為免與介質外部記號「外」（$\vec{B}_{\text{外}}$）混淆，**自本集起外加靜磁場改記為 $\vec{B}_f$**（原為 $\vec{B}_{\text{外}}$）。
3. **普遍問題（一）：均勻磁化的嚴格定義與界面面電流**：$\vec{M}\left(\vec{r}\right)$ 是「球內非零常向量、球外真空為零」的**分片常向量場**；故體磁化電流 $\vec{J}_M = \nabla\times\vec{M}$ 在球內球外均為 $\vec{0}$，但跨界面不連續使 $\vec{J}_M$ 在邊界發散，物理上化為磁化面電流 $\vec{K}_M = \vec{M}\times\vec{n}$。
4. **普遍問題（二）：總場之線性拆解與磁純量勢 $W$**：反駁課本 "frozen-in"（凍結）說法（順磁／反磁拿掉外場即消磁），指出正確理論依據是**靜磁學方程的線性拆解**；兩次正反套用亥姆霍茲定理證明 $\vec{B}_{\mathrm{tot}} = \vec{B}_f + \vec{B}_M$ 與 $\vec{H}_{\mathrm{tot}} = \vec{H}_f + \vec{H}_M$，並導出磁化部分 $\nabla\times\vec{H}_M = \vec{0}$、$\nabla\cdot\vec{H}_M = -\nabla\cdot\vec{M}$，從而引入**磁純量勢 $W$**（$\vec{H}_M = -\nabla W$，滿足 $\nabla^2 W = \nabla\cdot\vec{M}$，當 $\nabla\cdot\vec{M} = 0$ 時化為拉普拉斯方程）。
5. **均勻磁化球求解（Griffiths Example 6.1）**：面電流 $\vec{K}_M = M\sin\theta\,\vec{e}_\phi$ 與第 077–078 集例題十一（旋轉帶電球殼 $\vec{K} = \sigma\omega R\sin\theta\,\vec{e}_\phi$）數學形式完全一致，直接以 $\sigma R\vec{\omega} \leftrightarrow \vec{M}$、$\vec{m} = \frac{4}{3}\pi R^3\vec{M}$ 套用，立得**球內均勻磁場 $\vec{B}_{\text{內}} = \frac{2}{3}\mu_0\vec{M}$**、**球外精確理想磁偶極場**。

---

## 1. 上週勘誤修正（第 088 集 `36:35–39:40`）

[▶ 00:00](https://youtu.be/gP3kkKOj38I?t=0)

講者首先修正上週第一堂課（[第 088 集](088-answering-two-old-questions.md)，教學影片 13-1 約 `36:35–39:40`）推導小正圓球體 $\Omega_L$ 內平均磁場 $\langle\vec{B}_M\rangle$ 時的一處口頭解說失誤：

- **原解說失誤**：在將 $\int_{\Omega_L} \left(\cdots\right) \vec{J}_M\,d^3 r'$ 寫成線電流形式 $\oint_L I_M\,\vec{r}'\times d\vec{r}'$ 後，曾口頭形容封閉迴路 $L$ 是一條在小球 $\Omega_L$ 內「彎來彎去的一整條封閉迴路」。
- **正確圖像** [▶ 01:30](https://youtu.be/gP3kkKOj38I?t=90)：
  - $\Omega_L$ 是以**場點**為球心、半徑 $L$ 滿足「宏觀短、微觀長」的小正圓球體，其內部布滿 $N$ 個大體整齊排列（足以對抗熱擾動）的微小真實磁偶極迴路，數量級約為 $N \sim 10^6\text{–}10^8$（甚至更多）。
  - 因此 $L$ 並非單一長迴路，而是這 $N$ 個微小封閉迴路的集合：
    $$L = \ell_1 + \ell_2 + \cdots + \ell_i + \cdots + \ell_N$$
  - 對應積分應寫成對每一個微小迴路 $\ell_i$ 求和 [▶ 04:05](https://youtu.be/gP3kkKOj38I?t=245)：
    $$\sum_{i=1}^N I_{M,i}\oint_{\ell_i} \vec{r}'\times d\vec{r}' = \sum_{i=1}^N 2 I_{M,i}\int_{S_i} d\vec{a}' = 2\sum_{i=1}^N \vec{m}_i = 2\vec{m}$$
    其中 $\vec{m}_i = I_{M,i}\int_{S_i} d\vec{a}'$ 是第 $i$ 個小迴路的磁偶極矩，$\vec{m}$ 即為 $\Omega_L$ 內的總磁偶極矩。
- 【口頭】**其他小口誤提醒** [▶ 05:07](https://youtu.be/gP3kkKOj38I?t=307)：上週講課另有幾處口誤，例如明明應為「取梯度」說成「取散度」（見 §4.2 亥姆霍茲定理第一項），以及「場點」誤唸成「源點」，請自行更正。

---

## 2. 均勻磁化球題設與新記號約定

[▶ 05:37](https://youtu.be/gP3kkKOj38I?t=337)

### 2.1 問題敘述

一個半徑為 $R$ 的正圓球體介質，受外加靜磁場磁化後呈現**均勻磁化**狀態（磁化強度向量為常數向量 $\vec{M}$）。請求出**此介質被磁化出來的磁化電流**在空間中各點所產生的靜磁場 $\vec{B}_M\left(\vec{r}\right)$。

### 2.2 題設特色與符號修正

- **兩項「刻意不給」的資訊** [▶ 06:39](https://youtu.be/gP3kkKOj38I?t=399)：
  1. **介質性質完全沒給**（線性／非線性、均勻／非均勻、各向同性／各向異性均未說明）；
  2. **外加靜磁場長相完全沒給**。
  - 只直接給定「磁化後的最終狀態 $\vec{M}$」，要求計算的純粹是該磁化狀態所對應之磁化電流產生的靜磁場 $\vec{B}_M$。此類問法亦常見於課本第六章的習題中。
- **重要符號更改** [▶ 07:43](https://youtu.be/gP3kkKOj38I?t=463)：
  - 過去外加靜磁場右下角記為「外」（$\vec{B}_{\text{外}}$）；
  - 因後續例題需區分「介質內部（$\vec{B}_{\text{內}}$）」與「介質外部（$\vec{B}_{\text{外}}$）」，為避免兩個「外」字混淆，**自本集起外加靜磁場一律改記為 $\vec{B}_f$**（下標 $f$ 對應自由／傳導來源），而下標「外」專指**介質外部空間**。

在正式求解均勻磁化球之前，講者先花兩大段時間剖析由本題引出的**兩個具有普遍意義的觀念問題**。

---

## 3. 普遍問題（一）：均勻磁化的嚴格定義與界面面電流

[▶ 10:18](https://youtu.be/gP3kkKOj38I?t=618)

與上學期第四章「均勻極化」完全類比：

1. **切勿籠統寫成「$\vec{M}\left(\vec{r}\right) = \text{非零常向量}$」** [▶ 10:48](https://youtu.be/gP3kkKOj38I?t=648)：
   - 若那樣寫，意味著全三維空間皆為非零常向量場，這在嚴格意義上是錯的——介質外部是真空，真空不會被磁化！
   - **嚴格寫法**應為分片常向量場：
     $$\vec{M}\left(\vec{r}\right) = \begin{cases} \vec{M}_0 \;\left(\text{非零常向量}\right), & \vec{r} \text{ 在介質內} \\[4pt] \vec{0}, & \vec{r} \text{ 在介質外（真空）} \end{cases}$$
2. **均勻磁化狀態的磁化電流特色** [▶ 12:51](https://youtu.be/gP3kkKOj38I?t=771)：
   - **介質外（真空）**：$\vec{J}_M = \vec{0}$。
   - **介質內**：因 $\vec{M}$ 為常向量，故體磁化電流密度 $\vec{J}_M = \nabla\times\vec{M} = \vec{0}$。
     - 【口頭】課堂思考題 [▶ 13:54](https://youtu.be/gP3kkKOj38I?t=834)：請拋開旋度計算，直接從[第 087 集](087-physical-origin-of-bound-currents.md)相鄰微小電流迴路相消的物理圖像，直觀理解為何均勻磁化介質內部 $\vec{J}_M = \vec{0}$。
   - **交界面上**：由於 $\vec{M}\left(\vec{r}\right)$ 跨越介質與真空的交界面時發生不連續跳變，若硬要在界面上討論體電流密度 $\vec{J}_M$，其強度會**發散**，代表界面上存在**磁化面電流密度** $\vec{K}_M = \vec{M}\times\vec{n}$。
   - **體電流擠壓成面電流之回顧** [▶ 14:56](https://youtu.be/gP3kkKOj38I?t=896)：設厚度為 $\ell$ 的薄層內有體電流密度 $J$，保持流過截面的總電流（單位寬度為 $\ell J$）有限不外流，將厚度 $\ell \to 0^+$ 擠壓成幾何曲面，則欲使 $\ell J$ 維持有限值 $K$，體電流密度 $J$ 必趨於發散——這正是界面上 $\vec{J}_M$ 發散對應有限面電流 $\vec{K}_M$ 的幾何緣由。

---

## 4. 普遍問題（二）：總場的線性拆解框架與磁純量勢 $W$

[▶ 17:01](https://youtu.be/gP3kkKOj38I?t=1021)

### 4.1 批評課本「Frozen-in（凍結）」說法，改立線性拆解觀點

- 實驗者在空間中施加外加靜磁場 $\vec{B}_f$ 使介質磁化，磁化電流進而於介質內外產生磁化靜磁場 $\vec{B}_M$。
- 若用儀器實際測量空間中各點磁場，儀器無法把兩者分開，測得的一定是總靜磁場：
  $$\vec{B}_{\mathrm{tot}} = \vec{B}_f + \vec{B}_M$$
- 【口頭】**對課本「Frozen-in」用詞的批評** [▶ 19:43](https://youtu.be/gP3kkKOj38I?t=1183)：
  - 課本（Griffiths 第六章若干習題，如 Prob. 6.9）常說假設磁化 $\vec{M}$ 被「frozen-in（凍結）」在物質中；
  - 講者指出此說法對實際的**順磁**與**反磁**物質並不切實際——一旦關掉外加磁場 $\vec{B}_f$，$\vec{M}$ 會立刻消失、回復未磁化狀態，根本「凍結不住」。
- **正確的理論立場** [▶ 21:16](https://youtu.be/gP3kkKOj38I?t=1276)：
  - 外加靜磁場 $\vec{B}_f$ **不拿掉**、介質維持磁化狀態；雖然儀器測到的是 $\vec{B}_{\mathrm{tot}}$，但靜磁學基本方程是**線性的**，既可線性疊加，亦可**線性拆解**。
  - 我們做理論分析時，利用線性拆解在紙上（或腦中）把 $\vec{B}_{\mathrm{tot}}$ 拆成 $\vec{B}_f + \vec{B}_M$，專門把磁化部分 $\vec{B}_M$ 獨立挑出來計算。
  - **記號強調** [▶ 24:24](https://youtu.be/gP3kkKOj38I?t=1464)：為強化觀念，凡屬「總量」者下標一律明確寫出 $\mathrm{tot}$（$\vec{J}_{\mathrm{tot}}, \vec{B}_{\mathrm{tot}}, \vec{A}_{\mathrm{tot}}, \vec{H}_{\mathrm{tot}}$）。

### 4.2 兩次套用亥姆霍茲定理：$\vec{B}$、$\vec{A}$ 與 $\vec{H}$ 的嚴謹拆解

[▶ 23:54](https://youtu.be/gP3kkKOj38I?t=1434)

一切線性拆解皆從「老天爺不區分、我們理論分析刻意拆開」的總穩恆電流出發（每一項均滿足散度為零）：
$$\vec{J}_{\mathrm{tot}} = \vec{J}_f + \vec{J}_M \qquad \left(\nabla\cdot\vec{J}_{\mathrm{tot}} = \nabla\cdot\vec{J}_f = \nabla\cdot\vec{J}_M = 0\right)$$

#### （1）靜磁場 $\vec{B}_{\mathrm{tot}} = \vec{B}_f + \vec{B}_M$ 與磁向量勢 $\vec{A}_{\mathrm{tot}} = \vec{A}_f + \vec{A}_M$

由基本方程 $\nabla\cdot\vec{B}_{\mathrm{tot}} = 0$ 與 $\nabla\times\vec{B}_{\mathrm{tot}} = \mu_0\left(\vec{J}_f + \vec{J}_M\right)$，先**正向套用亥姆霍茲定理** [▶ 28:00](https://youtu.be/gP3kkKOj38I?t=1680)（並特意寫出兩個 $+0$）：
$$\vec{B}_{\mathrm{tot}}\left(\vec{r}\right) = \underbrace{\frac{1}{4\pi}\nabla\times\int \frac{\mu_0\vec{J}_f\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + 0}_{\equiv\,\vec{B}_f\;\text{（第一式）}} + \underbrace{\frac{1}{4\pi}\nabla\times\int \frac{\mu_0\vec{J}_M\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + 0}_{\equiv\,\vec{B}_M\;\text{（第二式）}}$$

再對第一式與第二式**反向套用亥姆霍茲定理** [▶ 30:03](https://youtu.be/gP3kkKOj38I?t=1803)，即可嚴謹讀出各自的散度與旋度：
$$\begin{cases} \nabla\cdot\vec{B}_f = 0 \\ \nabla\times\vec{B}_f = \mu_0\vec{J}_f \end{cases}, \qquad \begin{cases} \nabla\cdot\vec{B}_M = 0 \\ \nabla\times\vec{B}_M = \mu_0\vec{J}_M \end{cases}$$

因三者散度皆為零，各自對應的磁向量勢水到渠成（且取上述積分形式時三者均滿足庫侖規範 $\nabla\cdot\vec{A} = 0$）[▶ 31:35](https://youtu.be/gP3kkKOj38I?t=1895)：
$$\vec{A}_{\mathrm{tot}} = \vec{A}_f + \vec{A}_M$$

#### （2）磁輔助場 $\vec{H}_{\mathrm{tot}} = \vec{H}_f + \vec{H}_M$

[▶ 32:36](https://youtu.be/gP3kkKOj38I?t=1956) 最容易令人困惑的是：磁輔助場 $\vec{H}$ 明明是透過總場定義的
$$\vec{H}_{\mathrm{tot}} \equiv \frac{1}{\mu_0}\vec{B}_{\mathrm{tot}} - \vec{M}$$
為何也能拆成外加部分加磁化部分？同樣對 $\vec{H}_{\mathrm{tot}}$（滿足 $\nabla\times\vec{H}_{\mathrm{tot}} = \vec{J}_f$、$\nabla\cdot\vec{H}_{\mathrm{tot}} = -\nabla\cdot\vec{M}$）**先正向、後反向套用亥姆霍茲定理**：
$$\vec{H}_{\mathrm{tot}}\left(\vec{r}\right) = \underbrace{\frac{1}{4\pi}\nabla\times\int \frac{\vec{J}_f\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + 0}_{\equiv\,\vec{H}_f\;\text{（第三式）}} + \underbrace{0 - \frac{1}{4\pi}\nabla\int \frac{-\nabla'\cdot\vec{M}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'}_{\equiv\,\vec{H}_M\;\text{（第四式）}}$$

反向套用亥姆霍茲定理讀出 $\vec{H}_f$ 與 $\vec{H}_M$ 的旋度與散度 [▶ 34:41](https://youtu.be/gP3kkKOj38I?t=2081)：
$$\begin{cases} \nabla\times\vec{H}_f = \vec{J}_f \\ \nabla\cdot\vec{H}_f = 0 \end{cases}, \qquad \begin{cases} \nabla\times\vec{H}_M = \vec{0} \\ \nabla\cdot\vec{H}_M = -\nabla\cdot\vec{M} \end{cases}$$

至於磁化強度向量 $\vec{M}$，依定義單純屬於磁化部分，外加部分為零（若要形式對齊可寫為 $\vec{M} = \vec{0} + \vec{M}$）。另強調磁化率定義式 $\vec{M} = \chi_m\vec{H}_{\mathrm{tot}}$（各向異性時 $\chi_m$ 為二階張量）中的場量**必須是 $\vec{H}_{\mathrm{tot}}$** [▶ 38:45](https://youtu.be/gP3kkKOj38I?t=2325)。

#### （3）三者關係式與邏輯順序自訂正

【口頭】[▶ 39:15](https://youtu.be/gP3kkKOj38I?t=2355)–[▶ 42:19](https://youtu.be/gP3kkKOj38I?t=2539) 講者先在黑板漏寫 $\mu_0$ 括號（立刻更正），接著於下一個黑板開頭主動修正**論證邏輯順序**：
1. **最先成立的是定義式**：$\vec{B}_{\mathrm{tot}} = \mu_0\left(\vec{H}_{\mathrm{tot}} + \vec{M}\right)$；
2. **由第一式與第三式直接對照**，得外加部分關係：
   $$\vec{B}_f = \mu_0\vec{H}_f$$
3. **將總場關係式減去外加部分關係式**（而非從第四式直接猜出），才嚴謹導得磁化部分關係：
   $$\vec{B}_M = \mu_0\left(\vec{H}_M + \vec{M}\right)$$

### 4.3 總場與磁化部分之方程整理、連接條件與磁純量勢 $W$

[▶ 42:49](https://youtu.be/gP3kkKOj38I?t=2569)

| 項目 | 總場部分（$\mathrm{tot}$） | 磁化部分（$M$） |
|---|---|---|
| 基本方程（$\vec{B}$） | $\nabla\cdot\vec{B}_{\mathrm{tot}} = 0$，$\nabla\times\vec{B}_{\mathrm{tot}} = \mu_0\vec{J}_{\mathrm{tot}}$ | $\nabla\cdot\vec{B}_M = 0$，$\nabla\times\vec{B}_M = \mu_0\vec{J}_M$ |
| 基本方程（$\vec{H}$） | $\nabla\times\vec{H}_{\mathrm{tot}} = \vec{J}_f$，$\nabla\cdot\vec{H}_{\mathrm{tot}} = -\nabla\cdot\vec{M}$ | **$\nabla\times\vec{H}_M = \vec{0}$**，$\nabla\cdot\vec{H}_M = -\nabla\cdot\vec{M}$ |
| 與 $\vec{M}$ 之關係 | $\vec{B}_{\mathrm{tot}} = \mu_0\left(\vec{H}_{\mathrm{tot}} + \vec{M}\right)$ | $\vec{B}_M = \mu_0\left(\vec{H}_M + \vec{M}\right)$ |
| 法向連接條件 | $B_{\mathrm{tot},\perp}$ 連續 $\iff H_{\mathrm{tot},\perp} + M_\perp$ 連續 | $B_{M,\perp}$ 連續 $\iff H_{M,\perp} + M_\perp$ 連續 |
| 切向連接條件 | $\vec{H}_{\mathrm{tot},1\parallel} - \vec{H}_{\mathrm{tot},2\parallel} = \vec{K}_f\times\vec{n}$ | **$\vec{H}_{M,\parallel}$ 連續**（因 $\nabla\times\vec{H}_M = \vec{0}$；但 $\vec{B}_{M,\parallel}$ 因 $\vec{K}_M$ 未必連續） |

#### 磁純量勢 $W$ 與帕松／拉普拉斯方程解法 [▶ 45:24](https://youtu.be/gP3kkKOj38I?t=2724), [▶ 49:26](https://youtu.be/gP3kkKOj38I?t=2966)

- **總場特例（當空間中處處無傳導電流 $\vec{J}_f = \vec{0}$ 時）**：$\nabla\times\vec{H}_{\mathrm{tot}} = \vec{0}$，其數學性質與靜電場完全相同，故可引入純量場 $W$（刻意不用 $U$ 以免與靜電勢混淆），令：
  $$\vec{H}_{\mathrm{tot}} = -\nabla W \implies \nabla^2 W = \nabla\cdot\vec{M}$$
  此式形式上即為**帕松方程**（Poisson's equation）；若進一步滿足 $\nabla\cdot\vec{M} = 0$，則簡化為**拉普拉斯方程**（Laplace's equation）$\nabla^2 W = 0$，上學期第三章學過的分離變數法等求解技巧全部可以直接搬來用！解出 $W \to$ 取負梯度得 $\vec{H}_{\mathrm{tot}} \to$ 代回定義式得 $\vec{B}_{\mathrm{tot}}$。
- **磁化部分（普遍成立，不需 $\vec{J}_f = \vec{0}$！）**：因為線性拆解後**恆有 $\nabla\times\vec{H}_M = \vec{0}$**，故 $\vec{H}_M$ 本身數學性質永遠跟靜電場一模一樣！必可引入純量勢 $W$：
  $$\vec{H}_M = -\nabla W \implies \nabla^2 W = \nabla\cdot\vec{M}$$
  特別是在介質內外皆有 $\nabla\cdot\vec{M} = 0$（例如均勻磁化）的情況下，$W$ 滿足拉普拉斯方程 $\nabla^2 W = 0$；配合上述界面連接條件（$H_{M,\parallel}$ 連續與 $H_{M,\perp} + M_\perp$ 連續）解出 $W$ 後，即可依序求出 $\vec{H}_M$ 與 $\vec{B}_M = \mu_0\left(\vec{H}_M + \vec{M}\right)$，全程不受外加場 $\vec{B}_f$ 干擾。

---

## 5. 均勻磁化球求解：直接套用例題十一

[▶ 54:33](https://youtu.be/gP3kkKOj38I?t=3273)

【課本補充】對應 Griffiths 4th Ed. **§6.2.1 Example 6.1**（pp. 275–276，Fig. 6.12，Eq. 6.16）。

### 5.1 座標選取與磁化電流

- 原點置於球心，選 $+z$ 軸沿常向量 $\vec{M}$ 方向，則：
  $$\vec{M}\left(\vec{r}\right) = \begin{cases} M\vec{e}_z, & r < R \\ \vec{0}, & r > R \end{cases}$$
- **磁化體電流密度**：球內、球外均為 $\vec{J}_M = \nabla\times\vec{M} = \vec{0}$。
- **磁化面電流密度**（球面 $r = R$ 上，外法向量 $\vec{n} = \vec{e}_r$）：
  $$\vec{K}_M = \vec{M}\times\vec{e}_r = M\left(\vec{e}_z\times\vec{e}_r\right) = M\sin\theta\,\vec{e}_\phi$$

### 5.2 與第五章例題十一（旋轉均勻帶電球殼）精確對照

[▶ 55:39](https://youtu.be/gP3kkKOj38I?t=3339)

回顧四週前的[第 077 集](077-magnetostatics-example-11.md)（10-1 `20:35` 起）與[第 078 集](078-magnetostatics-triangle-and-uniqueness.md)（10-2 至 `18:30`）所解的**例題十一**（Griffiths Example 5.11）：半徑 $R$、均勻面電荷密度 $\sigma$ 的正圓球殼以等角速度 $\vec{\omega} = \omega\vec{e}_z$ 繞 $z$ 軸旋轉，同樣無體電流，僅於球面 $r = R$ 上有面電流：
$$\vec{K} = \sigma\omega R\sin\theta\,\vec{e}_\phi$$

兩題數學形式完全相同，連同方向一併對照即得精確替換字典：
$$\sigma R\vec{\omega} \;\longleftrightarrow\; \vec{M}$$

又因均勻磁化球之總磁偶極矩為磁化強度向量乘上球體積 [▶ 58:44](https://youtu.be/gP3kkKOj38I?t=3524)：
$$\vec{m} = \frac{4}{3}\pi R^3 \vec{M}$$

### 5.3 直接寫出球內外之 $\vec{A}_M$ 與 $\vec{B}_M$

將例題十一的結果直接依 $\sigma R\vec{\omega} \to \vec{M}$ 替換（並以 $\vec{m} = \frac{4}{3}\pi R^3\vec{M}$ 改寫球外形式）[▶ 58:13](https://youtu.be/gP3kkKOj38I?t=3493)：

1. **球內（$r < R$）**：
   $$\vec{A}_{\text{內}}\left(\vec{r}\right) = \frac{\mu_0}{3}\left(\vec{M}\times\vec{r}\right)$$
   $$\vec{B}_{\text{內}}\left(\vec{r}\right) = \frac{2}{3}\mu_0\vec{M} \qquad \left(\text{均勻靜磁場！}\right)$$
2. **球外（$r > R$）**：
   $$\vec{A}_{\text{外}}\left(\vec{r}\right) = \frac{\mu_0 R^3}{3r^3}\left(\vec{M}\times\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$$
   $$\vec{B}_{\text{外}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right] \qquad \left(\text{精確的理想磁偶極場！}\right)$$

> **均勻磁化球的兩大優美性質** [▶ 59:15](https://youtu.be/gP3kkKOj38I?t=3555)：
> 1. **對外**：完全呈現一個位於球心、偶極矩為 $\vec{m} = \frac{4}{3}\pi R^3\vec{M}$ 的**理想磁偶極**之靜磁場；
> 2. **對內**：產生的靜磁場為**均勻靜磁場** $\vec{B}_{\text{內}} = \frac{2}{3}\mu_0\vec{M}$（與均勻極化球體內部均勻電場 $\vec{E}_{\text{內}} = -\frac{1}{3\varepsilon_0}\vec{P}$ 形成鮮明對比，見課本 p. 276 註腳 6）。

---

## 6. 一頁速查表

| 概念 / 結果 | 數學表示 | 備註 |
|---|---|---|
| 第 088 集 $\Omega_L$ 迴路修正 | $L = \sum_{i=1}^N \ell_i$（$N \sim 10^6\text{–}10^8$） | 非單條彎折迴路 |
| 外加靜磁場新記號 | $\vec{B}_f$（原 $\vec{B}_{\text{外}}$） | 「外」留給介質外部 $\vec{B}_{\text{外}}$ |
| 線性拆解架構 | $\vec{B}_{\mathrm{tot}} = \vec{B}_f + \vec{B}_M$，$\vec{H}_{\mathrm{tot}} = \vec{H}_f + \vec{H}_M$ | $\vec{B}_f = \mu_0\vec{H}_f$，$\vec{B}_M = \mu_0\left(\vec{H}_M + \vec{M}\right)$ |
| 磁化輔助場與純量勢 $W$ | $\nabla\times\vec{H}_M = \vec{0} \implies \vec{H}_M = -\nabla W$，$\nabla^2 W = \nabla\cdot\vec{M}$ | 界面上 $H_{M,\parallel}$ 連續、$H_{M,\perp} + M_\perp$ 連續 |
| 均勻磁化球（$r < R$） | $\vec{A}_{\text{內}} = \frac{\mu_0}{3}\left(\vec{M}\times\vec{r}\right)$，$\vec{B}_{\text{內}} = \frac{2}{3}\mu_0\vec{M}$ | 球內為均勻場 |
| 均勻磁化球（$r > R$） | $\vec{A}_{\text{外}} = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$，$\vec{m} = \frac{4}{3}\pi R^3\vec{M}$ | 球外為精確理想磁偶極場 |

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」14-1 錄影逐字稿（whisper large-v3-turbo，59:49）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.2.1 整理。*
