---
course: 電磁學（一）（中興大學物理系）
episode: 31
lecture: 電磁學（一）11-1 靜電學互易性的例題
date: 2020-11-24（YouTube 上傳日）
video: https://youtu.be/T2p4YxOHDbQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Problem 3.50(b)（p. 164）、Problem 3.4（p. 119）、Problem 3.51（p. 165）（PDF pp. 138, 183–184）
---

# 第 31 集 · 電磁學（一）11-1：靜電學互易性的例題（兩任意導體 $V_{AB}=V_{BA}$、球面平均電場）與導體接地的物理意義 [▶ 影片](https://youtu.be/T2p4YxOHDbQ)

← 上一集：[030（靜電學的互易性）](030-electrostatic-reciprocity.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[032（導體的性質補充）](032-properties-of-conductors-supplement.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 31 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（53:37，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Problems 3.4, 3.50(b), 3.51（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「互易性」→ 互異性／呼應性／呼籲性、「共時性／異時性」→ 共識性／意識性／一時性、「$\rho_1, \rho_2$」→ Role 1/Raw 1、「場點／源點」→ 長點／遠點、「草寫的 $\mathscr{r}$」→ 草寫的 R、「球殼定理」→ 球科定理／求格定理／求可定理、「平行板電容器」→ 平行版電容器、「面積元」→ 面積源、「半徑」→ 彈鏡／彈性、「$4\pi R^2$」→ 四台大 R、「$\epsilon_0$」→ Y0／y、「電中性」→ 電動性／電中心。板書空檔（`15:13–17:43`、`20:28–21:28`、`23:32–24:51`、`29:33–30:03`、`40:41–41:41`、`46:50–47:58`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集專門演練**靜電學互易性（Green's reciprocity theorem）**及其前身——庫侖定律**平等性**的經典應用：先補充說明兩組電荷分布 $\Omega_1, \Omega_2$ 在虛擬主觀劃分或異時性實驗中皆**允許空間重疊**；接著完整求解課本 **Problem 3.50(b)**（兩任意形狀、任意有限距離的獨立導體，將同量電荷 $Q$ 分別置於其一並使另一電中性時，必有 $V_{AB} = V_{BA}$）；再用「虛擬均勻面電荷 $\sigma$ ＋庫侖平等性＋球殼定理」的巧招，不硬算任何積分即證明課本 **Problem 3.4**（球外點電荷在球面上的平均電場等於球心處電場；球內點電荷在球面上的平均電場恆為 $\vec{0}$）；最後配合推薦習題 **Problem 3.51** 闡明**導體接地（grounding）**為何可視為離散「打散態」而取 $V = 0$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 靜電學互易性複習與 $\Omega_1, \Omega_2$ 可重疊的自由度](#1-靜電學互易性複習與-omega_1-omega_2-可重疊的自由度)
- [2. 例題一（Griffiths Problem 3.50(b)）：兩任意獨立導體的 $V_{AB} = V_{BA}$](#2-例題一griffiths-problem-350b兩任意獨立導體的-v_ab--v_ba)
- [3. 例題二（Griffiths Problem 3.4）：點電荷在正圓球面上的平均靜電場](#3-例題二griffiths-problem-34點電荷在正圓球面上的平均靜電場)
  - [3.1 小題 (a)：點電荷 $q$ 在球面外（$\left|\vec{r}\right| > R$）](#31-小題-a點電荷-q-在球面外leftrright--r)
  - [3.2 小題 (b)：點電荷 $q$ 在球面內（$\left|\vec{r}\right| < R$）](#32-小題-b點電荷-q-在球面內leftrright--r)
- [4. 導體接地（Grounding）的物理意義與 $V = 0$](#4-導體接地grounding的物理意義與-v--0)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 互易性定理複習，補充 $\Omega_1, \Omega_2$ 可任意空間重疊 | [▶ 00:00](https://youtu.be/T2p4YxOHDbQ?t=0) | Problem 3.50(a)（p. 164） |
| 例題一：兩任意形狀獨立導體證 $V_{AB} = V_{BA}$ | [▶ 05:07](https://youtu.be/T2p4YxOHDbQ?t=307) | Problem 3.50(b)（p. 164） |
| 例題二 (a)：球外點電荷在球面上的平均靜電場（虛擬 $\sigma$＋球殼定理） | [▶ 17:43](https://youtu.be/T2p4YxOHDbQ?t=1063) | Problem 3.4(a)（p. 119） |
| 例題二 (b)：球內點電荷在球面上的平均靜電場（課堂問答） | [▶ 41:41](https://youtu.be/T2p4YxOHDbQ?t=2501) | Problem 3.4(b)（p. 119） |
| 推薦習題 Problem 3.51 與導體「接地」為何取 $V = 0$ | [▶ 47:58](https://youtu.be/T2p4YxOHDbQ?t=2878) | Problem 3.51（p. 165） |

---

## 1. 靜電學互易性複習與 $\Omega_1, \Omega_2$ 可重疊的自由度

[▶ 00:00](https://youtu.be/T2p4YxOHDbQ?t=0)

- **根源**：靜電學的互易性（Green's reciprocity theorem）源自庫侖靜電定律中 $q_1$ 與 $q_2$ 地位相互**平等**的性質。
- **數學表述**（第 30 集已證，對應課本 Problem 3.50(a)）：
  設兩組靜電荷密度分布 $\rho_1\left(\vec{r}\right)$（非零區域 $\Omega_1$）與 $\rho_2\left(\vec{r}\right)$（非零區域 $\Omega_2$）各自單獨產生的靜電勢分別為 $V_1\left(\vec{r}\right)$ 與 $V_2\left(\vec{r}\right)$，則必有
  $$
  \iiint_{\Omega_1} \rho_1\left(\vec{r}\right) V_2\left(\vec{r}\right) d^3r = \iiint_{\Omega_2} \rho_2\left(\vec{r}\right) V_1\left(\vec{r}\right) d^3r
  $$
  兩側積分區域皆可無損擴充為全空間 $\mathbb{R}^3$（因為在各自支援區外 $\rho_1 = 0$ 或 $\rho_2 = 0$，僅多加一堆零）。

- **本集補充強調：$\Omega_1$ 與 $\Omega_2$ 完全允許空間重疊**（[▶ 01:30](https://youtu.be/T2p4YxOHDbQ?t=90)）：
  - $\rho_1, \rho_2$ 可以是真實的實驗配置（**共時性**同時存在，或**異時性**先後進行），也可以是理論分析時在腦中**虛擬主觀認定**的劃分。
  - 若為**虛擬主觀劃分**：面對空間中同一團電荷分布 $\rho\left(\vec{r}\right)$，不僅可以用直線或任意彎曲線將它一分為二指定為 $\rho_1, \rho_2$，甚至可以讓兩者的區域 $\Omega_1, \Omega_2$ **部分重疊**——只要在重疊區域內主觀約定比例（例如重疊區的 $20\%$ 歸 $\rho_1$、$80\%$ 歸 $\rho_2$，或 $30\% / 70\%$），使 $\rho_1 + \rho_2 = \rho$ 即可。
  - 若為**真實的異時性實驗**：今天在空間某區擺放 $\rho_1$ 做實驗一並撤除，明天回來擺放 $\rho_2$ 做實驗二，$\Omega_2$ 當然可以與昨天的 $\Omega_1$ 重疊！

---

## 2. 例題一（Griffiths Problem 3.50(b)）：兩任意獨立導體的 $V_{AB} = V_{BA}$

[▶ 05:07](https://youtu.be/T2p4YxOHDbQ?t=307)

- **題目設定**：
  考慮兩個**形狀任意**、相距**有限但任意距離**、**彼此不相連接**的導體 $C_A$ 與 $C_B$（不可用導線相連，否則兩者加導線將合併為單一導體，電荷可自由流通）。依序進行兩個**異時性**實驗（真實或虛擬皆可）：
  1. **實驗一（$\rho_1 \to V_1$）**：先將總電量 $Q$（$Q \neq 0$，正負皆可）放在 $C_A$ 上，令 $C_B$ 維持電中性。待達靜電平衡後（整個導體為等勢體，見第 29 集性質四），測得 $C_A$ 的靜電勢為 $V_{1A}$、$C_B$ 的靜電勢為 $V_{AB}$。撤除電荷。
  2. **實驗二（$\rho_2 \to V_2$）**：再將**同量**總電荷 $Q$ 反過來放在 $C_B$ 上，令 $C_A$ 維持電中性。待達靜電平衡後，測得 $C_A$ 的靜電勢為 $V_{BA}$、$C_B$ 的靜電勢為 $V_{2B}$。
  - **求證**：
    $$
    V_{AB} = V_{BA}
    $$

- **證明（直接套用互易定理）**（[▶ 08:44](https://youtu.be/T2p4YxOHDbQ?t=524)）：
  - **辨識兩組源與勢**：
    - 實驗一電荷分布定為 $\rho_1$（對應勢 $V_1$）：支援區域 $\Omega_1 = C_A$（在 $C_B$ 上總淨電荷為 $0$），且
      $$
      \iiint_{C_A} \rho_1\left(\vec{r}\right) d^3r = Q, \qquad \iiint_{C_B} \rho_1\left(\vec{r}\right) d^3r = 0
      $$
      並已知 $\left.V_1\right|_{C_A} = V_{1A}$、$\left.V_1\right|_{C_B} = V_{AB}$。
      （註：嚴格而言 $C_B$ 上可有正負總和為零的感應電荷，但在 $C_B$ 為等勢體下 $\iiint_{C_B}\rho_1 V_2\,d^3r = V_{2B}\iiint_{C_B}\rho_1\,d^3r = 0$，貢獻仍嚴格為零。）
    - 實驗二電荷分布定為 $\rho_2$（對應勢 $V_2$）：支援區域 $\Omega_2 = C_B$（在 $C_A$ 上總淨電荷為 $0$），且
      $$
      \iiint_{C_A} \rho_2\left(\vec{r}\right) d^3r = 0, \qquad \iiint_{C_B} \rho_2\left(\vec{r}\right) d^3r = Q
      $$
      並已知 $\left.V_2\right|_{C_A} = V_{BA}$、$\left.V_2\right|_{C_B} = V_{2B}$。
  - **代入互易定理** $\iiint_{\mathbb{R}^3} \rho_1 V_2\,d^3r = \iiint_{\mathbb{R}^3} \rho_2 V_1\,d^3r$（[▶ 11:50](https://youtu.be/T2p4YxOHDbQ?t=710)）：
    - **等式左側**：在 $C_A$ 上，由於實驗二已達靜電平衡，$V_2\left(\vec{r}\right) = V_{BA}$ 為常數，直接提出積分號外（$C_B$ 上因 $V_2 = V_{2B}$ 提出後乘上 $\iiint_{C_B}\rho_1\,d^3r = 0$ 而為零）：
      $$
      \iiint_{C_A} \rho_1\left(\vec{r}\right) V_2\left(\vec{r}\right) d^3r = V_{BA}\iiint_{C_A}\rho_1\left(\vec{r}\right) d^3r = Q\,V_{BA}
      $$
    - **等式右側**：同理，在 $C_B$ 上因實驗一已達靜電平衡，$V_1\left(\vec{r}\right) = V_{AB}$ 為常數提出積分號外：
      $$
      \iiint_{C_B} \rho_2\left(\vec{r}\right) V_1\left(\vec{r}\right) d^3r = V_{AB}\iiint_{C_B}\rho_2\left(\vec{r}\right) d^3r = Q\,V_{AB}
      $$
  - **結論**：
    $$
    Q\,V_{BA} = Q\,V_{AB} \xRightarrow{Q \neq 0} V_{AB} = V_{BA}
    $$
    不論兩導體一大一小、形狀多怪異、擺放位置為何，互感電勢必精確相等！

---

## 3. 例題二（Griffiths Problem 3.4）：點電荷在正圓球面上的平均靜電場

[▶ 14:03](https://youtu.be/T2p4YxOHDbQ?t=843)

講者指出，本題（Griffiths Problem 3.4, p. 119）直接巧妙運用庫侖定律的**平等性**（互易性的前身），因此一併歸入互易性應用範例。

### 3.1 小題 (a)：點電荷 $q$ 在球面外（$\left|\vec{r}\right| > R$）

[▶ 17:43](https://youtu.be/T2p4YxOHDbQ?t=1063)

- **題目**：設有一點電荷 $q$ 位於半徑為 $R$ 的正圓球面（真實或虛擬球面皆可）**之外**。求證：$q$ 在該正圓球面上每一點所產生的靜電場之**球面空間平均值**，等於 $q$ 在**球心處**所產生的靜電場。
- **座標與記號**（[▶ 21:28](https://youtu.be/T2p4YxOHDbQ?t=1288)）：
  - 取座標原點於球心，點電荷 $q$ 位於 $\vec{r}$（滿足 $\left|\vec{r}\right| > R$），球面 $S_R$ 上任意一點位於 $\vec{r}'$（滿足 $\left|\vec{r}'\right| = R$）。
  - 注意本題將平常的「源點／場點」撇號故意對調：源點為 $\vec{r}$、場點為 $\vec{r}'$，故分離向量為 $\vec{\mathscr{r}} = \vec{r}' - \vec{r}$。
  - $q$ 在球面點 $\vec{r}'$ 處產生的靜電場為
    $$
    \vec{E}\left(\vec{r}'\right) = \frac{q}{4\pi\epsilon_0}\frac{\vec{r}' - \vec{r}}{\left|\vec{r}' - \vec{r}\right|^3}
    $$
- **寫出球面平均場表達式**（[▶ 24:51](https://youtu.be/T2p4YxOHDbQ?t=1491)）：
  - 注意是對**向量場**做空間平均（加總後除以球面總面積 $4\pi R^2$），使用的是純量面積元 $dA'$，**不是**通量（沒有面法向量 $d\vec{A}'$）：
    $$
    \left\langle \vec{E} \right\rangle_{S_R} \equiv \frac{1}{4\pi R^2}\oiint_{S_R} \vec{E}\left(\vec{r}'\right) dA' = \frac{1}{4\pi R^2}\oiint_{S_R} \frac{q}{4\pi\epsilon_0}\frac{\vec{r}' - \vec{r}}{\left|\vec{r}' - \vec{r}\right|^3}\,dA'
    $$
  - 積分過程中 $\vec{r}'$ 方向不斷變化（使 $\left|\vec{r}' - \vec{r}\right|$ 改變），直接硬算積分雖然做得出來（「牆是可以撞破的」），但相當繁瑣。

- **巧妙解法：虛擬均勻面電荷 $\sigma$ ＋庫侖平等性＋球殼定理**（[▶ 28:27](https://youtu.be/T2p4YxOHDbQ?t=1707)）：
  1. **虛擬布滿均勻面電荷**：在半徑 $R$ 的球面 $S_R$ 上虛擬均勻布滿面電荷密度 $\sigma$。在數學上於分子、分母同乘常數 $\sigma$，並把常數 $q$ 移出積分號外：
     $$
     \left\langle \vec{E} \right\rangle_{S_R} = \frac{q}{4\pi R^2\sigma}\oiint_{S_R} \frac{\sigma\,dA'}{4\pi\epsilon_0}\frac{\vec{r}' - \vec{r}}{\left|\vec{r}' - \vec{r}\right|^3}
     $$
  2. **顛倒分子相減順序**：利用 $\vec{r}' - \vec{r} = -\left(\vec{r} - \vec{r}'\right)$ 與 $\left|\vec{r}' - \vec{r}\right| = \left|\vec{r} - \vec{r}'\right|$，提出負號：
     $$
     \left\langle \vec{E} \right\rangle_{S_R} = -\frac{q}{4\pi R^2\sigma}\oiint_{S_R} \frac{\sigma\,dA'}{4\pi\epsilon_0}\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|^3}
     $$
  3. **利用平等性重新詮釋該積分**（[▶ 33:45](https://youtu.be/T2p4YxOHDbQ?t=2025)）：
     - $\sigma\,dA'$ 正是球面上位於 $\vec{r}'$ 處極小面積元（面積 $\to \left(0^+\right)^2$）所攜帶的點電荷量。
     - 因此被積函數就是該球面點電荷在球外 $\vec{r}$ 點產生的靜電場；對整個球面 $S_R$ 積分，就是**均勻帶電球殼（總電量 $Q_{\text{shell}} = 4\pi R^2\sigma$）在球外點 $\vec{r}$ 處所產生的總靜電場 $\vec{E}_{\text{shell}}\left(\vec{r}\right)$**！
  4. **套用球殼定理（Shell Theorem）**（[▶ 36:21](https://youtu.be/T2p4YxOHDbQ?t=2181)）：
     由高度球對稱配合高斯定律積分形式即得球殼定理（球外部分）：均勻帶電球殼在球外產生的場等同於把全部電量 $4\pi R^2\sigma$ 集中於球心：
     $$
     \oiint_{S_R} \frac{\sigma\,dA'}{4\pi\epsilon_0}\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|^3} = \frac{4\pi R^2\sigma}{4\pi\epsilon_0}\frac{\vec{r}}{\left|\vec{r}\right|^3}
     $$
  5. **回代約分完成證明**（[▶ 37:46](https://youtu.be/T2p4YxOHDbQ?t=2266)）：
     $4\pi R^2\sigma$ 分子分母精確抵消，且 $\left|\vec{r}\right| = \left|-\vec{r}\right|$：
     $$
     \left\langle \vec{E} \right\rangle_{S_R} = -\frac{q}{4\pi R^2\sigma}\cdot\frac{4\pi R^2\sigma}{4\pi\epsilon_0}\frac{\vec{r}}{\left|\vec{r}\right|^3} = \frac{q}{4\pi\epsilon_0}\frac{\vec{0} - \vec{r}}{\left|\vec{0} - \vec{r}\right|^3} = \vec{E}_q\left(\vec{0}\right)
     $$
     這正是位於 $\vec{r}$ 的點電荷 $q$ 在球心 $\vec{0}$ 所產生的靜電場！全程免做任何繁瑣積分。

### 3.2 小題 (b)：點電荷 $q$ 在球面內（$\left|\vec{r}\right| < R$）

[▶ 41:41](https://youtu.be/T2p4YxOHDbQ?t=2501)

- `【課堂討論】` 講者隨堂抽問：若點電荷 $q$ 改放在半徑 $R$ 的正圓球面**之內**（$\left|\vec{r}\right| < R$），$q$ 在該正圓球面上的平均靜電場等於多少？
- **解題（原班人馬套用球殼定理第二部分）**（[▶ 44:29](https://youtu.be/T2p4YxOHDbQ?t=2669)）：
  - 前半段恆等式與 (a) 完全相同：
    $$
    \left\langle \vec{E} \right\rangle_{S_R} = -\frac{q}{4\pi R^2\sigma}\,\vec{E}_{\text{shell}}\left(\vec{r}\right)
    $$
  - 現因 $\vec{r}$ 位於球殼**內部**（$\left|\vec{r}\right| < R$），由球殼定理第二部分（取半徑 $r_0 < R$ 的同心球面套用高斯定律積分形式：$E\cdot 4\pi r_0^2 = Q_{\text{enc}}/\epsilon_0 = 0 \implies \vec{E}_{\text{shell}}\left(\vec{r}\right) = \vec{0}$），立即得出：
    $$
    \left\langle \vec{E} \right\rangle_{S_R} = \vec{0} \qquad \left(\text{當 } \left|\vec{r}\right| < R\right)
    $$
  - 【口頭】同樣無須硬算積分即可秒殺；若有時間，直接積分法將於習題課示範。

---

## 4. 導體接地（Grounding）的物理意義與 $V = 0$

[▶ 47:58](https://youtu.be/T2p4YxOHDbQ?t=2878)

講者鼓勵同學自行演練課本 **Problem 3.51**（p. 165，互易性在接地平行板電容器與同心球殼上的應用；並說明本學期進度較原訂落後約兩至三週，課本第二章最後一小節平板電容器可能須跳過，但高中物理已學過）。為協助解題，特別釐清**導體接地（grounding）**的物理本質：

1. **地球是超巨型導體**：地球半徑約 $6300\text{ km}$（直徑約 $12600\text{ km}$），實驗室中任何導體與之相比幾乎不可見。
2. **接地即合併為單一導體**：用導線將某導體接到地面（地球表面），則「該導體＋導線＋整個地球」合而為一，成為一個**超級大型導體**。
3. **近似於離散「打散」狀態**：一旦達到靜電平衡，原導體上的任何多餘正負電荷都會流散至廣闊地球中，彼此間距相對於實驗室儀器尺度而言等同於**無窮遠**。
   - 進一步細究：因為真實世界電荷存在最小單位（基本電荷），此處對應的是第 27–28 集所說的**第一種打散（離散打散）**——各基本電荷本身保持完整，僅兩兩相距無窮遠。
4. **靜電勢歸零**：在標準約定 $U_{\text{打散}} = 0$ 之下，接地狀態近似並直接視為打散參考零點，故導體一旦接地，其靜電勢恆固定為
   $$
   V_{\text{接地}} = 0
   $$

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 靜電學互易性（含重疊自由度） | $\iiint_{\Omega_1}\rho_1 V_2\,d^3r = \iiint_{\Omega_2}\rho_2 V_1\,d^3r$ | $\Omega_1, \Omega_2$ 可在虛擬劃分或異時實驗中**重疊** |
| Problem 3.50(b) 兩獨立導體 | $V_{AB} = V_{BA}$ | 與兩導體形狀、大小及有限間距無關 |
| Problem 3.4(a) 球外點荷球面平均場 | $\left\langle\vec{E}\right\rangle_{S_R} = \vec{E}_q\left(\vec{0}\right)$（$\left|\vec{r}\right| > R$） | 虛擬均勻面電荷 $\sigma$＋平等性＋球殼定理（球外） |
| Problem 3.4(b) 球內點荷球面平均場 | $\left\langle\vec{E}\right\rangle_{S_R} = \vec{0}$（$\left|\vec{r}\right| < R$） | 同上＋球殼定理（球內 $\vec{E}_{\text{shell}} = \vec{0}$） |
| 導體接地（Grounding） | $V_{\text{接地}} = 0$ | 導體＋導線＋地球合為巨型導體 $\approx$ 離散打散參考態 |

---

## 6. 與後續集數的連結

- **課本延伸練習（Problem 3.51）**：結合本集的「接地 $V = 0$」與互易定理，可直接秒解接地平行板電容器或接地同心導體球殼之間放入點電荷 $q$ 時各極板的感應總電量。
- **導體性質補充與表面靜電力（第 32–33 集）**：下節（第 32 集）將進一步補充導體與空腔屏蔽性質，隨後（第 33 集）推導作用在導體表面電荷上的靜電壓力。
