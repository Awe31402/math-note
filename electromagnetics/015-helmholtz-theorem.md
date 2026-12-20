---
course: 電磁學（一）（中興大學物理系）
episode: 15
lecture: 電磁學（一）5-3 數學工具（Helmholtz 定理）
date: 2020-10-06（YouTube 上傳日）
video: https://youtu.be/vPiadV4LTpA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.6.1（pp. 52–53）、Problem 1.20（p. 20）、Problem 1.61(b)（p. 56）、Appendix B（PDF pp. 39, 71–72, 75）
---

# 第 15 集 · 電磁學（一）5-3：Helmholtz 定理的完整構造性證明 [▶ 影片](https://youtu.be/vPiadV4LTpA)

← 上一集：[014（三維 Delta 函數）](014-three-dimensional-delta-function.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[016（電磁學概論三之一）](016-em-overview-maxwell-equations-and-wave-equation.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 15 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（48:18，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.6.1、Problem 1.20, 1.61(b)（課本 pp. 20, 52–53, 56）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Helmholtz 定理」常聽成「Helm Holtz／Helm Host／Helm Post／Hanhold／Helm-Holstein 定理」，「旋度」聽成「弦度／懸度／旋渡／全度／選度」，「散度」聽成「閃度」，「未知待解」聽成「未知在解／位置代解」，「唯一確定」聽成「為一確定」，「時變場」聽成「十遍／識變場」，「$\nabla'$（del prime）」聽成「倒三角算符上面寫一撇／一片」，「$\Delta$（衰減指數）」聽成「表卡／delta」，「$\vec{r}'$」聽成「R'／R2 間 R'」，「無窮大」聽成「正無重大／這種窮大」，「curl」聽成「Code」，「常向量場」聽成「長向量長」，「Problem 1.61(b)」聽成「第 61 個習題的 B 小題／第一小題」。板書安靜書寫空檔（`08:02–08:32`、`19:00`、`22:53–23:53`、`29:37–30:07`、`37:51–39:21`）出現的字幕組字樣與「鼻子」「片段」為 whisper 靜音幻覺，正文一律略過。

> 這一集是整個「數學工具」單元（第 1–15 集）的壓軸與最高峰——**Helmholtz 定理（Helmholtz's theorem）**。前面花費五週建立的向量代數、正交座標、梯度／散度／旋度、散度定理、向量偏微分恆等式 (5)(6)(7) 與三維 Dirac Delta 函數，在本集**全數集結**！老師採用一套比課本附錄 B 更精巧的輔助場 $\vec{W}\left(\vec{r}\right)$ 構造法：先證出「任意向量場皆可分解為 $\nabla\times\vec{A} + \nabla T$」的中間結果，再引入**帶撇微分算符 $\nabla'$** 與無窮遠處 $\left|\vec{F}\right| \sim 1/\left|\vec{r}\right|^{1+\Delta}\ \left(\Delta > 0\right)$ 的邊界衰減條件，逐項消去遠處邊界面積分，嚴格證出**向量場可由其散度與旋度唯一確定**，並以 Griffiths Problem 1.20 檢驗邊界條件的不可或缺性。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Helmholtz 定理的敘述、自洽條件與無窮遠邊界條件](#1-helmholtz-定理的敘述自洽條件與無窮遠邊界條件)
- [2. 構造性證明 Part I：輔助向量場 $\vec{W}\left(\vec{r}\right)$ 與中間分解式](#2-構造性證明-part-i輔助向量場-vecwleftrright-與中間分解式)
  - [2.1 構造 $\vec{W}\left(\vec{r}\right)$ 並證明 $\nabla^2\vec{W} = -\vec{F}$](#21-構造-vecwleftrright-並證明-nabla2vecw---vecf)
  - [2.2 套用恆等式 (7) 得中間結果 $\vec{F} = \nabla\times\vec{A} + \nabla T$](#22-套用恆等式-7-得中間結果-vecf--nablatimesveca--nabla-t)
- [3. 構造性證明 Part II：追究純量勢 $T\left(\vec{r}\right)$（引入 $\nabla'$ 與無窮遠量級估算）](#3-構造性證明-part-ii追究純量勢-tleftrright引入-nabla-與無窮遠量級估算)
- [4. 構造性證明 Part III：追究向量勢 $\vec{A}\left(\vec{r}\right)$（利用 Griffiths Prob. 1.61(b)）](#4-構造性證明-part-iii追究向量勢-vecaleftrright利用-griffiths-prob-161b)
- [5. 唯一性推論與課堂思考題（Griffiths Problem 1.20）](#5-唯一性推論與課堂思考題griffiths-problem-120)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| Helmholtz 定理敘述、自洽條件 $\nabla\cdot\vec{C}=0$ 與無窮遠邊界條件 | [▶ 00:00](https://youtu.be/vPiadV4LTpA?t=0) | §1.6.1（pp. 52–53） |
| 構造輔助向量場 $\vec{W}\left(\vec{r}\right)$ 並證 $\nabla^2\vec{W} = -\vec{F}$ | [▶ 09:02](https://youtu.be/vPiadV4LTpA?t=542) | 課堂自建證明（異於 Appendix B） |
| 套用恆等式 (7) 得中間結果 $\vec{F} = \nabla\times\vec{A} + \nabla T$ | [▶ 16:50](https://youtu.be/vPiadV4LTpA?t=1010) | §1.2.7 Eq. 1.47（p. 23） |
| 追究純量勢 $T\left(\vec{r}\right)$：引入 $\nabla'$、散度定理與 $R^\Delta$ 量級估算 | [▶ 24:23](https://youtu.be/vPiadV4LTpA?t=1463) | §1.2.6 (iii), §1.3.4 |
| 追究向量勢 $\vec{A}\left(\vec{r}\right)$：套用散度定理變形（Prob. 1.61(b)） | [▶ 39:51](https://youtu.be/vPiadV4LTpA?t=2391) | Problem 1.61(b)（p. 56） |
| 唯一性總結與課堂思考題（Problem 1.20 是否矛盾？） | [▶ 46:14](https://youtu.be/vPiadV4LTpA?t=2774) | §1.6.1, Problem 1.20（pp. 20, 53） |

---

## 1. Helmholtz 定理的敘述、自洽條件與無窮遠邊界條件

[▶ 00:00](https://youtu.be/vPiadV4LTpA?t=0)

在電磁學中，物理規律（馬克士威方程組）是以電場 $\vec{E}$ 與磁場 $\vec{B}$ 的**散度與旋度**來表述的。**Helmholtz 定理**回答一個最根本的數學問題：給定未知待解向量場 $\vec{F}\left(\vec{r}, t\right)$ 的散度與旋度，能否將 $\vec{F}$ **唯一確定**下來？（與前面相同，若 $\vec{F}$ 為時變場，整個推導將時刻 $t$ **暫時凍結**，對任意固定時刻 $t$ 皆成立，以下簡寫作 $\vec{F}\left(\vec{r}\right)$。）

> **Helmholtz 定理（全三維空間版本）**
> 設未知向量場 $\vec{F}\left(\vec{r}\right)$ 在全三維空間 $\mathbb{R}^3$ 中行為良好，且滿足：
> 1. **已知散度與旋度**：
>    $$
>    \nabla \cdot \vec{F}\left(\vec{r}\right) = D\left(\vec{r}\right), \qquad \nabla \times \vec{F}\left(\vec{r}\right) = \vec{C}\left(\vec{r}\right)
>    $$
>    - **自洽條件（不可亂給！）**（[▶ 03:49](https://youtu.be/vPiadV4LTpA?t=229)）：因恆等式 (4) 保證 $\nabla\cdot\left(\nabla\times\vec{F}\right) \equiv 0$，給定的旋度場 $\vec{C}$ 必須滿足 **$\nabla\cdot\vec{C} = 0$**，否則問題不自洽而無解。
> 2. **無窮遠邊界條件（不可或缺！）**（[▶ 04:23](https://youtu.be/vPiadV4LTpA?t=263)、[▶ 33:32](https://youtu.be/vPiadV4LTpA?t=2012)）：
>    全三維空間的邊界就是「遠在天邊的那一圈」（$\left|\vec{r}\right| \to +\infty$），要求 $\vec{F}$ 在無窮遠處以至少比 $1/\left|\vec{r}\right|$ 更快的冪次衰減至零，即存在某實數 $\Delta > 0$ 使得：
>    $$
>    \left|\vec{F}\left(\vec{r}\right)\right| \sim \mathcal{O}\left(\frac{1}{\left|\vec{r}\right|^{1 + \Delta}}\right) \qquad \left(\left|\vec{r}\right| \to +\infty,\ \Delta > 0\right)
>    $$
>
> **結論**：$\vec{F}\left(\vec{r}\right)$ 被其散度與旋度**唯一確定**，且具顯式表達式：
> $$
> \vec{F}\left(\vec{r}\right) = \nabla \times \vec{A}\left(\vec{r}\right) + \nabla T\left(\vec{r}\right)
> $$
> 其中
> $$
> T\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\cdot\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV', \qquad \vec{A}\left(\vec{r}\right) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\times\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
> $$

---

## 2. 構造性證明 Part I：輔助向量場 $\vec{W}\left(\vec{r}\right)$ 與中間分解式

[▶ 09:02](https://youtu.be/vPiadV4LTpA?t=542)

老師指出本課採用的證明比課本附錄 B 更直接、更聰明。

### 2.1 構造 $\vec{W}\left(\vec{r}\right)$ 並證明 $\nabla^2\vec{W} = -\vec{F}$

1. 對任意未知待解向量場 $\vec{F}\left(\vec{r}\right)$，先構造一個輔助向量場 $\vec{W}\left(\vec{r}\right)$：
   $$
   \vec{W}\left(\vec{r}\right) \equiv \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$
   （其中積分變數是 $\vec{r}' = \left(x', y', z'\right)$，積遍整個三維空間 $\mathbb{R}^3$。）
2. **對 $\vec{W}\left(\vec{r}\right)$ 取向量 Laplacian $\nabla^2\vec{W}$**（在**直角座標系**中進行，因為向量 Laplacian 的分量展開僅於直角座標有定義，[▶ 09:34](https://youtu.be/vPiadV4LTpA?t=574)）：
   - $\nabla^2$ 是對**未帶撇變數** $\vec{r} = \left(x, y, z\right)$ 取二次偏微，與積分變數 $\vec{r}'$ 互不相干；假設各分量行為良好，可將 $\nabla^2$ 移入積分號內，且僅作用在含 $\vec{r}$ 的純量因子 $\dfrac{1}{\left|\vec{r} - \vec{r}'\right|}$ 上（$\vec{F}\left(\vec{r}'\right)$ 視作常數）：
     $$
     \nabla^2 \vec{W}\left(\vec{r}\right) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \vec{F}\left(\vec{r}'\right)\,\nabla^2\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV'
     $$
3. **套用三維 Delta 函數核心公式**（[▶ 12:40](https://youtu.be/vPiadV4LTpA?t=760)）：
   - 先將 $\nabla^2$ 寫成 $\nabla\cdot\nabla$，並利用連假習題（以源點 $\vec{r}'$ 為新原點的球座標系或直角座標系皆可驗證；承第 14 集記號，相對位置向量亦可寫作 $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}'$、單位向量 $\vec{e}_{\mathscr{r}} = \vec{\mathscr{r}}/\mathscr{r}$）：
     $$
     \nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) = -\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|^3} = -\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}
     $$
   - 再套第 14 集剛證完的三維 $\delta$ 函數恆等式：
     $$
     \nabla^2\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) = -\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = -4\pi\,\delta^3\left(\vec{r} - \vec{r}'\right)
     $$
4. **消去 $4\pi$ 並以三維 $\delta$ 篩選性積出**（[▶ 14:43](https://youtu.be/vPiadV4LTpA?t=883)）：
   利用三維 $\delta$ 函數的偶函數性 $\delta^3\left(\vec{r} - \vec{r}'\right) = \delta^3\left(\vec{r}' - \vec{r}\right)$，因全空間積分必包含 $\vec{r}' = \vec{r}$：
   $$
   \nabla^2\vec{W}\left(\vec{r}\right) = -\iiint_{\mathbb{R}^3} \vec{F}\left(\vec{r}'\right)\,\delta^3\left(\vec{r}' - \vec{r}\right)\,dV' = -\vec{F}\left(\vec{r}\right)
   $$
   因此得到核心起點：
   $$
   \vec{F}\left(\vec{r}\right) = -\nabla^2\vec{W}\left(\vec{r}\right)
   $$

### 2.2 套用恆等式 (7) 得中間結果 $\vec{F} = \nabla\times\vec{A} + \nabla T$

[▶ 16:50](https://youtu.be/vPiadV4LTpA?t=1010)

由第 11 集證明的恆等式 (7)：$\nabla\times\left(\nabla\times\vec{W}\right) = \nabla\left(\nabla\cdot\vec{W}\right) - \nabla^2\vec{W}$，移項得 $-\nabla^2\vec{W} = \nabla\times\left(\nabla\times\vec{W}\right) - \nabla\left(\nabla\cdot\vec{W}\right)$。代入上式：

$$
\vec{F}\left(\vec{r}\right) = \nabla\times\left(\nabla\times\vec{W}\right) + \nabla\left(-\nabla\cdot\vec{W}\right) \equiv \nabla\times\vec{A}\left(\vec{r}\right) + \nabla T\left(\vec{r}\right)
$$

其中暫記：
$$
\vec{A}\left(\vec{r}\right) \equiv \nabla\times\vec{W}\left(\vec{r}\right), \qquad T\left(\vec{r}\right) \equiv -\nabla\cdot\vec{W}\left(\vec{r}\right)
$$

- **中間結論的意義與不足**（[▶ 19:38](https://youtu.be/vPiadV4LTpA?t=1178)）：這一步已顯示「任何行為良好的向量場皆可寫成某向量場的旋度加上某純量場的梯度」，但這**還不是 Helmholtz 定理**——因為 $\vec{A}$ 與 $T$ 目前還寫成未知場 $\vec{F}$ 本身的積分（透過 $\vec{W}$），尚未轉成已知的「散度 $\nabla'\cdot\vec{F}$ 與旋度 $\nabla'\times\vec{F}$」！接下來繼續追究 $T$ 與 $\vec{A}$ 的明確形式。

---

## 3. 構造性證明 Part II：追究純量勢 $T\left(\vec{r}\right)$（引入 $\nabla'$ 與無窮遠量級估算）

[▶ 24:23](https://youtu.be/vPiadV4LTpA?t=1463)

1. **將 $\nabla\cdot$ 移入積分並套用恆等式 (5)**：
   $$
   T\left(\vec{r}\right) = -\nabla\cdot\vec{W}\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \nabla\cdot\left(\frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV'
   $$
   套用第 11 集恆等式 (5) $\nabla\cdot\left(f\vec{F}\right) = \left(\nabla f\right)\cdot\vec{F} + f\left(\nabla\cdot\vec{F}\right)$。因為 $\nabla$ 對 $\vec{r}$ 偏微而 $\vec{F}\left(\vec{r}'\right)$ 只含 $\vec{r}'$，故 $\nabla\cdot\vec{F}\left(\vec{r}'\right) = 0$，只剩第一項：
   $$
   T\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \vec{F}\left(\vec{r}'\right)\cdot\nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV'
   $$

2. **引入新記號 $\nabla'$（對 $\vec{r}'$ 偏微）並轉換微分對象**（[▶ 25:59](https://youtu.be/vPiadV4LTpA?t=1559)）：
   - **本課首次出現的記號**：$\nabla$ 對 $\left(x, y, z\right)$ 取偏微；右上角加一撇的 **$\nabla'$** 對 $\left(x', y', z'\right)$ 取偏微。
   - 因為 $\dfrac{1}{\left|\vec{r} - \vec{r}'\right|}$ 中 $\vec{r}$ 與 $\vec{r}'$ 僅以**相減**形式出現，由連鎖律立刻滿足：
     $$
     \nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) = -\nabla'\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)
     $$
   - 代入上式，兩個負號**負負得正消去**：
     $$
     T\left(\vec{r}\right) = +\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \vec{F}\left(\vec{r}'\right)\cdot\nabla'\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV'
     $$

3. **在 $\vec{r}'$ 變數下逆套恆等式 (5) 並應用散度定理**（[▶ 28:10](https://youtu.be/vPiadV4LTpA?t=1690)）：
   由 $\nabla'\cdot\left(\dfrac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}\right) = \vec{F}\left(\vec{r}'\right)\cdot\nabla'\left(\dfrac{1}{\left|\vec{r}-\vec{r}'\right|}\right) + \dfrac{\nabla'\cdot\vec{F}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}$，移項代入後對第一項套用散度定理（$S_\infty$ 為全空間邊界球面 $\left|\vec{r}'\right| \to +\infty$）：
   $$
   T\left(\vec{r}\right) = \frac{1}{4\pi}\oiint_{S_\infty} \frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\cdot d\vec{A}' - \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\cdot\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$

4. **無窮遠邊界面積分的量級估算**（[▶ 32:32](https://youtu.be/vPiadV4LTpA?t=1952)）：
   取以原點為中心、半徑 $R = \left|\vec{r}'\right| \to +\infty$ 的巨大球面作全空間邊界（$\vec{r}$ 固定，故相對距離 $\left|\vec{r} - \vec{r}'\right| \sim R \to +\infty$）：
   - 分母因子 $\dfrac{1}{\left|\vec{r} - \vec{r}'\right|} \sim \dfrac{1}{R}$；
   - 依邊界條件，$\left|\vec{F}\left(\vec{r}'\right)\right| \sim \dfrac{1}{R^{1 + \Delta}}\ \left(\Delta > 0\right)$；
   - 被積函數量級為 $\dfrac{1}{R^{2 + \Delta}}$，乘上巨大球面總面積 $4\pi R^2$，整體面積分上界量級為：
     $$
     \left|\oiint_{S_\infty} \frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\cdot d\vec{A}'\right| \sim \frac{4\pi R^2}{R^{2 + \Delta}} = \frac{4\pi}{R^\Delta} \xrightarrow{R \to +\infty} 0 \qquad \left(\text{因 }\Delta > 0\right)
     $$
   因此第一項邊界面積分**嚴格為零**，只留下第二項：
   $$
   T\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\cdot\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$

---

## 4. 構造性證明 Part III：追究向量勢 $\vec{A}\left(\vec{r}\right)$（利用 Griffiths Prob. 1.61(b)）

[▶ 39:51](https://youtu.be/vPiadV4LTpA?t=2391)

1. **將 $\nabla\times$ 移入積分並套用恆等式 (6)**：
   $$
   \vec{A}\left(\vec{r}\right) = \nabla\times\vec{W}\left(\vec{r}\right) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \nabla\times\left(\frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV'
   $$
   套用第 11 集恆等式 (6) $\nabla\times\left(f\vec{F}\right) = \left(\nabla f\right)\times\vec{F} + f\left(\nabla\times\vec{F}\right)$。因 $\nabla\times\vec{F}\left(\vec{r}'\right) = \vec{0}$，只剩第一項：
   $$
   \vec{A}\left(\vec{r}\right) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) \times \vec{F}\left(\vec{r}'\right)\,dV'
   $$

2. **將 $\nabla$ 改為 $-\nabla'$，並在 $\vec{r}'$ 變數下逆套恆等式 (6)**（[▶ 40:52](https://youtu.be/vPiadV4LTpA?t=2452)）：
   $$
   \vec{A}\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \nabla'\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) \times \vec{F}\left(\vec{r}'\right)\,dV'
   $$
   利用 $\nabla'\times\left(\dfrac{\vec{F}}{\left|\vec{r}-\vec{r}'\right|}\right) = \nabla'\left(\dfrac{1}{\left|\vec{r}-\vec{r}'\right|}\right)\times\vec{F} + \dfrac{\nabla'\times\vec{F}}{\left|\vec{r}-\vec{r}'\right|}$，移項代入（注意外層負號讓第二項**負負得正**！）：
   $$
   \vec{A}\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\mathbb{R}^3} \nabla'\times\left(\frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\right)\,dV' + \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\times\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$

3. **對第一項套用「散度定理的旋度變形」（Griffiths Problem 1.61(b)，p. 56）**（[▶ 41:57](https://youtu.be/vPiadV4LTpA?t=2517)）：
   > **輔助定理（課本習題 1.61(b)）**：對任意封閉曲面 $S = \partial V$，
   > $$
   > \iiint_V \left(\nabla\times\vec{v}\right)\,dV = -\oiint_S \vec{v} \times d\vec{A}
   > $$
   > **課堂提示證法**：從散度定理 $\iiint_V \left(\nabla\cdot\vec{u}\right)dV = \oiint_S \vec{u}\cdot d\vec{A}$ 出發，將 $\vec{u}$ 代入 $\vec{v} \times \vec{c}$（其中 $\vec{c}$ 為任意**常向量場**），利用恆等式 (10) 與純量三重積循環不變即可證出！（老師勾選此題為必做習題。）

   套入第一項得（負負得正）：
   $$
   \vec{A}\left(\vec{r}\right) = +\frac{1}{4\pi}\oiint_{S_\infty} \frac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|} \times d\vec{A}' + \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\times\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$

4. **無窮遠邊界面積分再次消失**（[▶ 44:12](https://youtu.be/vPiadV4LTpA?t=2652)）：
   與第 3 節完全相同的量級估算：$\dfrac{4\pi R^2}{R \cdot R^{1+\Delta}} = \dfrac{4\pi}{R^\Delta} \to 0$，第一項消失，只剩下：
   $$
   \vec{A}\left(\vec{r}\right) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla'\times\vec{F}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,dV'
   $$
   代回 $\vec{F} = \nabla\times\vec{A} + \nabla T$，**Helmholtz 定理完全得證**！$\square$

---

## 5. 唯一性推論與課堂思考題（Griffiths Problem 1.20）

[▶ 46:14](https://youtu.be/vPiadV4LTpA?t=2774)

- **唯一性特例推論**：若一個滿足無窮遠衰減邊界條件（$\left|\vec{F}\right| \sim 1/\left|\vec{r}\right|^{1+\Delta}$）的向量場，在全空間處處滿足 $\nabla\cdot\vec{F} = 0$ 且 $\nabla\times\vec{F} = \vec{0}$，則代入上式立刻得 $T \equiv 0,\ \vec{A} \equiv \vec{0}$，因此 **$\vec{F} \equiv \vec{0}$ 只可能是零向量場**！
- **課堂思考題**（[▶ 06:30](https://youtu.be/vPiadV4LTpA?t=390)、[▶ 47:19](https://youtu.be/vPiadV4LTpA?t=2839)）：
  演習課解 Griffiths Problem 1.20（p. 20）時，大家一口氣湊出三個甚至無窮多個**非零**向量場（還是 $x, y, z$ 的函數），它們處處散度為零、旋度也為零。這有沒有跟 Helmholtz 定理矛盾？

> 以下**不是逐字稿內容**，是依本集無窮遠邊界條件推論的解答：
> **完全不矛盾！**Problem 1.20 構造出的非零無散無旋場（例如常向量場 $\vec{F} = \vec{c}$，或 Griffiths §1.6.1 p. 53 舉的 $\vec{F} = yz\,\vec{e}_x + zx\,\vec{e}_y + xy\,\vec{e}_z$、$\vec{F} = \sin x\cosh y\,\vec{e}_x - \cos x\sinh y\,\vec{e}_y$），在 $\left|\vec{r}\right| \to +\infty$ 時要麼不趨近於零、要麼發散，**全部違反了 Helmholtz 定理的無窮遠邊界條件**，因此邊界面積分並不為零，定理的「必為零向量場」結論自然不適用。這正凸顯了**邊界條件與微分方程缺一不可**！

---

## 6. 一頁速查表

### Helmholtz 定理完整公式與證明鏈

| 步驟 | 核心式子 | 用到的前置工具 |
|---|---|---|
| **定理前提** | 給定 $\nabla\cdot\vec{F} = D$、$\nabla\times\vec{F} = \vec{C}$（須 $\nabla\cdot\vec{C}=0$），且無窮遠 $\left|\vec{F}\right| \sim 1/\left|\vec{r}\right|^{1+\Delta}\ \left(\Delta>0\right)$ | 恆等式 (4) 自洽性＋全空間邊界條件 |
| **Step 1：建 $\vec{W}$** | $\vec{W}\left(\vec{r}\right) \equiv \dfrac{1}{4\pi}\iiint \dfrac{\vec{F}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}dV' \implies \nabla^2\vec{W} = -\vec{F}$ | 直角座標 $\nabla^2\vec{W}$＋三維 $\delta$ 函數 $\nabla^2\left(\frac{1}{\left|\vec{r}-\vec{r}'\right|}\right) = -4\pi\delta^3\left(\vec{r}-\vec{r}'\right)$（第 14 集） |
| **Step 2：中間分解** | $\vec{F} = -\nabla^2\vec{W} = \nabla\times\underbrace{\left(\nabla\times\vec{W}\right)}_{\vec{A}} + \nabla\underbrace{\left(-\nabla\cdot\vec{W}\right)}_{T}$ | 恆等式 (7)：$\nabla\times\left(\nabla\times\vec{W}\right) = \nabla\left(\nabla\cdot\vec{W}\right) - \nabla^2\vec{W}$（第 11 集） |
| **Step 3：求 $T\left(\vec{r}\right)$** | $T\left(\vec{r}\right) = -\dfrac{1}{4\pi}\iiint_{\mathbb{R}^3} \dfrac{\nabla'\cdot\vec{F}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}dV'$ | 恆等式 (5)＋$\nabla \to -\nabla'$＋散度定理＋$\dfrac{R^2}{R^{2+\Delta}} \to 0$ |
| **Step 4：求 $\vec{A}\left(\vec{r}\right)$** | $\vec{A}\left(\vec{r}\right) = +\dfrac{1}{4\pi}\iiint_{\mathbb{R}^3} \dfrac{\nabla'\times\vec{F}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}dV'$ | 恆等式 (6)＋$\nabla \to -\nabla'$＋Prob. 1.61(b) $\iiint\nabla\times\vec{v}\,dV = -\oiint\vec{v}\times d\vec{A}$＋$\dfrac{R^2}{R^{2+\Delta}} \to 0$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 給定散度與旋度＋邊界條件即唯一決定向量場 | 第 016–018 集（電磁學概論：為什麼馬克士威方程剛好就是給出 $\vec{E}, \vec{B}$ 的散度與旋度！） |
| 無旋場 $\vec{F} = \nabla T$（$T = -\frac{1}{4\pi}\iiint \frac{\nabla'\cdot\vec{F}}{\left|\vec{r}-\vec{r}'\right|}dV'$） | 第 019–021 集（靜電學：$\nabla\times\vec{E}=\vec{0},\ \nabla\cdot\vec{E}=\rho/\epsilon_0 \implies \vec{E}=-\nabla V,\ V = \frac{1}{4\pi\epsilon_0}\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}dV'$！） |
| 無散場 $\vec{F} = \nabla\times\vec{A}$（$\vec{A} = \frac{1}{4\pi}\iiint \frac{\nabla'\times\vec{F}}{\left|\vec{r}-\vec{r}'\right|}dV'$） | 第 067–070 集（靜磁學：$\nabla\cdot\vec{B}=0,\ \nabla\times\vec{B}=\mu_0\vec{J} \implies \vec{B}=\nabla\times\vec{A},\ \vec{A} = \frac{\mu_0}{4\pi}\iiint \frac{\vec{J}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}dV'$！） |

---

## 附：本集一句話總結

> **Helmholtz 定理以輔助場 $\vec{W}$ 串起三維 $\delta$ 函數、恆等式 (5)–(7) 與散度定理，證明了只要滿足無窮遠衰減邊界條件，任何向量場都由其散度（純量勢積分）與旋度（向量勢積分）唯一確定——這正是馬克士威方程組足以完整決定電磁場的數學基石。**

---

*筆記依據中興大學物理系「電磁學（一）」5-3 錄影逐字稿（whisper large-v3-turbo，48:18）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.6.1 整理。*
