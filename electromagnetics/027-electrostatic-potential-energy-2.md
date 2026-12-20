---
course: 電磁學（一）（中興大學物理系）
episode: 27
lecture: 電磁學（一）9-3 靜電荷分布的靜電勢能（續）
date: 2020-11-03（YouTube 上傳日）
video: https://youtu.be/teBjf6cWzPs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.4.2（pp. 92–94，Eqs. 2.40–2.42）、§2.4.3（pp. 94–96，Eqs. 2.43–2.45）、§2.4.4（pp. 96–98）（PDF pp. 111–117）
---

# 第 27 集 · 電磁學（一）9-3：離散與連續靜電荷分布的靜電勢能、場能量形式與正負號悖論 [▶ 影片](https://youtu.be/teBjf6cWzPs)

← 上一集：[026（靜電荷分布的靜電勢能）](026-electrostatic-energy-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[028（界面上的連接條件）](028-interface-boundary-conditions.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 27 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（53:34，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.4.2–2.4.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 課堂即時發問與講者修正
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「$W_{\text{外}}$」→ WY／W1、「$\epsilon_0$」→ Y0／一直用零／一種零／dipson0、「$4\pi\epsilon_0$」→ 4πY0／四拍一種零、「靜電勢／靜電勢能」→ 靜電式／靜電池／經驗是能、「互易性」→ 互異性、「束縛態」→ 負負財／負財／束縛胎、「做負功／做正功」→ 做復工／做正攻、「$1/R$、$1/R^2$」→ 二分之一、二平方分之一、「量綱」→ 量剛、「萊豬」為口語提及時事、「角質線」→ 餃子餡。板書安靜空檔（`13:30–14:00`、`23:32–24:02`、`33:36–34:36`）的字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集接續第 26 集完成靜電勢能的完整推導：先完成離散 $N$ 個點電荷組裝的第三步與通式，強調以 $\frac{1}{2}\sum_{i\neq j}$ 寫法顯性凸顯各電荷地位平等（伏筆第 30–31 集靜電學互易性）；接著連結靜電勢能 $U$ 與靜電勢 $V$，闡明 $V$ 作為「單位電荷能量」的物理意義；再將連續電荷分布 $\rho\left(\vec{r}\right)$ 虛擬做無限細微分割，套用離散通式導出 $U = \frac{1}{2}\iiint_\Omega \rho V\,d^3r$，配合高斯定律、偏微分公式（5）與散度定理，並將積分區域擴大至全空間消去無窮遠邊界項，得到純以電場表達的 $U = \frac{\epsilon_0}{2}\iiint_{\mathbb{R}^3}\left|\vec{E}\right|^2 d^3r \ge 0$；最後直擊核心悖論——為何離散勢能可為負（束縛態）、連續勢能卻恆非負——並以兩種「打散」參考零點的本質差異徹底化解。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 離散點電荷系統的靜電勢能：第三步與 $N$ 個點電荷通式](#1-離散點電荷系統的靜電勢能第三步與-n-個點電荷通式)
  - [1.1 第三步：搬運 $q_3$ 的兩條獨立路徑技巧](#11-第三步搬運-q_3-的兩條獨立路徑技巧)
  - [1.2 推廣至 $N$ 個點電荷與兩種求和寫法](#12-推廣至-n-個點電荷與兩種求和寫法)
- [2. 靜電勢能 $U$ 與靜電勢 $V$ 的關係及量綱意義](#2-靜電勢能-u-與靜電勢-v-的關係及量綱意義)
- [3. 連續靜電荷分布的靜電勢能](#3-連續靜電荷分布的靜電勢能)
  - [3.1 無限細微分割（「剁餃子餡」）與套用離散公式](#31-無限細微分割剁餃子餡與套用離散公式)
  - [3.2 化為靜電勢形式與場能量積分（消去無窮遠表面項）](#32-化為靜電勢形式與場能量積分消去無窮遠表面項)
- [4. 正負號悖論：為何離散 $U$ 可為負（束縛態），連續 $U$ 卻恆大於等於零？](#4-正負號悖論為何離散-u-可為負束縛態連續-u-卻恆大於等於零)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 第三步搬運 $q_3$（分拆保守力各選最便路徑）與 $N$ 電荷通式 | [▶ 00:00](https://youtu.be/teBjf6cWzPs?t=0) | §2.4.2 Eqs. 2.40–2.42（pp. 92–94） |
| 靜電勢能 $U$ 與靜電勢 $V$ 的關係與物理意義 | [▶ 14:30](https://youtu.be/teBjf6cWzPs?t=870) | §2.4.1–2.4.2（pp. 90–93） |
| 連續電荷分布 $\rho\left(\vec{r}\right)$：無限細微分割套公式 | [▶ 25:02](https://youtu.be/teBjf6cWzPs?t=1502) | §2.4.3 Eq. 2.43（p. 94） |
| 改寫為 $\frac{1}{2}\iiint \rho V\,d^3r$、場能量公式與無窮遠邊界消去 | [▶ 35:37](https://youtu.be/teBjf6cWzPs?t=2137) | §2.4.3 Eqs. 2.44–2.45（pp. 94–96） |
| 正負號悖論解析：束縛態與兩種「打散」參考態的差異 | [▶ 46:12](https://youtu.be/teBjf6cWzPs?t=2772) | §2.4.4（pp. 96–98） |

---

## 1. 離散點電荷系統的靜電勢能：第三步與 $N$ 個點電荷通式

[▶ 00:00](https://youtu.be/teBjf6cWzPs?t=0)

### 1.1 第三步：搬運 $q_3$ 的兩條獨立路徑技巧

- **初態（第二步末態）**：$q_1$ 已就定位於 $\vec{r}_1$，$q_2$ 已就定位於 $\vec{r}_2$，其餘 $q_3, \dots, q_N$ 仍打散在無窮遠處。
- **末態**：$q_3$ 亦被無限緩慢地從無窮遠搬至 $\vec{r}_3$ 就定位；過程中時刻維持準靜態平衡 $\vec{F}_{\text{外},3} = -\vec{F}_3$（本集外力與外功記為 $\vec{F}_{\text{外},k}, W_{\text{外},k}$，對應第 26 集的 $\vec{F}_{\text{ext},k}, W_{\text{ext},k}$）。
- **受力檢討**（[▶ 01:32](https://youtu.be/teBjf6cWzPs?t=92)）：
  - $q_4, q_5, \dots, q_N$ 全程都在無窮遠處，對 $q_3$ 施加的靜電力大小均為 $0$。
  - 因此 $q_3$ 僅受來自 $q_1$ 與 $q_2$ 的靜電力：
    $$
    \vec{F}_3 = \vec{F}_{31} + \vec{F}_{32}
    $$
- **拆項與各自選取最簡路徑**（[▶ 02:40](https://youtu.be/teBjf6cWzPs?t=160)）：
  - 外界在第三步所做的功為
    $$
    W_{\text{外},3} = \int_{\infty}^{\vec{r}_3} \vec{F}_{\text{外},3}\cdot d\vec{r} = \int_{\infty}^{\vec{r}_3} \left(-\vec{F}_{31}\right)\cdot d\vec{r} + \int_{\infty}^{\vec{r}_3} \left(-\vec{F}_{32}\right)\cdot d\vec{r}
    $$
  - 關鍵技巧：$\vec{F}_{31}$ 與 $\vec{F}_{32}$ **分別都是保守力（conservative force）**，兩項線積分**各自與路徑無關**，因此可以對兩項**分別挑選不同的最簡積分路徑**！
    1. 第一項（$-\vec{F}_{31}$）：以 $q_1$ 所在位置 $\vec{r}_1$ 為中心，向 $\vec{r}_3$ 引出射線，讓 $q_3$ 從無窮遠沿該射線逆向搬至 $\vec{r}_3$。
    2. 第二項（$-\vec{F}_{32}$）：以 $q_2$ 所在位置 $\vec{r}_2$ 為中心，向 $\vec{r}_3$ 引出射線，讓 $q_3$ 從無窮遠沿該射線逆向搬至 $\vec{r}_3$。
  - 每一項的積分過程與第 26 集第二步搬運 $q_2$ 完全相同，直接寫出結果（[▶ 04:44](https://youtu.be/teBjf6cWzPs?t=284)）：
    $$
    W_{\text{外},3} = \frac{1}{4\pi\epsilon_0}\frac{q_3 q_1}{\left|\vec{r}_3 - \vec{r}_1\right|} + \frac{1}{4\pi\epsilon_0}\frac{q_3 q_2}{\left|\vec{r}_3 - \vec{r}_2\right|}
    $$

### 1.2 推廣至 $N$ 個點電荷與兩種求和寫法

[▶ 05:49](https://youtu.be/teBjf6cWzPs?t=349)

- 依此類推可寫出第 $4, 5, \dots, N$ 步的外界做功。
- **全宇宙能量守恆**：由於整個虛擬組裝過程保持 $\vec{F}_{\text{外}} = -\vec{F}_{\text{靜電}}$，全程動能變化 $\Delta K = 0$，故
  $$
  W_{\text{外}} = \Delta U = U_{\text{末}} - U_{\text{初}}
  $$
  約定「$N$ 個點電荷彼此打散至無窮遠」的初態勢能零點 $U_{\text{初}} = U_{\text{打散}} \equiv 0$，則末態靜電勢能即為總外界做功 $U = W_{\text{外}} = \sum_{n=1}^{N} W_{\text{外},n}$：
  $$
  U = \frac{1}{4\pi\epsilon_0}\sum_{\substack{i,j=1\\ i < j}}^{N} \frac{q_i q_j}{\left|\vec{r}_i - \vec{r}_j\right|} = \frac{1}{8\pi\epsilon_0}\sum_{\substack{i,j=1\\ i \neq j}}^{N} \frac{q_i q_j}{\left|\vec{r}_i - \vec{r}_j\right|}
  $$
- **為何搬運順序毫不影響結果？**（[▶ 07:59](https://youtu.be/teBjf6cWzPs?t=479)）
  1. 靜電力是保守力，做功量與過程（順序、路徑）無關。
  2. 【口頭】點電荷的編號 $q_1, q_2, \dots, q_N$ 本身就是人為任意命名的——今天把 $q_1$ 改叫 $q_5$、$q_2$ 改叫 $q_7$ 完全不影響物理，因此「先搬 $q_1$ 再搬 $q_2$…」根本不是什麼特殊順序。
- **為何不含 $i = j$ 項？** 點電荷自己不對自己施加靜電力，故無 $i = j$。
- **為何第二種寫法（$\frac{1}{2}\sum_{i\neq j}$）更優？**（[▶ 10:30](https://youtu.be/teBjf6cWzPs?t=630)）
  - 寫成 $i \neq j$ 會將每對 $\left(q_1 q_2\right)$ 與 $\left(q_2 q_1\right)$ 重複計算兩次，前面乘上 $\frac{1}{2}$ 修正即可。
  - 【口頭】第一種 $i < j$ 的寫法表面上看似 $q_i$ 與 $q_j$ 不對稱（雖然實質平等，但須動腦細想）；第二種 $\frac{1}{2}\sum_{i\neq j}$ **顯性地凸顯所有點電荷地位完全平等**。這份平等性將一路延伸到後續章節的**靜電學互易性（reciprocity）**（第 30–31 集），且在推廣至連續電荷分布時也遠比 $i < j$ 容易套用。

---

## 2. 靜電勢能 $U$ 與靜電勢 $V$ 的關係及量綱意義

[▶ 14:30](https://youtu.be/teBjf6cWzPs?t=870)

將每一步的外界做功（$W_{\text{外},1} = 0$ 略去）提出當步搬運的電荷量，對照靜電勢公式：

1. **第二步**（搬 $q_2$，[▶ 16:01](https://youtu.be/teBjf6cWzPs?t=961)）：
   $$
   W_{\text{外},2} = q_2 \left(\frac{1}{4\pi\epsilon_0}\frac{q_1}{\left|\vec{r}_2 - \vec{r}_1\right|}\right) = q_2\, V_1\left(\vec{r}_2\right)
   $$
   其中 $V_1\left(\vec{r}\right)$ 是已就定位的 $q_1$ 在空間任意點 $\vec{r}$ 產生的靜電勢，上式取其於 $\vec{r} = \vec{r}_2$ 處的值。
2. **第三步**（搬 $q_3$，[▶ 17:33](https://youtu.be/teBjf6cWzPs?t=1053)）：
   $$
   W_{\text{外},3} = q_3 \left(\frac{1}{4\pi\epsilon_0}\frac{q_1}{\left|\vec{r}_3 - \vec{r}_1\right|} + \frac{1}{4\pi\epsilon_0}\frac{q_2}{\left|\vec{r}_3 - \vec{r}_2\right|}\right) = q_3\, V_{1,2}\left(\vec{r}_3\right)
   $$
   （講者特別提醒下標 $1,2$ 指「$q_1$ 與 $q_2$ 兩個電荷」，不是數字十二。）
3. **第 $n$ 步**（搬 $q_n$，[▶ 18:34](https://youtu.be/teBjf6cWzPs?t=1114)）：
   $$
   W_{\text{外},n} = q_n \left(\frac{1}{4\pi\epsilon_0}\sum_{i=1}^{n-1}\frac{q_i}{\left|\vec{r}_n - \vec{r}_i\right|}\right) = q_n\, V_{1,2,\dots,n-1}\left(\vec{r}_n\right)
   $$

- **量綱與物理意義**（[▶ 20:09](https://youtu.be/teBjf6cWzPs?t=1209)）：
  - 靜電勢能 $U$ 可與動能 $K$ 相加得總能量，故 $\left[U\right] = \text{能量}$。
  - 由 $W_{\text{外},n} = q_n V_{1,\dots,n-1}\left(\vec{r}_n\right)$ 立即得
    $$
    \left[V\right] = \frac{\left[\text{能量}\right]}{\left[\text{電荷}\right]}
    $$
  - **靜電勢 $V$ 的物理意義**：在該步搬運過程中，外界把**單位點電荷**從無窮遠搬到該位置所須投入的能量（$1 \times V$）。

---

## 3. 連續靜電荷分布的靜電勢能

[▶ 25:02](https://youtu.be/teBjf6cWzPs?t=1502)

### 3.1 無限細微分割（「剁餃子餡」）與套用離散公式

- **問題設定**：設有一切合實際的連續靜電荷密度分布 $\rho\left(\vec{r}\right)$，分布在有限空間區域 $\Omega$ 內。外界要將電荷從打散狀態準靜態（$\Delta K = 0$）組合成此連續分布，所須投入的能量即為靜電勢能 $U = W_{\text{外}}$（同樣取打散狀態 $U_{\text{打散}} = 0$）。
- **核心思路：虛擬無限細微分割**（[▶ 26:38](https://youtu.be/teBjf6cWzPs?t=1598)）：
  - 【口頭】講者以「剁餃子餡（豆腐乾、小蝦米、碎肉剁得很細）」比喻：將連續分布 $\Omega$ 虛擬分割為無窮多個體積趨近 $\left(0^+\right)^3$ 的極小體積元，每一小塊只含空間中一點，等效為離散的點電荷系統。
  - 座標原點可選在 $\Omega$ 內或外（畫在外面純粹為了板書圖示清楚）。
  - 位於 $\vec{r}$ 處的小體積元帶電量對應 $q_i \to \rho\left(\vec{r}\right)d^3r$；位於 $\vec{r}'$ 處的小體積元帶電量對應 $q_j \to \rho\left(\vec{r}'\right)d^3r'$。
- **套用 $\frac{1}{2}\sum_{i\neq j}$ 離散通式**（[▶ 30:41](https://youtu.be/teBjf6cWzPs?t=1841)）：
  - 注意 $i < j$ 的形式對連續分布不好套用，必須套用顯性對稱的 $\frac{1}{2}\sum_{i\neq j}$ 形式（講者於 `31:12` 一度在板書漏抄 $\frac{1}{2}$ 並立刻自我修正）。
  - 將雙重求和化為對 $\vec{r}$ 與 $\vec{r}'$ 的雙重體積分（兩個三重積分）：
    $$
    U = \frac{1}{2}\cdot\frac{1}{4\pi\epsilon_0}\iiint_\Omega d^3r \iiint_\Omega d^3r'\,\frac{\rho\left(\vec{r}\right)\rho\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}
    $$

### 3.2 化為靜電勢形式與場能量積分（消去無窮遠表面項）

[▶ 35:37](https://youtu.be/teBjf6cWzPs?t=2137)

1. **辨識出靜電勢 $V\left(\vec{r}\right)$**（[▶ 36:08](https://youtu.be/teBjf6cWzPs?t=2168)）：
   將上式拆組，注意到括號內正是整團電荷分布在 $\vec{r}$ 點產生的靜電勢：
   $$
   U = \frac{1}{2}\iiint_\Omega \rho\left(\vec{r}\right)\underbrace{\left[\frac{1}{4\pi\epsilon_0}\iiint_\Omega \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}d^3r'\right]}_{V\left(\vec{r}\right)} d^3r = \frac{1}{2}\iiint_\Omega \rho\left(\vec{r}\right) V\left(\vec{r}\right) d^3r
   $$
2. **代入高斯定律微分形式**（[▶ 37:40](https://youtu.be/teBjf6cWzPs?t=2260)）：
   由 $\rho\left(\vec{r}\right) = \epsilon_0\,\nabla\cdot\vec{E}\left(\vec{r}\right)$ 代入：
   - `【Q&A】`（[▶ 38:11](https://youtu.be/teBjf6cWzPs?t=2291)）：板書誤把 $\rho\left(\vec{r}\right)$ 多寫一撇成 $\rho\left(\vec{r}'\right)$，學生即時發問指正；講者稱讚專心並更正回 $\vec{r}$（此處積分變數是 $\vec{r}$，沒有撇號）。
   $$
   U = \frac{\epsilon_0}{2}\iiint_\Omega V\left(\vec{r}\right)\left[\nabla\cdot\vec{E}\left(\vec{r}\right)\right] d^3r
   $$
3. **套用偏微分乘積公式（5）**（見第 11 集，[▶ 39:12](https://youtu.be/teBjf6cWzPs?t=2352)）：
   由 $\nabla\cdot\left(V\vec{E}\right) = \left(\nabla V\right)\cdot\vec{E} + V\left(\nabla\cdot\vec{E}\right)$ 移項，得
   $$
   V\left(\nabla\cdot\vec{E}\right) = \nabla\cdot\left(V\vec{E}\right) - \left(\nabla V\right)\cdot\vec{E}
   $$
   代入體積分：
   $$
   U = \frac{\epsilon_0}{2}\iiint_\Omega \nabla\cdot\left[V\left(\vec{r}\right)\vec{E}\left(\vec{r}\right)\right] d^3r - \frac{\epsilon_0}{2}\iiint_\Omega \left[\nabla V\left(\vec{r}\right)\right]\cdot\vec{E}\left(\vec{r}\right)\,d^3r
   $$
4. **套用散度定理與 $\vec{E} = -\nabla V$**（[▶ 40:28](https://youtu.be/teBjf6cWzPs?t=2428)）：
   - 第一項用散度定理化為包圍 $\Omega$ 的閉曲面 $\partial\Omega$ 面積分（$d\vec{A}$ 沿外法線方向）。
   - 第二項中 $-\nabla V\left(\vec{r}\right) = \vec{E}\left(\vec{r}\right)$，負號被吸收後化為 $+\vec{E}\cdot\vec{E} = \left|\vec{E}\right|^2$。
   $$
   U = \frac{\epsilon_0}{2}\oiint_{\partial\Omega} V\left(\vec{r}\right)\vec{E}\left(\vec{r}\right)\cdot d\vec{A} + \frac{\epsilon_0}{2}\iiint_\Omega \left|\vec{E}\left(\vec{r}\right)\right|^2 d^3r
   $$
5. **將積分區域由 $\Omega$ 擴大至全空間 $\mathbb{R}^3$**（[▶ 42:02](https://youtu.be/teBjf6cWzPs?t=2522)）：
   - 回到 $U = \frac{1}{2}\iiint_\Omega \rho\left(\vec{r}\right)V\left(\vec{r}\right)d^3r$：在 $\Omega$ 以外的所有空間 $\rho\left(\vec{r}\right) \equiv 0$，因此把積分區域從 $\Omega$ 擴大成全空間 $\mathbb{R}^3$ 只是多加了一堆零，數值不變！
   - 沿上述相同推導一路下來，體積分範圍變成全空間 $\mathbb{R}^3$，邊界則變成包住整個三維空間的無窮遠球面 $\partial\mathbb{R}^3$（講者板書記為「$\partial\text{全}$」，將全空間視為半徑 $R \to +\infty$ 的正圓球）：
     $$
     U = \frac{\epsilon_0}{2}\oiint_{\partial\mathbb{R}^3} V\left(\vec{r}\right)\vec{E}\left(\vec{r}\right)\cdot d\vec{A} + \frac{\epsilon_0}{2}\iiint_{\mathbb{R}^3} \left|\vec{E}\left(\vec{r}\right)\right|^2 d^3r
     $$
   - **量級估計消去面積分**（[▶ 44:35](https://youtu.be/teBjf6cWzPs?t=2675)）：因為電荷分布局限於有限區域 $\Omega$，在 $R \to +\infty$ 的大球面上：
     - 球面積 $\sim R^2$
     - $V\left(\vec{r}\right) \sim \dfrac{1}{R}$
     - $\left|\vec{E}\left(\vec{r}\right)\right| \sim \dfrac{1}{R^2}$
     
     三者相乘，面積分整體量級為
     $$
     R^2 \cdot \frac{1}{R} \cdot \frac{1}{R^2} = \frac{1}{R} \xrightarrow{R \to +\infty} 0
     $$
   - 於是邊界面積分嚴格歸零，得到**完全以靜電場表達的靜電勢能公式**：
     $$
     U = \frac{\epsilon_0}{2}\iiint_{\mathbb{R}^3} \left|\vec{E}\left(\vec{r}\right)\right|^2 d^3r
     $$
   - `【課本補充】` Griffiths §2.4.3（pp. 95–96）亦指出，體積擴大時，體積分 $\iiint \left|\vec{E}\right|^2 d^3r$ 單調增大，同時表面積項 $\oiint V\vec{E}\cdot d\vec{A}$ 單調減小至 $0$，兩者之和始終保持恆定等於總靜電勢能 $U$。

---

## 4. 正負號悖論：為何離散 $U$ 可為負（束縛態），連續 $U$ 卻恆大於等於零？

[▶ 46:12](https://youtu.be/teBjf6cWzPs?t=2772)

- **表面矛盾**：
  - 連續分布的場能量公式 $U = \frac{\epsilon_0}{2}\iiint_{\mathbb{R}^3}\left|\vec{E}\right|^2 d^3r$ 中，$\epsilon_0 > 0$、被積函數 $\left|\vec{E}\right|^2 \ge 0$，因此**必有 $U \ge 0$**（看似不存在束縛態）。
  - 但離散公式 $U = \frac{1}{8\pi\epsilon_0}\sum_{i\neq j}\frac{q_i q_j}{\left|\vec{r}_i - \vec{r}_j\right|}$ 卻完全可能小於零！
- **具體例子：$N = 2$ 的一正一負點電荷（束縛態）**（[▶ 46:44](https://youtu.be/teBjf6cWzPs?t=2804)）：
  - 代入離散公式立即得 $U < 0$。
  - **物理意義**：假設把 $+q$ 與 $-q$ 從無窮遠組裝就定位時，外界需做負功 $W_{\text{外}} = -10\text{ J}$（因兩者相吸，外界要拉住剎車不讓它們加速），即
    $$
    U_{\text{就定位}} - U_{\text{打散}} = W_{\text{外}} = -10\text{ J}
    $$
    反過來看：
    $$
    U_{\text{打散}} - U_{\text{就定位}} = +10\text{ J}
    $$
    代表若要把已組裝好的 $\pm q$ 拉回無窮遠拆散，外界必須抵抗靜電吸引力而投入 $+10\text{ J}$ 正能量。
  - 既然約定 $U_{\text{打散}} = 0\text{ J}$，則組裝態勢能為 $U_{\text{就定位}} = -10\text{ J} < 0$，這正是物理上的**束縛態（bound state）**。
- **癥結解析：並沒有算錯，而是兩種「打散」參考零態根本不同！**（[▶ 49:51](https://youtu.be/teBjf6cWzPs?t=2991)）
  兩套推導計算的都是 $U_{\text{就定位}} - U_{\text{打散}}$，且都設 $U_{\text{打散}} = 0$，但兩者的**「打散」定義截然不同**：

| 比較項目 | 離散點電荷的「打散」 | 連續電荷分布的「打散」 |
|---|---|---|
| 各電荷本身狀態 | $q_1, q_2, \dots, q_N$ **各自保持完整**（沒有破壞個別點電荷） | **徹底的打散**：連每一個 $1\text{ C}$ 的點電荷本身都被徹底拆碎、瀰漫到全空間 |
| 空間關係 | 僅是兩兩之間相距 $+\infty$ | 所有電荷元無限稀薄地散布於無窮遠 |
| 兩參考態間的能量差 | 從「連續徹底打散」走到「離散打散」，須先將瀰漫全空間的電荷分別聚攏成個別完整的 $q_1, \dots, q_N$（彼此仍相距 $\infty$），每聚攏一顆電荷**都要做正功**（自能，self-energy） | 能量基準點更低，因此把任何連續分布從徹底打散態組裝起來，總功必 $\ge 0$ |

- `【課本補充】` Griffiths §2.4.4（pp. 96–97）補充指出：若將單一點電荷視為半徑 $a \to 0$ 的連續電荷球，其自身組裝所需的自能（self-energy）$\propto q^2/a \to +\infty$。離散公式中刻意剔除了 $i = j$ 的自能項（因為預設每顆點電荷已預先存在、完整無缺），故只留下電荷間的交互作用能（可正可負）；而連續公式透過 $\iiint \left|\vec{E}\right|^2 d^3r$ 自動計入了所有體積元的自能與交互作用能，因此必然非負。

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 離散 $N$ 點電荷靜電勢能（兩寫法） | $U = \dfrac{1}{4\pi\epsilon_0}\sum_{i<j}\dfrac{q_i q_j}{\left|\vec{r}_i-\vec{r}_j\right|} = \dfrac{1}{8\pi\epsilon_0}\sum_{i\neq j}\dfrac{q_i q_j}{\left|\vec{r}_i-\vec{r}_j\right|}$ | 不含 $i=j$；第二式顯性體現平等性 |
| 第 $n$ 步外功與靜電勢 | $W_{\text{外},n} = q_n V_{1,\dots,n-1}\left(\vec{r}_n\right)$ | $V$ 為搬運單位電荷所需投入能量 |
| 連續電荷分布雙重積分式 | $U = \dfrac{1}{8\pi\epsilon_0}\iiint_\Omega d^3r \iiint_\Omega d^3r'\,\dfrac{\rho\left(\vec{r}\right)\rho\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}$ | 由無限細微分割套用 $\frac{1}{2}\sum_{i\neq j}$ 得來 |
| 連續電荷分布勢能式 | $U = \dfrac{1}{2}\iiint_\Omega \rho\left(\vec{r}\right)V\left(\vec{r}\right)d^3r$ | 積分區可無損擴至 $\mathbb{R}^3$ |
| 有限區 $\Omega$ 場＋邊界式 | $U = \dfrac{\epsilon_0}{2}\oiint_{\partial\Omega} V\vec{E}\cdot d\vec{A} + \dfrac{\epsilon_0}{2}\iiint_\Omega \left|\vec{E}\right|^2 d^3r$ | 高斯定律＋乘積公式（5）＋散度定理 |
| 全空間靜電場能量式 | $U = \dfrac{\epsilon_0}{2}\iiint_{\mathbb{R}^3} \left|\vec{E}\left(\vec{r}\right)\right|^2 d^3r \ge 0$ | 有限分布下 $S_\infty$ 邊界項 $\sim 1/R \to 0$ |
| 正負號悖論關鍵 | 離散「打散」保持各 $q_i$ 完整（不含自能，可負＝束縛態）；連續「打散」徹底拆碎瀰漫全空間（含正自能，必 $\ge 0$） | 兩套公式的零點參考態不同 |

---

## 6. 與後續集數的連結

- **下節續講小尾巴**（[▶ 53:01](https://youtu.be/teBjf6cWzPs?t=3181)）：講者預告靜電勢能尚有若干小尾巴未講完（例如能量密度的局域化詮釋、疊加原理對能量不成立的交叉項等），將於下次上課（11 月 16 日）補齊後進入第 28 集《界面上的連接條件》。
- **靜電學的互易性（第 30–31 集）**：本集強調的 $\frac{1}{2}\sum_{i\neq j}$ 電荷地位平等性，正是後續推導靜電學互易定理（Green's reciprocity theorem）的起點。
- **導體表面靜電力與場能量（第 33 集）**：靜電場能量密度 $u_e = \frac{\epsilon_0}{2}\left|\vec{E}\right|^2$ 亦將在後續計算導體表面靜電壓力及電磁場能量守恆（Poynting 定理）時扮演核心角色。
