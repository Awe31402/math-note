---
course: 電磁學（一）（中興大學物理系）
episode: 33
lecture: 電磁學（一）11-3 作用在導體表面上的靜電力
date: 2020-11-24（YouTube 上傳日）
video: https://youtu.be/E7nNR5XnZYs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.5.3（pp. 103–104，Eqs. 2.48–2.52）、Problem 2.42（p. 104）（PDF pp. 122–123）
---

# 第 33 集 · 電磁學（一）11-3：作用在導體表面上的靜電力與靜電壓力、金屬球南北半球斥力（Problem 2.42）與內力思考題 [▶ 影片](https://youtu.be/E7nNR5XnZYs)

← 上一集：[032（導體的性質補充）](032-properties-of-conductors-supplement.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[034（Poisson 方程與 Laplace 方程的解的性質）](034-poisson-laplace-solution-properties.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 33 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（52:54，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.5.3、Problem 2.42（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「$\vec{E}_{\text{total}}$」→ 一透透／一頭頭、「$\vec{E}_P$、$\vec{E}_{\text{其他}}$」→ 一P／一其他／依其他、「$\epsilon_0$」→ Y0、「$\frac{1}{2}$」→ 1分之1／1 2 1、「面積元」→ 面積源／面積圓、「球座標／徑向」→ 鏡像方向、「$\vec{e}_r$」→ ER／1 2、「$\vec{e}_x, \vec{e}_y, \vec{e}_z$」→ EX E1 EZ、「常向量」→ 長向量／長相量、「$d\phi$」→ 底P、「$\int_0^{\pi/2}$」→ 0積到2π（實為 $\pi/2$）、「法線方向」→ 發現方向、「量綱」→ 量剛。板書安靜空檔（`05:45–07:40`、`17:03–18:03`、`21:51–23:51`、`27:12–28:13`、`30:03–31:03`、`41:09–41:39`、`43:36–46:06`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集承接第 32 集的線性拆解 $\vec{E}_{\text{total}} = \vec{E}_P + \vec{E}_{\text{其他}}$，先嚴格推導**作用在導體表面上任一點 $P$ 的單位面積靜電力（靜電壓力）**：藉 $\vec{E}_{\text{其他}}$ 在 $P$ 點連續與孤立面元 $\vec{E}_P$ 的上下對稱性，消去自場並導出關鍵的 $\frac{1}{2}$ 因子，得 $\vec{f}_P = \frac{1}{2}\sigma_P \vec{E}_{\text{total},2} = \frac{\sigma_P^2}{2\epsilon_0}\vec{n}$，指出不論導體帶正或負電，表面靜電力**一律向外**；接著完整示範課本 **Problem 2.42**（帶電 $Q$、半徑 $R$ 的金屬球南北半球靜電斥力 $\frac{Q^2}{32\pi\epsilon_0 R^2}\vec{e}_z$），細講 $d\left(\cos\theta\right)$ 上下限消負號與「不可將變動單位向量 $\vec{e}_r$ 提出積分外」的常見陷阱；最後留下「為何計算北半球受力時可包含北半球自身電場」與「直直的點電荷電力線為何合出彎曲電力線」兩道思考題供週三習題課討論。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 線性拆解與表面面元自身電場 $\vec{E}_P$ 的對稱性分析](#1-線性拆解與表面面元自身電場-vece_p-的對稱性分析)
- [2. 推導 $\vec{E}_{\text{其他}}$、關鍵 $\frac{1}{2}$ 因子與導體表面靜電壓力](#2-推導-vece_text其他關鍵-frac12-因子與導體表面靜電壓力)
- [3. 例題（Griffiths Problem 2.42）：帶電金屬球南北半球間的總靜電斥力](#3-例題griffiths-problem-242帶電金屬球南北半球間的總靜電斥力)
  - [3.1 問題設定與球面面積元 $d\left(\cos\theta\right)$ 換元技巧](#31-問題設定與球面面積元-dleftcosthetaright-換元技巧)
  - [3.2 展開 $\vec{e}_r$ 為直角座標常向量並完成積分](#32-展開-vece_r-為直角座標常向量並完成積分)
- [4. 兩道課後思考題與習題課預告](#4-兩道課後思考題與習題課預告)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 線性拆解 $\vec{E}_{\text{total}} = \vec{E}_P + \vec{E}_{\text{其他}}$，由連接條件＋上下對稱求 $\vec{E}_P$ | [▶ 00:00](https://youtu.be/E7nNR5XnZYs?t=0) | §2.5.3 Fig. 2.50（pp. 103–104） |
| 兩側相加消去 $\vec{E}_P$ 得平均場、$\frac{1}{2}$ 因子與靜電壓力 $\vec{f}_P = \frac{\sigma_P^2}{2\epsilon_0}\vec{n}$ | [▶ 07:40](https://youtu.be/E7nNR5XnZYs?t=460) | §2.5.3 Eqs. 2.50–2.52（pp. 103–104） |
| 平方符號意義：正負電荷一律向外推；例題 Problem 2.42 完整積分 | [▶ 23:51](https://youtu.be/E7nNR5XnZYs?t=1431) | Problem 2.42（p. 104） |
| 課後思考題（北半球自身場為何不影響總力、電力線為何彎曲）與週三討論預告 | [▶ 46:06](https://youtu.be/E7nNR5XnZYs?t=2766) | —（課堂思考題） |

---

## 1. 線性拆解與表面面元自身電場 $\vec{E}_P$ 的對稱性分析

[▶ 00:00](https://youtu.be/E7nNR5XnZYs?t=0)

承接第 32 集，因靜電學理論可線性疊加，故亦可**線性拆解**：將導體表面附近某點 $P$（位置向量 $\vec{r}_P$，面電荷密度 $\sigma_P$）處的總靜電場拆為兩部分：
$$
\vec{E}_{\text{total}} = \vec{E}_P + \vec{E}_{\text{其他}}
$$
- **分開分析的數學涵義**：分析 $\vec{E}_{\text{其他}}$ 時，等價於把 $P$ 點處的面元電荷挖除（視為不存在）；分析 $\vec{E}_P$ 時，等價於把導體上其餘所有電荷全部扔掉（視為不存在）。
- **性質 A（$\vec{E}_{\text{其他}}$ 在 $P$ 點連續）**（[▶ 01:02](https://youtu.be/E7nNR5XnZYs?t=62)）：
  因為 $P$ 點被挖掉，$\vec{E}_{\text{其他}}$ 所面對的系統在 $P$ 點處面電荷密度 $\sigma = 0$。依界面連接條件（第 28–29 集），$\vec{E}_{\text{其他}}$ 的垂直分量在 $P$ 點必連續（平行分量本就恆連續），故從外側（區域 2）與內側（區域 1）逼近 $P$ 點的極限相等：
  $$
  \vec{E}_{\text{其他},2}\left(\vec{r}_P\right) = \vec{E}_{\text{其他},1}\left(\vec{r}_P\right) \equiv \vec{E}_{\text{其他}}\left(\vec{r}_P\right)
  $$
- **性質 B（$\vec{E}_P$ 在 $P$ 點不連續且上下對稱）**（[▶ 01:32](https://youtu.be/E7nNR5XnZYs?t=92)）：
  1. 對孤立的 $P$ 點面元而言，表面其他處均為 $\sigma = 0$，故 $\vec{E}_P$ 在除 $P$ 以外的表面點都連續；唯有在 $P$ 點本身有 $\sigma_P$，滿足界面連接條件：
     $$
     \vec{E}_{P,2}\left(\vec{r}_P\right) - \vec{E}_{P,1}\left(\vec{r}_P\right) = \frac{\sigma_P}{\epsilon_0}\vec{n}
     $$
     其中單位法向量 $\vec{n}$ 與 $P$ 點切面垂直、由區域 1（導體內）指向區域 2（導體外）。
  2. **上下對稱性**（[▶ 04:05](https://youtu.be/E7nNR5XnZYs?t=245)）：既已把其他部分全部扔掉（板書僅以虛線提示原表面形狀，分析時要忘掉虛線），現在空間中只剩 $P$ 點這一小片切面面元，上下兩側地位完全平等，故：
     $$
     \vec{E}_{P,2}\left(\vec{r}_P\right) = -\vec{E}_{P,1}\left(\vec{r}_P\right)
     $$
  3. 聯立上述兩式，立即解得：
     $$
     \vec{E}_{P,2}\left(\vec{r}_P\right) = +\frac{\sigma_P}{2\epsilon_0}\vec{n}, \qquad \vec{E}_{P,1}\left(\vec{r}_P\right) = -\frac{\sigma_P}{2\epsilon_0}\vec{n}
     $$

---

## 2. 推導 $\vec{E}_{\text{其他}}$、關鍵 $\frac{1}{2}$ 因子與導體表面靜電壓力

[▶ 07:40](https://youtu.be/E7nNR5XnZYs?t=460)

1. **將兩側總電場寫出並相加**：
   $$
   \vec{E}_{\text{total},2}\left(\vec{r}_P\right) = \vec{E}_{P,2}\left(\vec{r}_P\right) + \vec{E}_{\text{其他},2}\left(\vec{r}_P\right)
   $$
   $$
   \vec{E}_{\text{total},1}\left(\vec{r}_P\right) = \vec{E}_{P,1}\left(\vec{r}_P\right) + \vec{E}_{\text{其他},1}\left(\vec{r}_P\right)
   $$
   兩式左右分別相加，同時觸發**兩個關鍵**：
   - 由上下對稱：$\vec{E}_{P,2}\left(\vec{r}_P\right) + \vec{E}_{P,1}\left(\vec{r}_P\right) = \vec{0}$（精確抵消）。
   - 由連續性：$\vec{E}_{\text{其他},2}\left(\vec{r}_P\right) + \vec{E}_{\text{其他},1}\left(\vec{r}_P\right) = 2\vec{E}_{\text{其他}}\left(\vec{r}_P\right)$。
   於是將 $2$ 除過去，得到普遍適用於任意面電荷分布的**平均場公式**（Griffiths Eq. 2.50）：
   $$
   \vec{E}_{\text{其他}}\left(\vec{r}_P\right) = \frac{1}{2}\left[\vec{E}_{\text{total},2}\left(\vec{r}_P\right) + \vec{E}_{\text{total},1}\left(\vec{r}_P\right)\right]
   $$

2. **計算 $P$ 點極小面積元 $A \to \left(0^+\right)^2$ 的受力**（[▶ 11:45](https://youtu.be/E7nNR5XnZYs?t=705)）：
   - 該面元所帶電荷量為 $\sigma_P A$；電荷**不會對自己施力**，故施力電場是 $\vec{E}_{\text{其他}}\left(\vec{r}_P\right)$，而非 $\vec{E}_{\text{total}}$：
     $$
     \vec{F}_P = \left(\sigma_P A\right)\vec{E}_{\text{其他}}\left(\vec{r}_P\right) = \frac{1}{2}\sigma_P A\left[\vec{E}_{\text{total},2}\left(\vec{r}_P\right) + \vec{E}_{\text{total},1}\left(\vec{r}_P\right)\right]
     $$
   - **套用導體靜電平衡條件**：導體內部（區域 1）總靜電場處處為零，$\vec{E}_{\text{total},1}\left(\vec{r}_P\right) = \vec{0}$，因此**必然出現一個 $\frac{1}{2}$ 因子**：
     $$
     \vec{F}_P = \frac{1}{2}\sigma_P A\,\vec{E}_{\text{total},2}\left(\vec{r}_P\right)
     $$

3. **單位面積受力（靜電壓力）**（[▶ 14:26](https://youtu.be/E7nNR5XnZYs?t=866)、[▶ 18:03](https://youtu.be/E7nNR5XnZYs?t=1083)）：
   定義單位面積靜電力 $\vec{f}_P \equiv \vec{F}_P / A$，再代入導體表面緊鄰外側的電場公式 $\vec{E}_{\text{total},2}\left(\vec{r}_P\right) = \dfrac{\sigma_P}{\epsilon_0}\vec{n}$（第 32 集，Griffiths Eq. 2.48）：
   $$
   \vec{f}_P = \frac{1}{2}\sigma_P\,\vec{E}_{\text{total},2}\left(\vec{r}_P\right) = \frac{\sigma_P^2}{2\epsilon_0}\vec{n}
   $$
   - `【課本補充】` 亦可以外側電場強度改寫為 Griffiths Eq. 2.52 的壓力形式：$P = \left|\vec{f}_P\right| = \dfrac{\sigma_P^2}{2\epsilon_0} = \dfrac{\epsilon_0}{2}\left|\vec{E}_{\text{total},2}\right|^2$。
   - **量綱**：力除以面積，即**壓力（pressure）**的量綱。
   - **物理意義：一律向外推！**（[▶ 23:51](https://youtu.be/E7nNR5XnZYs?t=1431)）：
     由於公式中出現 $\sigma_P^2 \ge 0$，且 $\vec{n}$ 由導體內部指向外部，**無論導體帶多餘正電荷還是多餘負電荷，表面每一處所受的靜電力一律指向外部**——帶電導體始終有把自己向外撐開的傾向。

> 註：第 32 集 §3.3 末尾的推論版後續與本集講者的嚴格推導完全一致。

---

## 3. 例題（Griffiths Problem 2.42）：帶電金屬球南北半球間的總靜電斥力

[▶ 25:28](https://youtu.be/E7nNR5XnZYs?t=1528)

### 3.1 問題設定與球面面積元 $d\left(\cos\theta\right)$ 換元技巧

- **題目**：一半徑為 $R$ 的金屬球帶有總電量 $Q$，達到靜電平衡。求南半球加諸於北半球上的總靜電力（南北對稱，反過來大小相同）。
  - **實心球還是空心球殼有差嗎？** 沒差！達到靜電平衡後，所有多餘電荷全部分布在最外層球面上。
- **對稱性與表面電場**（[▶ 28:13](https://youtu.be/E7nNR5XnZYs?t=1693)）：
  取球座標原點於球心。由高度球對稱，總電量 $Q$ 均勻分布在球面上，面電荷密度為 $\sigma = \dfrac{Q}{4\pi R^2}$；由高斯定律積分形式即得球面緊鄰外側的總靜電場：
  $$
  \vec{E}_{\text{total},2} = \frac{Q}{4\pi\epsilon_0 R^2}\vec{e}_r
  $$
- **北半球任一面積元的受力**：
  $$
  d\vec{F} = \frac{1}{2}\sigma\,\vec{E}_{\text{total},2}\,dA = \frac{1}{2}\left(\frac{Q}{4\pi R^2}\right)\left(\frac{Q}{4\pi\epsilon_0 R^2}\vec{e}_r\right) R^2\sin\theta\,d\theta\,d\phi
  $$
- `【口頭】` **球面積分 $\sin\theta\,d\theta \to d\left(\cos\theta\right)$ 為何沒有負號？**（[▶ 32:05](https://youtu.be/E7nNR5XnZYs?t=1925)）：
  回應多位同學課後提問：講者習慣把 $\cos\theta$ 當作積分自變數。因為 $d\left(\cos\theta\right) = -\sin\theta\,d\theta$，做定積分時上下限會反向，翻轉上下限再出一個負號與原負號相消：
  $$
  \int_{0}^{\pi} \sin\theta\,d\theta = -\int_{\cos 0}^{\cos\pi} d\left(\cos\theta\right) = -\int_{1}^{-1} d\left(\cos\theta\right) = +\int_{-1}^{1} d\left(\cos\theta\right)
  $$
  同理，僅積**北半球**（$\theta \in \left[0, \pi/2\right]$）時：
  $$
  \int_{0}^{\pi/2} \sin\theta\,d\theta = -\int_{1}^{0} d\left(\cos\theta\right) = +\int_{0}^{1} d\left(\cos\theta\right)
  $$

### 3.2 展開 $\vec{e}_r$ 為直角座標常向量並完成積分

[▶ 35:41](https://youtu.be/E7nNR5XnZYs?t=2141)

- **常見致命錯誤警告**：對北半球積分 $\vec{F} = \iint_{\text{北半球}} d\vec{F}$ 時，球座標徑向單位向量 $\vec{e}_r$ 的方向隨 $\left(\theta, \phi\right)$ 處處改變，**絕不可把 $\vec{e}_r$ 當作常向量提出積分號外**！
- **規矩做法：改寫為直角座標的常單位向量 $\vec{e}_x, \vec{e}_y, \vec{e}_z$**（長度恆為 $1$ 且方向固定不變）：
  $$
  \vec{e}_r = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z
  $$
- **逐分量積分**（$\phi \in \left[0, 2\pi\right]$，$\theta \in \left[0, \pi/2\right] \iff \cos\theta \in \left[0, 1\right]$，[▶ 38:22](https://youtu.be/E7nNR5XnZYs?t=2302)）：
  - **$\vec{e}_x$ 分量**：含有 $\int_0^{2\pi}\cos\phi\,d\phi = 0 \implies$ 總積分為 $0$。
  - **$\vec{e}_y$ 分量**：含有 $\int_0^{2\pi}\sin\phi\,d\phi = 0 \implies$ 總積分為 $0$。
  - **$\vec{e}_z$ 分量**：與 $\phi$ 無關，$\int_0^{2\pi} d\phi = 2\pi$；且對 $\cos\theta$ 僅積北半球 $\left[0, 1\right]$（不可誤積整個球面 $\left[-1, 1\right]$，否則 $\left.\frac{1}{2}\cos^2\theta\right|_{-1}^{1} = 0$）：
    $$
    \int_{0}^{1} \cos\theta\,d\left(\cos\theta\right) = \left[\frac{1}{2}\cos^2\theta\right]_{0}^{1} = \frac{1}{2}
    $$
- **最終結果**（[▶ 41:39](https://youtu.be/E7nNR5XnZYs?t=2499)）：
  $$
  \vec{F} = \frac{1}{2}\left(\frac{Q}{4\pi R^2}\right)\left(\frac{Q}{4\pi\epsilon_0 R^2}\right) R^2 \cdot \left(2\pi\right)\cdot\left(\frac{1}{2}\right)\vec{e}_z = \frac{Q^2}{32\pi\epsilon_0 R^2}\,\vec{e}_z
  $$

---

## 4. 兩道課後思考題與習題課預告

[▶ 46:06](https://youtu.be/E7nNR5XnZYs?t=2766)

1. **思考題一（Problem 2.42 的內力疑問）**（[▶ 46:39](https://youtu.be/E7nNR5XnZYs?t=2799)）：
   > 剛才算北半球受力時，所代入的表面電場 $\vec{E}_{\text{total},2}$ 同時包含「南半球電荷」與「北半球其餘電荷」的貢獻。題目問的是**南半球**加諸於北半球身上的總靜電力，這樣把北半球自身貢獻也算進來，結果真的符合題目要求嗎？
   - 以下**不是逐字稿內容**，是依牛頓第三定律推論的：
     完全符合！將北半球視為一個系統，北半球內部任意兩小塊電荷元 $i, j$ 之間的庫侖作用力與反作用力大小相等、方向相反（$\vec{F}_{ij} + \vec{F}_{ji} = \vec{0}$），對整個北半球求和（積分）時所有北半球內力成對精確抵消，因此北半球所受的總靜電力嚴格等於外力——亦即南半球施於北半球的總靜電力。

2. **思考題二（複述自第 30 集：直的點電荷電力線為何合出彎的電力線？）**（[▶ 48:41](https://youtu.be/E7nNR5XnZYs?t=2921)）：
   > 每個靜止點電荷的電力線都是四面八方直直發散或集中；但在電中性導體外放一個 $+Q$ 時，從 $+Q$ 連到感應負電荷的電力線卻必須彎曲，才能在導體表面呈 $90^\circ$ 垂直進入。這是否違反「點電荷電力線是直的」？

3. **週三（11 月 25 日）習題課討論項目**（[▶ 50:44](https://youtu.be/E7nNR5XnZYs?t=3044)）：
   - 第 28 集習題一：用 $\delta$ 函數寫出均勻帶電無限長直線、無限大平面等分布的 $\rho$，並驗證 $\nabla\cdot\vec{E} = \rho/\epsilon_0$ 與 $\nabla\times\vec{E} = \vec{0}$。
   - 第 28 集習題二：用兩種靜電勢能表達式分別計算均勻帶電球殼與實心球的 $U$。
   - 上述兩道思考題一併討論。

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 表面孤立面元自場 $\vec{E}_P$ | $\vec{E}_{P,2} = +\dfrac{\sigma_P}{2\epsilon_0}\vec{n}$，$\vec{E}_{P,1} = -\dfrac{\sigma_P}{2\epsilon_0}\vec{n}$ | 連接條件＋上下對稱性 |
| 施力電場 $\vec{E}_{\text{其他}}$（普遍面電荷） | $\vec{E}_{\text{其他}}\left(\vec{r}_P\right) = \dfrac{1}{2}\left[\vec{E}_{\text{total},2}\left(\vec{r}_P\right) + \vec{E}_{\text{total},1}\left(\vec{r}_P\right)\right]$ | $\vec{E}_{\text{其他}}$ 在 $P$ 點連續；$\vec{E}_{P,2}+\vec{E}_{P,1}=\vec{0}$ |
| 導體表面靜電壓力 | $\vec{f}_P = \dfrac{1}{2}\sigma_P \vec{E}_{\text{total},2} = \dfrac{\sigma_P^2}{2\epsilon_0}\vec{n} = \dfrac{\epsilon_0}{2}\left|\vec{E}_{\text{total},2}\right|^2\vec{n}$ | 導體內 $\vec{E}_{\text{total},1}=\vec{0}$；正負電**一律向外** |
| Problem 2.42 金屬球南北半球斥力 | $\vec{F} = \dfrac{Q^2}{32\pi\epsilon_0 R^2}\,\vec{e}_z$ | 實心球與球殼皆同；須展開 $\vec{e}_r$ 再積分 |
| 球面積分換元 | $\int_0^\pi \sin\theta\,d\theta = \int_{-1}^{1} d\left(\cos\theta\right)$；北半球為 $\int_0^1 d\left(\cos\theta\right)$ | 上下限顛倒消去負號 |

---

## 6. 與後續集數的連結

- **Poisson 方程與 Laplace 方程（第 34–35 集）**：本集結束 Griffiths 第二章（靜電學基礎與導體）的主要教學；下節起正式進入第三章——從 Poisson 方程與 Laplace 方程解的性質、平均值定理與極值性質，邁向**定解唯一性定理**，並於第 36 集嚴格證明前面（第 30 集）暫留伏筆的**導體屏蔽效應**。
