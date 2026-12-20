---
course: 電磁學（一）（中興大學物理系）
episode: 20
lecture: 電磁學（一）7-2 靜電學的理論基礎（三之二）
date: 2020-10-20（YouTube 上傳日）
video: https://youtu.be/EiEt3BLndl4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2.1–2.2.2（pp. 66–71）、§2.2.4（pp. 77–78）（PDF pp. 85–90, 96–97）
---

# 第 20 集 · 電磁學（一）7-2：靜電學的理論基礎（二）——表述三的高斯定律證完、表述四（微分形式） [▶ 影片](https://youtu.be/EiEt3BLndl4)

← 上一集：[019（靜電學的理論基礎三之一）](019-electrostatics-foundations-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[021（靜電學的理論基礎三之三）](021-electrostatics-foundations-3.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 20 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（52:34，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「第 $i$ 項」→ DI項／DI上／Bi上、「點電荷」→ 點電和、「封閉曲面」→ 封閉區面、「被積的變數」→ 被G的變數／對基調的變數、「取值」→ 曲直、「面積元」→ 面積源／面積人／面積圓、「外法線」→ 外發現、「$\cos\alpha$」→ cosθ（口誤後更正）、「$d\phi$」→ 底C、「上下限」→ 上下線、「消得乾乾淨淨」→ 削得干干净净、「連心場」→ 联心厂、「球殼定理」→ 求和定理、「普物課」→ 普务课、「$4\pi$」→ 四拍、「長短」→ 长转、「乘對相消」→ 两两对销／乘對向消、「$\cos\beta$」→ 扣散、「打個岔」→ 打一個差、「一撇」→ 一篇／一批、「場點、源點」→ 长点、原点／圆点（下文依上下文區分「原點」與「源點」）、「習題」→ 實題／細題／喜庭、「$\Omega$ 內」→ 内是Omega内、「代數和」→ 代數核、「靜電場」→ 靜電廠、「高斯定律」→ 高斯定率／高次定律、「庫侖靜電定律」→ 库伦／库轮／故伦／庫人靜電定律、「活見鬼」→ 活见鬼、「時變場」→ 石變場／实电场、「公理」→ 功力、「基本公設」→ 基本公社、「Maxwell」→ 马斯威尔、「微分形式」→ 為分形式／違分形式、「靜磁」→ 静词、「線性疊加」→ 線性疊渣／线性解消、「旋度」→ 全度／选度／權度／懸度、「球座標系」→ 求作標系、「直角座標系」→ 学校座标系、「驗算」→ 验存、「歸根究柢」→ 歸根一些、「擴大到」→ 扩道到、「三維」→ 三位／三倍、「Delta 函數」→ 調查函數、「偏微分」→ 片位分、「公式」→ 表达诗、「推導」→ 推倒。`17:50–18:20`、`28:18–29:37`、`31:40–33:33`、`44:55–45:10` 為板書空檔的 whisper 靜音幻覺字幕（「雞皮 手 there 先去」「今天學禮了」等），正文略過。

> 這一集把**表述三**（積分形式）的第一條——靜電情況的高斯定律積分形式——證完：把封閉曲面 $S$ 上的面積分改用**以點電荷為球心的球面面積元**來看，因為靜電場是**連心場且反平方**，距離的因子消得乾乾淨淨；電荷在 $\Omega$ 內積出 $4\pi$，在 $\Omega$ 外則一正一負兩兩相消為 0。老師強調這**不是**從庫侖定律推導出高斯定律，只是轉換表述形式。接著進入**表述四**（微分形式）：$\nabla\cdot\vec{E} = \rho/\epsilon_0$、$\nabla\times\vec{E} = \vec{0}$，並示範從表述二出發的推導——旋度用「只有發散、沒有打轉」看出為 0，散度用第 014 集的 $4\pi\delta^3$ 恆等式。最後留了一個思考題：積分範圍取 $\Omega$ 和取全空間，結果看起來不一樣，為什麼不矛盾？

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 表述三第一條：靜電高斯定律積分形式（續）](#1-表述三第一條靜電高斯定律積分形式續)
  - [1.1 第 i 項：電荷在 Ω 內](#11-第-i-項電荷在-ω-內)
  - [1.2 第 i 項：電荷在 Ω 外](#12-第-i-項電荷在-ω-外)
  - [1.3 加總得高斯定律](#13-加總得高斯定律)
- [2. 兩個學生提問](#2-兩個學生提問)
  - [2.1 離散的源點為什麼不寫一撇](#21-離散的源點為什麼不寫一撇)
  - [2.2 原點放在曲面外面可以嗎](#22-原點放在曲面外面可以嗎)
- [3. 這不是從庫侖定律推出高斯定律](#3-這不是從庫侖定律推出高斯定律)
- [4. 表述四：微分形式](#4-表述四微分形式)
  - [4.1 表述內容與補寫表述三的第三式](#41-表述內容與補寫表述三的第三式)
  - [4.2 從表述二推導：旋度為 0](#42-從表述二推導旋度為-0)
  - [4.3 從表述二推導：散度為 ρ/ε₀](#43-從表述二推導散度為-ρε₀)
  - [4.4 思考題：Ω 和全空間為什麼不矛盾](#44-思考題ω-和全空間為什麼不矛盾)
- [5. 更正第 018 集的板書](#5-更正第-018-集的板書)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 表述三第一條（高斯定律積分形式）證完 | [▶ 00:00](https://youtu.be/EiEt3BLndl4?t=0) | §2.2.1 Eq. (2.12)–(2.13)（pp. 68–69） |
| Q&A：離散源點不寫一撇；原點放哪都一樣 | [▶ 13:33](https://youtu.be/EiEt3BLndl4?t=813) | — |
| 不是從庫侖定律推出高斯定律 | [▶ 25:02](https://youtu.be/EiEt3BLndl4?t=1502) | — |
| 表述四：$\nabla\cdot\vec{E} = \rho/\epsilon_0$、$\nabla\times\vec{E} = \vec{0}$；由表述二推導 | [▶ 27:42](https://youtu.be/EiEt3BLndl4?t=1662) | §2.2.2 Eq. (2.14)–(2.16)（pp. 70–71）；§2.2.4 Eq. (2.20)（p. 78） |
| 思考題；更正第 018 集板書 | [▶ 47:47](https://youtu.be/EiEt3BLndl4?t=2867) | — |

---

## 1. 表述三第一條：靜電高斯定律積分形式（續）

[▶ 00:00](https://youtu.be/EiEt3BLndl4?t=0)

表述三的第二式（$\oint_L\vec{E}\cdot d\vec{r} = 0$）上一集很快擺平了。第一式（高斯定律積分形式用在靜電）上一集講到：

$$
\oiint_{S}\vec{E}\cdot d\vec{A} = \frac{1}{4\pi\epsilon_0}\sum_{i=1}^{N}q_i\oiint_{S}\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A},\qquad S = \partial\Omega
$$

求和是有限求和，收斂，可以放心和積分交換順序（[▶ 00:31](https://youtu.be/EiEt3BLndl4?t=31)）。接下來一項一項算，每項算完代回去加起來。

只看**第 $i$ 項**：第 $i$ 個點電荷 $q_i$，位置向量 $\vec{r}_i$。兩種情況（[▶ 01:04](https://youtu.be/EiEt3BLndl4?t=64)）：

1. $q_i$ 在 $\Omega$ 裡面，因此被 $S$ 包住；
2. $q_i$ 在 $\Omega$ 外面。

$q_i$ 剛好在面上的情況不考慮，迴避掉（[▶ 01:39](https://youtu.be/EiEt3BLndl4?t=99)）。

### 1.1 第 i 項：電荷在 Ω 內

[▶ 01:39](https://youtu.be/EiEt3BLndl4?t=99)

**設定**（[▶ 02:10](https://youtu.be/EiEt3BLndl4?t=130)）：黃色的封閉曲面 $S = \partial\Omega$ 包住 $q_i$。面積分過程中，被積的變數 $\vec{r}$ 在 $S$ 上取值——這一點要把握住（[▶ 02:40](https://youtu.be/EiEt3BLndl4?t=160)）。

- 把 $S$ 虛擬地做無限細微的分割，每個面積元面積是 $0^+$ 平方，裡面只有一個點（[▶ 03:11](https://youtu.be/EiEt3BLndl4?t=191)）。
- 積到某個面積元時，$\vec{r}$ 就在那一點。分子 $\vec{r} - \vec{r}_i$ 是從 $q_i$ 指向該點的綠色箭頭；分母是它長度的三次方（[▶ 03:41](https://youtu.be/EiEt3BLndl4?t=221)）。
- $d\vec{A}$ 是外法線方向，大小是面積元的面積（[▶ 04:14](https://youtu.be/EiEt3BLndl4?t=254)）。

設 $\vec{r} - \vec{r}_i$ 與 $d\vec{A}$ 的夾角是 $\alpha$，$\left|\vec{r} - \vec{r}_i\right| = R$（[▶ 04:44](https://youtu.be/EiEt3BLndl4?t=284)）：

$$
\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A} = \frac{R\,dA\cos\alpha}{R^3} = \frac{dA\cos\alpha}{R^2}
$$

**關鍵一步**（[▶ 05:17](https://youtu.be/EiEt3BLndl4?t=317)）：$dA\cos\alpha$ 等於多少？

- 輔助思考：以 $q_i$ 為球心、$R$ 為半徑畫一個**正圓球面**（虛線）（[▶ 05:47](https://youtu.be/EiEt3BLndl4?t=347)）。
- 這個球面在那裡截出一小塊面積元，外法線方向正好沿 $\vec{r} - \vec{r}_i$，大小**正好是 $dA\cos\alpha$**（[▶ 06:19](https://youtu.be/EiEt3BLndl4?t=379)）。
- 它是半徑 $R$ 的球面上的面積元，所以大小是 $R^2\sin\theta\,d\theta\,d\phi$（[▶ 06:55](https://youtu.be/EiEt3BLndl4?t=415)）。$\theta$、$\phi$ 是以 $q_i$ 為原點的球座標角。

$$
dA\cos\alpha = R^2\sin\theta\,d\theta\,d\phi
$$

$\sin\theta\,d\theta$ 可以改寫成 $-d\left(\cos\theta\right)$；負號在積分時把上下限顛倒吸收掉，$\cos\theta$ 從 $-1$ 積到 $+1$（[▶ 07:25](https://youtu.be/EiEt3BLndl4?t=445)）。最關鍵的是（[▶ 07:56](https://youtu.be/EiEt3BLndl4?t=476)）：

$$
\frac{dA\cos\alpha}{R^2} = \frac{R^2\sin\theta\,d\theta\,d\phi}{R^2} = \sin\theta\,d\theta\,d\phi
$$

**$R$ 的因子消得乾乾淨淨**。所以 $q_i$ 在 $\Omega$ 內時：

$$
\oiint_{S}\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A} = \int_0^{2\pi}d\phi\int_{-1}^{1}d\left(\cos\theta\right) = 4\pi
$$

> **為什麼 $R$ 消得乾乾淨淨？**（[▶ 08:26](https://youtu.be/EiEt3BLndl4?t=506)）取決於兩個因素的**聯合作用**：
> 1. 靜電力（靜電場）是**連心場**——所以分子是沿 $\vec{r} - \vec{r}_i$ 的向量；
> 2. 它的大小符合**反平方定律**——所以分母剛好是 $R^2$，和球面面積元的 $R^2$ 抵消。
>
> 大一普物學到的**球殼定理**，它的結果其實就反映在這裡（[▶ 08:56](https://youtu.be/EiEt3BLndl4?t=536)）。

> 以下**不是逐字稿內容**，是補充說明：$\sin\theta\,d\theta\,d\phi$ 就是 $d\vec{A}$ 從 $q_i$ 看過去所張的**立體角**（solid angle）$d\Omega_{\text{solid}}$。所以每一項積分其實是在算「封閉曲面從 $q_i$ 看過去所張的總立體角」，從內部看是 $4\pi$。

### 1.2 第 i 項：電荷在 Ω 外

[▶ 08:56](https://youtu.be/EiEt3BLndl4?t=536)

現在 $q_i$ 在黃色封閉曲面外面（[▶ 09:27](https://youtu.be/EiEt3BLndl4?t=567)）。一樣做面積分，$\vec{r}$ 在面上取值。

**兩兩相消**（[▶ 09:59](https://youtu.be/EiEt3BLndl4?t=599)）：從 $q_i$ 出發的一條射線，和曲面相交於兩點（近的一點、遠的一點）。要證明這兩點的積分加起來剛好抵消。

- 兩點的 $\vec{r} - \vec{r}_i$ **方向一模一樣**，長度不同：近的叫 $R_1$，遠的叫 $R_2$（[▶ 10:29](https://youtu.be/EiEt3BLndl4?t=629)、[▶ 11:00](https://youtu.be/EiEt3BLndl4?t=660)）。
- $d\vec{A}$ 是外法線：近的那點夾**鈍角**，$d\vec{A}\cdot\left(\vec{r} - \vec{r}_i\right)$ 是**負**的；遠的那點夾**銳角**，是**正**的（[▶ 11:30](https://youtu.be/EiEt3BLndl4?t=690)）。一負一正。
- 看大小：近點的夾角 $\beta$ 是鈍角，$\left|\cos\beta\right|$ 把面積 $dA$ 化為以 $q_i$ 為球心、$R_1$ 為半徑的球面截出的面積元（[▶ 12:31](https://youtu.be/EiEt3BLndl4?t=751)）。$R_1^2$ 消得乾乾淨淨，得 $-\sin\theta\,d\theta\,d\phi$（[▶ 13:02](https://youtu.be/EiEt3BLndl4?t=782)）。
- 遠點和 1.1 一樣，$R_2^2$ 消掉，得 $+\sin\theta\,d\theta\,d\phi$。

兩者加起來是 0，**兩兩相消**（[▶ 13:33](https://youtu.be/EiEt3BLndl4?t=813)）。所以 $q_i$ 在 $\Omega$ 外時：

$$
\oiint_{S}\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A} = 0
$$

**課堂板書的更正**（第 [022](022-electrostatics-examples-1-2-3.md) 集 [▶ 00:00](https://youtu.be/3EQ4xTacJuQ?t=0)–[▶ 05:34](https://youtu.be/3EQ4xTacJuQ?t=334)）：老師當時把這兩部分的結果寫成「$-4\pi q_i + 4\pi q_i = 0$」，下一週更正說**不對**——鈍角那一側（內積全為負）和銳角那一側（全為正）加起來，絕對值都是曲面從 $q_i$ 看過去所張的**立體角**（老師用方塊 □ 表示），**不是 $4\pi$**；正確寫法是 $-\square\,q_i + \square\,q_i = 0$。本節上面逐對寫成 $\mp\sin\theta\,d\theta\,d\phi$，與更正後的說法一致。

> 以下**不是逐字稿內容**，是補充說明：用立體角的語言，同一個立體角 $d\Omega_{\text{solid}}$ 進入曲面一次、穿出一次，貢獻 $-d\Omega_{\text{solid}} + d\Omega_{\text{solid}} = 0$。如果射線穿過曲面更多次（凹的曲面），進出次數一樣多，照樣兩兩相消。

### 1.3 加總得高斯定律

[▶ 16:38](https://youtu.be/EiEt3BLndl4?t=998)

第 $i$ 項的結果（[▶ 17:10](https://youtu.be/EiEt3BLndl4?t=1030)、[▶ 19:20](https://youtu.be/EiEt3BLndl4?t=1160)）：

$$
\oiint_{S}\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A} =
\begin{cases}
4\pi, & q_i\text{ 在 }\Omega\text{ 中}\\
0 = 0\times 4\pi, & q_i\text{ 不在 }\Omega\text{ 中}
\end{cases}
$$

$i = 1, 2, \ldots, N$ 每一項都這樣算（[▶ 19:52](https://youtu.be/EiEt3BLndl4?t=1192)）。加起來（[▶ 23:27](https://youtu.be/EiEt3BLndl4?t=1407)）：$4\pi$ 和 $\dfrac{1}{4\pi}$ 消掉，外面掛 $\dfrac{1}{\epsilon_0}$；求和裡面，在 $\Omega$ 裡的 $q_i$ 進來，在外面的不見了（[▶ 23:58](https://youtu.be/EiEt3BLndl4?t=1438)）：

$$
\oiint_{S = \partial\Omega}\vec{E}\cdot d\vec{A} = \frac{1}{4\pi\epsilon_0}\sum_{q_i\in\Omega}4\pi q_i = \frac{1}{\epsilon_0}\sum_{q_i\in\Omega}q_i = \frac{Q_\Omega}{\epsilon_0}
$$

$Q_\Omega$ 是在 $\Omega$ 裡面那些 $q_i$ 的**代數和**（[▶ 24:29](https://youtu.be/EiEt3BLndl4?t=1469)）。這就是**高斯定律積分形式用在靜電情況**，也就是表述三的第一式。這樣就從表述二轉換成表述三了（[▶ 25:02](https://youtu.be/EiEt3BLndl4?t=1502)）。

【課本補充】Griffiths §2.2.1（pp. 66–69）用電力線與「點電荷在球心的球面」先得 Eq. (2.12) $\oint\vec{E}\cdot d\vec{a} = q/\epsilon_0$，再說任何包住它的封閉曲面穿過的電力線數一樣，最後疊加得 Eq. (2.13) $\oint\vec{E}\cdot d\vec{a} = Q_{\text{enc}}/\epsilon_0$。課本的論證較直觀，老師的面積元（立體角）論證更嚴謹。

---

## 2. 兩個學生提問

### 2.1 離散的源點為什麼不寫一撇

[▶ 13:33](https://youtu.be/EiEt3BLndl4?t=813)

寫結果前先打個岔。

【Q&A】下課時學生問：表述二第一式的離散形式 $\vec{E}\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\displaystyle\sum_i q_i\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}$ 裡，$\vec{r}_i$ 右上角要不要也寫一撇？（[▶ 14:03](https://youtu.be/EiEt3BLndl4?t=843)）

**答案：不要。** 回到連續的情況看：

- 連續情況的 $\vec{r}\,'$ 是被**積分積掉的變數**。積分就是求和，把不同地點的源加在一起，所以源點 $\vec{r}\,'$ 的值在積分過程中變來變去（[▶ 14:34](https://youtu.be/EiEt3BLndl4?t=874)）。它必須和場點 $\vec{r}$ 區分，不可以用同樣的符號，所以依課本在源點上面寫一撇（[▶ 15:07](https://youtu.be/EiEt3BLndl4?t=907)）。
- 離散情況的 $\vec{r}_i$ 也在變來變去，但它的變化是由**右下角的角標 $i$**（$1, 2, 3, \ldots, N$）表示的，已經不會和 $\vec{r}$ 搞混，所以右上角不用再寫一撇（[▶ 15:37](https://youtu.be/EiEt3BLndl4?t=937)、[▶ 16:08](https://youtu.be/EiEt3BLndl4?t=968)）。

### 2.2 原點放在曲面外面可以嗎

[▶ 19:52](https://youtu.be/EiEt3BLndl4?t=1192)

【Q&A】學生問：為什麼（圖中）座標原點要放在外面？老師反問：那你也可以問為什麼要放在裡面。給一個小習題：自己畫圖，故意把原點放在外面（或裡面），仔細看整個分析（[▶ 20:23](https://youtu.be/EiEt3BLndl4?t=1223)）。

- 原點換了位置，$\vec{r}_i$、$\vec{r}$ 都變了（黃色的那兩條，不是原來白色的），但 **$\vec{r} - \vec{r}_i$ 還是一樣**（[▶ 21:23](https://youtu.be/EiEt3BLndl4?t=1283)）。
- 真正做積分時，起作用的是 $\vec{r} - \vec{r}_i$，不是 $\vec{r}$ 和 $\vec{r}_i$ 個別在哪裡（[▶ 21:55](https://youtu.be/EiEt3BLndl4?t=1315)）。所以完全不在乎原點設在哪裡。
- 合理嗎？正確答案只有一個；不同的人喜歡把原點設在不同地方，分析同一個問題，結論應該一樣才對（[▶ 22:26](https://youtu.be/EiEt3BLndl4?t=1346)）。

【口頭】「我怎麼幫你把那個習題做完了……這個問題問得不錯，可以幫助我們釐清一些觀念。」（[▶ 22:56](https://youtu.be/EiEt3BLndl4?t=1376)）

---

## 3. 這不是從庫侖定律推出高斯定律

[▶ 25:39](https://youtu.be/EiEt3BLndl4?t=1539)

> **千萬不要誤會。** 老師**沒有**把高斯定律推導出來。

- 上一節到現在，是從**庫侖靜電定律 + 線性疊加原則**出發。
- 但庫侖靜電定律**只適用於靜電**；高斯定律**適用於所有情況**，包括時變場（[▶ 26:10](https://youtu.be/EiEt3BLndl4?t=1570)）。
- 從適用於特殊情況（靜場）的定律，推導出適用於所有情況的定律，「那才真的是活見鬼，不可能的事情」（[▶ 26:40](https://youtu.be/EiEt3BLndl4?t=1600)）。
- 老師只是把庫侖靜電定律的表述形式，轉換成表述二，再轉換成表述三而已——得到的是「高斯定律**用在靜電情況**」。

高斯定律是四個 Maxwell 方程的第一個；五條式子是古典電磁學的公理、經驗定律、基本公設，在古典電磁學範圍內沒辦法從更高的原則推出來（[▶ 27:11](https://youtu.be/EiEt3BLndl4?t=1631)；見第 [018](018-em-overview-3.md) 集）。

【口頭】「言下之意，好像到了量子電動力學的領域，就可以把 Maxwell 方程推導出來。你們將來可能會聽過這種說法，那個說法其實也是騙人的。」（[▶ 27:42](https://youtu.be/EiEt3BLndl4?t=1662)）

---

## 4. 表述四：微分形式

[▶ 27:42](https://youtu.be/EiEt3BLndl4?t=1662)

要把表述轉換成微分形式，有兩種轉換方式，兩種都要會（[▶ 28:18](https://youtu.be/EiEt3BLndl4?t=1698)）：

1. 從**表述二**（場的積分公式）出發轉換過來——本集講；
2. 從**表述三**（積分形式）轉換成微分形式。

### 4.1 表述內容與補寫表述三的第三式

[▶ 29:37](https://youtu.be/EiEt3BLndl4?t=1777)

> **表述四（微分形式）**
> $$
> \nabla\cdot\vec{E} = \frac{\rho}{\epsilon_0},\qquad \nabla\times\vec{E} = \vec{0},\qquad \vec{F}_e = q\vec{E}
> $$
> - 第一式：高斯定律微分形式用在靜電情況。
> - 第二式：法拉第定律用在靜電情況。法拉第定律說，靜電就是靜磁，靜磁同時也是靜電（第 016 集），$\partial\vec{B}/\partial t = \vec{0}$，所以 $\nabla\times\vec{E} = \vec{0}$（[▶ 30:08](https://youtu.be/EiEt3BLndl4?t=1808)）。

**補寫**（[▶ 30:08](https://youtu.be/EiEt3BLndl4?t=1808)）：剛才講表述三時漏寫了一個式子。表述三除了兩個積分形式，還應該加上**第三式 $\vec{F}_e = q\vec{E}$**，請大家自動補上。

**線性疊加原則有消失嗎？**（[▶ 30:39](https://youtu.be/EiEt3BLndl4?t=1839)）

- 表述二：線性疊加原則可以拿掉不寫，它隱藏在求和、積分符號裡（第 019 集）。
- 表述三：也沒寫出來，但沒有消失。**積分就是求和**，線性疊加原則已經被隱性地涵蓋在積分符號裡（[▶ 31:10](https://youtu.be/EiEt3BLndl4?t=1870)）。這很重要，不可以把它取消掉。
- 表述四：老師請大家想想，線性疊加原則有消失嗎？（[▶ 31:40](https://youtu.be/EiEt3BLndl4?t=1900)）

> 以下**不是逐字稿內容**，是依第 016 集 §3 推論的答案：沒有消失。表述四的兩個方程是**線性**的（散度、旋度都是線性算符），所以若 $\rho_1$ 產生 $\vec{E}_1$、$\rho_2$ 產生 $\vec{E}_2$，則 $\rho_1 + \rho_2$ 產生 $\vec{E}_1 + \vec{E}_2$。線性疊加原則隱藏在方程的線性裡。

### 4.2 從表述二推導：旋度為 0

[▶ 33:33](https://youtu.be/EiEt3BLndl4?t=2013)

為了講課方便，從表述二第一式的**連續**形式出發；從離散形式出發怎麼推，交給大家。順便練習用課本的相對位置向量 $\vec{\mathscr{r}} = \vec{r} - \vec{r}\,'$ 來寫（[▶ 34:04](https://youtu.be/EiEt3BLndl4?t=2044)）：

$$
\vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint_{\Omega}\rho\left(\vec{r}\,'\right)\frac{\vec{\mathscr{r}}}{\mathscr{r}^3}d^3 r' = \frac{1}{4\pi\epsilon_0}\iiint_{\Omega}\rho\left(\vec{r}\,'\right)\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d^3 r'
$$

**取旋度**：

1. 常數 $\dfrac{1}{4\pi\epsilon_0}$ 拿出去（[▶ 34:36](https://youtu.be/EiEt3BLndl4?t=2076)）。
2. $\nabla$ 是對**場點** $\vec{r}$ 的三個分量取偏微分；積分是對**源點** $\vec{r}\,'$ 積分（積分就是求和，是線性疊加原則的應用，把一個又一個源加起來）（[▶ 35:07](https://youtu.be/EiEt3BLndl4?t=2107)）。偏微分的對象和積分變數**各不相干**，假設行為良好，$\nabla\times$ 可以拿進積分裡（[▶ 35:37](https://youtu.be/EiEt3BLndl4?t=2137)）。
3. 被取旋度的東西裡，$\rho\left(\vec{r}\,'\right)$ 跟 $\vec{r}$ 無關，對 $\vec{r}$ 取旋度時視為常數，拿出來（[▶ 36:09](https://youtu.be/EiEt3BLndl4?t=2169)）：

$$
\nabla\times\vec{E} = \frac{1}{4\pi\epsilon_0}\iiint_{\Omega}\rho\left(\vec{r}\,'\right)\,\nabla\times\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)d^3 r'
$$

**$\nabla\times\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = \vec{0}$**（[▶ 36:40](https://youtu.be/EiEt3BLndl4?t=2200)）：

- **習題（一定要回去算）**：在直角座標中規規矩矩算它的旋度，只要算 $x$ 分量，懂了 $x$ 分量就懂 $y$、$z$ 分量（[▶ 37:12](https://youtu.be/EiEt3BLndl4?t=2232)）。
- **比較簡單的方法**（[▶ 37:42](https://youtu.be/EiEt3BLndl4?t=2262)）：被取旋度的東西裡，$\vec{r}$ 和 $\vec{r}\,'$ 永遠以相減形式出現，所以對 $\vec{r}$ 偏微分等同於對 $\vec{\mathscr{r}}$ 偏微分（第 014、018 集）（[▶ 38:14](https://youtu.be/EiEt3BLndl4?t=2294)）。把 $\vec{\mathscr{r}}$ 當成位置向量，等於把原點平移到 $\vec{r}\,'$；在那裡用**球座標**的旋度公式（第 008 集）驗算，會發現等於 0（[▶ 39:15](https://youtu.be/EiEt3BLndl4?t=2355)、[▶ 40:15](https://youtu.be/EiEt3BLndl4?t=2415)）。
- **直觀理解**（[▶ 40:47](https://youtu.be/EiEt3BLndl4?t=2447)）：$\vec{e}_{\mathscr{r}}/\mathscr{r}^2$ 的空間分佈，是以新原點（$\vec{r}\,'$）為中心向四面八方散出去，**只有散的成分，根本沒有打轉的成分**，所以旋度當然等於 0（[▶ 41:19](https://youtu.be/EiEt3BLndl4?t=2479)）。不相信回去畫圖。

【口頭】老師提醒：先在直角座標中規規矩矩算一遍。代球座標旋度公式萬一眼睛一花少掉一個因子容易弄錯；直角座標不容易錯，看起來麻煩，其實沒那麼麻煩（[▶ 41:49](https://youtu.be/EiEt3BLndl4?t=2509)）。

> 以下**不是逐字稿內容**，是習題 $x$ 分量的計算：$\vec{\mathscr{r}}/\mathscr{r}^3$ 的 $z$ 分量是 $\mathscr{r}_z/\mathscr{r}^3$，$y$ 分量是 $\mathscr{r}_y/\mathscr{r}^3$，$\mathscr{r} = \left(\mathscr{r}_x^2 + \mathscr{r}_y^2 + \mathscr{r}_z^2\right)^{1/2}$。
> $$
> \left[\nabla\times\frac{\vec{\mathscr{r}}}{\mathscr{r}^3}\right]_x = \frac{\partial}{\partial y}\frac{\mathscr{r}_z}{\mathscr{r}^3} - \frac{\partial}{\partial z}\frac{\mathscr{r}_y}{\mathscr{r}^3} = \mathscr{r}_z\left(-\frac{3\mathscr{r}_y}{\mathscr{r}^5}\right) - \mathscr{r}_y\left(-\frac{3\mathscr{r}_z}{\mathscr{r}^5}\right) = 0\qquad\left(\mathscr{r} \neq 0\right)
> $$
> 用到 $\dfrac{\partial}{\partial y}\mathscr{r}^{-3} = -3\mathscr{r}^{-4}\cdot\dfrac{\mathscr{r}_y}{\mathscr{r}}$。

所以 $\nabla\times\vec{E} = \vec{0}$，表述四第二式很快就推出來了（[▶ 43:25](https://youtu.be/EiEt3BLndl4?t=2605)）。

**檢討：旋度為 0 是怎麼來的？**（[▶ 42:22](https://youtu.be/EiEt3BLndl4?t=2542)）它來自表述二第一式；而那個式子追根溯源還是**庫侖靜電定律**告訴我們的。上一節講庫侖定律的性質時說過：靜電力、靜電場用電力線表示，是**直直的**，從正電荷到負電荷，沒有旋轉的成分，所以旋度是 0（[▶ 42:55](https://youtu.be/EiEt3BLndl4?t=2575)）。

【課本補充】Griffiths §2.2.4（pp. 77–78）用點電荷在原點的球座標線積分，得 Eq. (2.19) $\oint\vec{E}\cdot d\vec{l} = 0$ 與 Eq. (2.20) $\nabla\times\vec{E} = \vec{0}$，再用疊加推廣到任意靜電荷分佈。

### 4.3 從表述二推導：散度為 ρ/ε₀

[▶ 43:25](https://youtu.be/EiEt3BLndl4?t=2605)

這個更簡單。改取散度：

1. 不管取旋度還是散度，$\nabla$ 都是對 $\vec{r}$ 的三個分量偏微分；積分（三重積分）是對 $\vec{r}\,'$ 的三個分量積分，各不相干，散度拿進積分裡（[▶ 43:55](https://youtu.be/EiEt3BLndl4?t=2635)）。
2. 對 $\vec{r}$ 偏微分時，$\rho\left(\vec{r}\,'\right)$ 是常數，拿出去（[▶ 44:25](https://youtu.be/EiEt3BLndl4?t=2665)）。
3. 代入數學工具講過的恆等式（第 [014](014-three-dimensional-delta-function.md) 集）$\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{r} - \vec{r}\,'\right)$（[▶ 45:10](https://youtu.be/EiEt3BLndl4?t=2710)），$4\pi$ 是常數拿出來（[▶ 45:41](https://youtu.be/EiEt3BLndl4?t=2741)）：

$$
\nabla\cdot\vec{E} = \frac{1}{4\pi\epsilon_0}\iiint_{\Omega}\rho\left(\vec{r}\,'\right)4\pi\delta^3\left(\vec{r} - \vec{r}\,'\right)d^3 r' = \frac{1}{\epsilon_0}\iiint_{\Omega}\rho\left(\vec{r}\,'\right)\delta^3\left(\vec{r} - \vec{r}\,'\right)d^3 r'
$$

4. 用三維 Delta 函數的性質 2（第 014 集；由一維性質 3 得來）（[▶ 46:11](https://youtu.be/EiEt3BLndl4?t=2771)、[▶ 46:41](https://youtu.be/EiEt3BLndl4?t=2801)）：

$$
\iiint_{\Omega}\rho\left(\vec{r}\,'\right)\delta^3\left(\vec{r} - \vec{r}\,'\right)d^3 r' =
\begin{cases}
\rho\left(\vec{r}\right), & \Omega\text{ 包含 }\vec{r}\,' = \vec{r}\text{ 那一點}\\
0, & \Omega\text{ 不包含}
\end{cases}
$$

（這裡積分變數是 $\vec{r}\,'$，篩選出 $\vec{r}\,' = \vec{r}$ 的值。）

**把積分範圍擴大到全空間**（[▶ 47:47](https://youtu.be/EiEt3BLndl4?t=2867)）：

- $\Omega$ 是什麼意思？是**有靜電荷密度分佈的空間範圍**。老師說一開始這裡就應該寫上 $\Omega$（[▶ 48:18](https://youtu.be/EiEt3BLndl4?t=2898)）。
- 出了 $\Omega$ 就沒有靜電荷，$\rho = 0$，所以只要在 $\Omega$ 內積分（[▶ 48:51](https://youtu.be/EiEt3BLndl4?t=2931)）。
- 但也正因為出了 $\Omega$ 之後 $\rho = 0$，可以**把積分範圍從 $\Omega$ 擴大到全空間**：加進一大堆 0 乘上被積函數，還是 0，不改變積分結果（[▶ 49:22](https://youtu.be/EiEt3BLndl4?t=2962)、[▶ 49:53](https://youtu.be/EiEt3BLndl4?t=2993)）。其實在一開始（表述二的式子）就可以這樣改。
- 積分範圍是全空間，$\vec{r}\,'$ 在整個三維空間中變，**永遠會包含 $\vec{r}\,' = \vec{r}$ 那一點**，所以積分一定是 $\rho\left(\vec{r}\right)$（[▶ 50:24](https://youtu.be/EiEt3BLndl4?t=3024)）：

$$
\nabla\cdot\vec{E} = \frac{\rho\left(\vec{r}\right)}{\epsilon_0}
$$

這就是表述四的第一式。

【課本補充】Griffiths §2.2.2（pp. 70–71）Eq. (2.15)–(2.16) 就是這個推導，課本一開始就把積分取在**全空間**，所以直接得 $\nabla\cdot\vec{E} = \rho/\epsilon_0$。§2.2.1（p. 70）Eq. (2.14) 則用散度定理從積分形式得到同一式（老師說的第二種轉換方式）。

### 4.4 思考題：Ω 和全空間為什麼不矛盾

[▶ 50:56](https://youtu.be/EiEt3BLndl4?t=3056)

> **思考題**：剛才規規矩矩做出來的結果是「$\vec{r} \in \Omega$ 時為 $\rho\left(\vec{r}\right)/\epsilon_0$，否則為 0」；把積分範圍擴大到全空間得到的結果是「永遠是 $\rho\left(\vec{r}\right)/\epsilon_0$」。兩個結果一不一樣？如果不一樣就有鬼了，因為正確答案只有一個。請下課想一想（[▶ 51:28](https://youtu.be/EiEt3BLndl4?t=3088)）。

> 以下**不是逐字稿內容**，是依 $\Omega$ 的定義推論的答案：兩個結果**一樣**。差別只在 $\vec{r} \notin \Omega$ 時，第一個結果給 0、第二個給 $\rho\left(\vec{r}\right)/\epsilon_0$。但 $\Omega$ 的定義就是「有電荷分佈的地方」，$\vec{r} \notin \Omega$ 時本來就 $\rho\left(\vec{r}\right) = 0$，所以第二個結果在那裡也是 0。兩者處處相同。

---

## 5. 更正第 018 集的板書

[▶ 51:28](https://youtu.be/EiEt3BLndl4?t=3088)

【口頭】再耽誤一分鐘。上週第三節課（教學影片 6-3，第 [018](018-em-overview-3.md) 集）複習計算 $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right)$ 的數學時，黑板上寫的式子有錯：「我忘了寫這個」，又是沒有學生指出來（[▶ 52:00](https://youtu.be/EiEt3BLndl4?t=3120)）。（第 [021](021-electrostatics-foundations-3.md) 集開場 `01:02` 老師再次強調並明說：當時板書漏寫了**取散度符號 $\nabla\cdot$**。）

---

## 6. 一頁速查表

### 表述三第一式的證明（第 $i$ 項）

| 情況 | 結果 | 關鍵一步 |
|---|---|---|
| $q_i$ 在 $\Omega$ 內 | $\oiint\frac{\vec{r} - \vec{r}_i}{\left|\vec{r} - \vec{r}_i\right|^3}\cdot d\vec{A} = 4\pi$ | $dA\cos\alpha = R^2\sin\theta\,d\theta\,d\phi$（以 $q_i$ 為球心的球面面積元）；$R^2$ 消掉 ← 連心 + 反平方 |
| $q_i$ 在 $\Omega$ 外 | $= 0$ | 同一射線上近點（鈍角，$-$）與遠點（銳角，$+$）兩兩相消 |
| 加總 | $\oiint_{\partial\Omega}\vec{E}\cdot d\vec{A} = Q_\Omega/\epsilon_0$ | 有限求和可與積分交換；只有 $\Omega$ 內的電荷留下 |

### 表述四（靜電）

| 式子 | 從表述二推導的關鍵 |
|---|---|
| $\nabla\times\vec{E} = \vec{0}$ | $\nabla$ 對 $\vec{r}$、積分對 $\vec{r}\,'$，各不相干；$\nabla\times\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = \vec{0}$（只散不轉；源頭是庫侖力連心） |
| $\nabla\cdot\vec{E} = \rho/\epsilon_0$ | $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{r} - \vec{r}\,'\right)$；積分範圍擴大到全空間後，篩選出 $\rho\left(\vec{r}\right)$ |
| $\vec{F}_e = q\vec{E}$ | 表述三、四都要附上這一式 |

### 觀念

| 觀念 | 內容 |
|---|---|
| 不是推出高斯定律 | 庫侖定律只限靜電，高斯定律普遍成立；只是轉換表述形式，得到「高斯定律用在靜電」 |
| 離散源點 $\vec{r}_i$ 不加撇 | 變化已由角標 $i$ 表示；連續源點 $\vec{r}\,'$ 是積分變數，要加撇和場點 $\vec{r}$ 區分 |
| 原點位置無關 | 只有 $\vec{r} - \vec{r}_i$ 起作用 |
| 線性疊加原則 | 表述二、三：藏在 $\sum$、$\int$ 裡；表述四：藏在方程的線性裡 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 從表述三（積分形式）轉換到表述四（微分形式）；表述五、六 | 第 021 集（7-3 靜電學的理論基礎三之三） |
| 高斯定律積分形式 | 用高斯定律求對稱電荷分佈的電場（Griffiths §2.2.3） |
| $\nabla\times\vec{E} = \vec{0}$ | 靜電位 $V$，$\vec{E} = -\nabla V$（Griffiths §2.3） |

---

## 附：本集一句話總結

> **靜電場連心又反平方，所以封閉曲面上的通量只看包住了多少電荷（內部 $4\pi$、外部兩兩相消）；表述二取旋度得 0（只散不轉），取散度靠 $4\pi\delta^3$ 得 $\rho/\epsilon_0$——這些都只是轉換庫侖定律的表述形式，不是推出高斯定律。**

*筆記依據中興大學物理系「電磁學（一）」7-2 錄影逐字稿（whisper large-v3-turbo，52:34）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.2.1–2.2.2、§2.2.4 整理。*
