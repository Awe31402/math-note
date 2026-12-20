---
course: 電磁學（二）（中興大學物理系）
episode: 60
lecture: 電磁學（二）4-2 例題五六和唯一性定理
date: 2021-03-19（YouTube 上傳日）
video: https://youtu.be/PSgnna-i9Ls
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.1–§4.4.2 Example 4.5–4.6（pp. 187–190）、Problem 4.38（p. 207）
---

# 第 60 集 · 電磁學（二）4-2：例題五（包覆介質之金屬球）、例題六（介質電容器）與介質靜電學唯一性定理 [▶ 影片](https://youtu.be/PSgnna-i9Ls)

← 上一集：[059（界面上的連接條件和例題四）](059-interface-boundary-conditions-and-example-4.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[061（例題七）](061-example-7-dielectric-sphere-in-uniform-field.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 60 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（52:16，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4（SI 單位制）

---

## 本集概要

1. **例題五完整求解（帶電金屬球外包最簡單介質球殼）**：對應 Griffiths Example 4.5。確認整個問題具球對稱，採「先求 $\vec{D}$、再求 $\vec{E}_{\mathrm{total}}$、最後分段積分求 $V_{\mathrm{total}}$」求出球內外場量與球心靜電勢，強調介質內觀察到的場強折損 $\frac{1}{\epsilon_r}$ 即為屏蔽效應，並佈置求束縛電荷（驗證總和為零）與金屬球殼變體習題。
2. **例題六（平行板電容器填入最簡單絕緣介質）**：對應 Griffiths Example 4.6。以「水桶裝水 vs. 電筒裝電（$Q = C\Delta V$）」直觀類比電容，直接套用屏蔽效應推得 $\Delta V_{\text{現}} = \frac{1}{\epsilon_r}\Delta V_{\text{原}}$，故 $C = \epsilon_r C_0 > C_0$。
3. **介質背景中的靜電學唯一性定理**：對應 Griffiths Problem 4.38。對含給定自由電荷 $\rho_f$、多塊給定介電常數 $\epsilon_{r,i}$ 之最簡單介質、以及邊界 $\partial\Omega$ 給定 Dirichlet 條件的區域 $\Omega$，以反證法構造體積分 $\int_\Omega \nabla\cdot\left(V_3 \vec{D}_3\right) d\tau$，雙向計算（散度定理得 $0$ vs. 乘積法則得半負定積分）嚴格證出 $\vec{E}_3 \equiv \vec{0}$ 與 $V_1 = V_2$。

---

## 1. 例題五（接續第 59 集）：帶電金屬球外包最簡單介質球殼

[▶ 00:00](https://youtu.be/PSgnna-i9Ls?t=0) 對應 Griffiths 4th Ed. **Example 4.5**（pp. 187–188，Fig. 4.20）。半徑 $a$ 的實心金屬球帶自由電荷 $Q$，外包一層內徑 $a$、外徑 $b$、電容率為常數 $\epsilon$ 的最簡單絕緣介質球殼，外部 $r > b$ 為真空。

### 1.1 分區求 $\vec{D}$ 與 $\vec{E}_{\mathrm{total}}$

1. **整體對稱性**：金屬球與介質殼皆球對稱且介質各向同性，故**整個問題具球對稱**；介質區與真空區內部處處皆滿足 $\nabla\times\vec{D} = \vec{0}$。
2. **金屬球內部（$r < a$）**：達靜電平衡後內部處處 $\vec{E}_{\mathrm{total}} = \vec{0}$、$\rho_{\mathrm{total}} = 0$；自由電荷 $Q$ 均勻分布於球面 $r = a$ 上，自由面電荷密度為 $\sigma_f = \frac{Q}{4\pi a^2}$。
3. **介質殼內（$a < r < b$）與外部真空（$r > b$）** [▶ 01:33](https://youtu.be/PSgnna-i9Ls?t=93)：
   套用球對稱高斯球面於 $\oint \vec{D}\cdot d\vec{a} = Q_f$，兩區皆得：
   $$\vec{D}\left(\vec{r}\right) = \frac{Q}{4\pi r^2}\vec{e}_r \qquad \left(r > a\right)$$
   再各除以所在區域電容率（介質為 $\epsilon$，真空為 $\epsilon_0$），得全空間總靜電場：
   $$\vec{E}_{\mathrm{total}}\left(\vec{r}\right) = \begin{cases} \vec{0}, & r < a \\[6pt] \dfrac{Q}{4\pi \epsilon r^2}\vec{e}_r = \dfrac{1}{\epsilon_r}\dfrac{Q}{4\pi \epsilon_0 r^2}\vec{e}_r, & a < r < b \\[8pt] \dfrac{Q}{4\pi \epsilon_0 r^2}\vec{e}_r, & r > b \end{cases}$$
   - 在介質層內部（$a < r < b$），觀察者測得的電場較真空值折損了 $\frac{1}{\epsilon_r}$ 倍，再次體現**觀察者位於介質內部的屏蔽效應** [▶ 04:06](https://youtu.be/PSgnna-i9Ls?t=246)。

### 1.2 分段積分求總靜電勢 $V_{\mathrm{total}}\left(\vec{r}\right)$

[▶ 03:04](https://youtu.be/PSgnna-i9Ls?t=184) 取無窮遠處靜電勢為零（$V_{\mathrm{total}}\left(\infty\right) = 0$）。由於 $r > b$ 與 $a < r < b$ 的電場表達式不同，做路徑積分 $\Delta V = -\int \vec{E}_{\mathrm{total}}\cdot d\vec{\ell}$ 時**必須分段計算**：

- **球心處（亦即整個等勢金屬球 $r \le a$）之靜電勢**（課本原問）：
  $$V_{\mathrm{total}}\left(\vec{0}\right) = -\int_\infty^b \frac{Q}{4\pi\epsilon_0 r^2}\,dr - \int_b^a \frac{Q}{4\pi\epsilon r^2}\,dr - \int_a^0 0\,dr = \frac{Q}{4\pi}\left(\frac{1}{\epsilon_0 b} + \frac{1}{\epsilon a} - \frac{1}{\epsilon b}\right)$$

> 以下**不是逐字稿內容**，是依上述分段積分補齊講者要求之全空間 $V_{\mathrm{total}}\left(r\right)$ 與束縛電荷核對答案：
> - 全空間總靜電勢：
>   $$V_{\mathrm{total}}\left(r\right) = \begin{cases} \dfrac{Q}{4\pi}\left(\dfrac{1}{\epsilon_0 b} + \dfrac{1}{\epsilon a} - \dfrac{1}{\epsilon b}\right), & r \le a \\[8pt] \dfrac{Q}{4\pi}\left(\dfrac{1}{\epsilon_0 b} + \dfrac{1}{\epsilon r} - \dfrac{1}{\epsilon b}\right), & a \le r \le b \\[8pt] \dfrac{Q}{4\pi\epsilon_0 r}, & r \ge b \end{cases}$$
> - 束縛電荷：$\rho_b = 0$（$a < r < b$），$\sigma_b\left(a\right) = -\frac{\epsilon_0\chi_e Q}{4\pi\epsilon a^2}$，$\sigma_b\left(b\right) = +\frac{\epsilon_0\chi_e Q}{4\pi\epsilon b^2}$，總和 $4\pi a^2 \sigma_b\left(a\right) + 4\pi b^2 \sigma_b\left(b\right) = 0$。

### 1.3 延伸習題佈置

[▶ 04:36](https://youtu.be/PSgnna-i9Ls?t=276)
1. 求出本題空間中**任意一點**的總靜電勢 $V_{\mathrm{total}}\left(\vec{r}\right)$。
2. 求出介質層內部的 $\rho_b$，以及內表面（$r = a$）與外表面（$r = b$）的 $\sigma_b$，並驗證因原介質電中性、電荷守恆，所有束縛電荷總和必為零。
3. **變體題**：將內部實心金屬球改為半徑 $a$ 的**金屬球殼**，分別考慮（a）將自由電荷 $Q$ 置於球心、（b）將 $Q$ 置於金屬球殼表面，求靜電平衡後空間各點的 $\vec{E}_{\mathrm{total}}$。

---

## 2. 例題六：平行板電容器填入最簡單絕緣介質

[▶ 10:32](https://youtu.be/PSgnna-i9Ls?t=632) 對應 Griffiths 4th Ed. **Example 4.6**（p. 190，Fig. 4.23）。

### 2.1 電容直觀類比：「水桶裝水 vs. 電筒裝電」

[▶ 12:09](https://youtu.be/PSgnna-i9Ls?t=729)
- 水桶的裝水量（體積）$=$ 底面積 $\times$ 水高；
- 電容器（「電筒」）的裝電量 $Q =$ 底面積（**電容 $C$**）$\times$ 電高（兩極板間的電壓 $\Delta V > 0$）：
  $$Q = C \Delta V$$

### 2.2 填入介質後電容變為 $C = \epsilon_r C_0$

[▶ 16:21](https://youtu.be/PSgnna-i9Ls?t=981) 考慮極板面積夠大（$\sqrt{A} \gg d$，忽略邊緣效應）的平行板電容器，原本板間為真空、電容為 $C_0$；今於板間填滿介電常數為 $\epsilon_r > 1$ 的最簡單絕緣介質：

1. 維持上下極板上的自由電荷 $+Q, -Q$（$Q_f$）與板距 $d$ 不變。
2. 系統具平面對稱性且介質為最簡單介質，板間內外皆有 $\nabla\times\vec{D} = \vec{0}$，故 $\vec{D}$ 與填入介質前相同（$\left|\vec{D}\right| = \frac{Q}{A}$）。
3. 比較填入前後板間總靜電場：原本 $\vec{E}_{\text{原}} = \frac{\vec{D}}{\epsilon_0}$，現在 $\vec{E}_{\text{現}} = \frac{\vec{D}}{\epsilon} = \frac{1}{\epsilon_r}\vec{E}_{\text{原}}$（方向不變，強度折損 $\frac{1}{\epsilon_r}$）。
4. 故兩極板間電壓亦折損為原來的 $\frac{1}{\epsilon_r}$：
   $$\Delta V_{\text{現}} = \frac{1}{\epsilon_r}\Delta V_{\text{原}}$$
5. 因 $Q = C_0 \Delta V_{\text{原}} = C \Delta V_{\text{現}}$，立刻得：
   $$C = \epsilon_r C_0 > C_0$$

- **課後練習與提醒** [▶ 21:44](https://youtu.be/PSgnna-i9Ls?t=1304)：請學生自行計算此平行板介質內的 $\rho_b$ 與緊貼上下極板兩表面的 $\sigma_b$；並再次提醒閱讀課本相關習題時，若作者遺漏「線性、均勻、各向同性」條件，應自行補上使題意嚴謹。

---

## 3. 介質背景中的靜電學唯一性定理

[▶ 23:51](https://youtu.be/PSgnna-i9Ls?t=1431) 對應 Griffiths 4th Ed. **Problem 4.38**（p. 207）。

### 3.1 定理敘述與三個「給定已知」條件

[▶ 28:57](https://youtu.be/PSgnna-i9Ls?t=1737) 考慮空間中一區域 $\Omega$（其邊界曲面記為 $\partial\Omega$），滿足以下三項**給定已知**條件：
1. 區域 $\Omega$ 內的**自由電荷分布 $\rho_f\left(\vec{r}\right)$** 給定已知（可位於真空中，亦可位於介質內部）；
2. 區域 $\Omega$ 內存在若干塊線性、均勻、各向同性的絕緣介質，各自的**介電常數 $\epsilon_{r,1}, \epsilon_{r,2}, \ldots$** 給定已知（其餘區域為真空，可視為 $\epsilon_r = 1$）；
3. 邊界 $\partial\Omega$ 上每一點的總靜電勢 **$V_{\mathrm{total}}\left(\vec{r}\right)$** 之值給定已知（**Dirichlet 邊界條件**）。

**結論**：在區域 $\Omega$ 內，滿足靜電學方程式與上述邊界條件之總靜電勢定解 $V_{\mathrm{total}}\left(\vec{r}\right)$ **唯一**。

### 3.2 反證法完整證明

[▶ 42:07](https://youtu.be/PSgnna-i9Ls?t=2527)

1. **假設存在兩套定解**：設 $\left(V_1, \vec{E}_1, \vec{D}_1\right)$ 與 $\left(V_2, \vec{E}_2, \vec{D}_2\right)$ 皆滿足同一組 $\rho_f$ 與邊界條件。定義差值場：
   $$V_3 \equiv V_1 - V_2, \qquad \vec{E}_3 \equiv \vec{E}_1 - \vec{E}_2 = -\nabla V_3, \qquad \vec{D}_3 \equiv \vec{D}_1 - \vec{D}_2$$
   其中各組解與差值場在真空中滿足 $\vec{D}_k = \epsilon_0 \vec{E}_k$，在第 $i$ 塊介質中滿足 $\vec{D}_k = \epsilon_0 \epsilon_{r,i} \vec{E}_k$（$k = 1, 2, 3$）。

2. **構造體積分並以兩種方式計算**：考慮體積分
   $$I \equiv \int_\Omega \nabla\cdot\left(V_3 \vec{D}_3\right) d\tau$$
   - **方式一（套用散度定理）** [▶ 46:14](https://youtu.be/PSgnna-i9Ls?t=2774)：
     $$I = \oint_{\partial\Omega} V_3 \vec{D}_3 \cdot d\vec{a} = 0$$
     因為在邊界 $\partial\Omega$ 上處處有 $V_1 = V_2 \implies V_3|_{\partial\Omega} = 0$。
   - **方式二（展開散度乘積法則）** [▶ 47:15](https://youtu.be/PSgnna-i9Ls?t=2835)：
     $$\nabla\cdot\left(V_3 \vec{D}_3\right) = \left(\nabla V_3\right)\cdot\vec{D}_3 + V_3\left(\nabla\cdot\vec{D}_3\right)$$
     其中 $\nabla V_3 = -\vec{E}_3$，且：
     $$\nabla\cdot\vec{D}_3 = \nabla\cdot\vec{D}_1 - \nabla\cdot\vec{D}_2 = \rho_f - \rho_f = 0$$
     故第二項為零！將區域 $\Omega$ 拆為真空與各塊介質積分：
     $$I = -\int_\Omega \vec{D}_3\cdot\vec{E}_3\,d\tau = -\int_{\text{真空}} \epsilon_0 \left|\vec{E}_3\right|^2 d\tau - \sum_i \int_{\text{介質 }i} \epsilon_0 \epsilon_{r,i} \left|\vec{E}_3\right|^2 d\tau \le 0$$
     因 $\epsilon_0 > 0$、$\epsilon_{r,i} > 0$ 且 $\left|\vec{E}_3\right|^2 \ge 0$，整個表達式為**半負定**（$\le 0$）。

3. **夾擠得 $\vec{E}_3 \equiv \vec{0}$ 與 $V_1 = V_2$** [▶ 49:20](https://youtu.be/PSgnna-i9Ls?t=2960)：
   由方式一知 $I = 0$，由方式二知 $I \le 0$，故小於號不可能成立，每一塊區域的被積函數必處處為零：
   $$\vec{E}_3\left(\vec{r}\right) \equiv \vec{0} \implies \vec{E}_1\left(\vec{r}\right) = \vec{E}_2\left(\vec{r}\right) \qquad \left(\forall \vec{r} \in \Omega\right)$$
   因 $-\nabla V_1 = -\nabla V_2$，兩靜電勢至多相差一任意常數 $C$：$V_1\left(\vec{r}\right) = V_2\left(\vec{r}\right) + C$。再代入邊界 $\partial\Omega$ 上 $V_1 = V_2$，得 $C = 0$，即：
   $$V_1\left(\vec{r}\right) = V_2\left(\vec{r}\right) \qquad \left(\forall \vec{r} \in \Omega\right)$$
   定解唯一性證畢。（講者於下一集 [第 61 集](061-example-7-dielectric-sphere-in-uniform-field.md) 開頭重新梳理此證明並提出兩個深入思考題。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 例題五（介質包覆金屬球） | $V\left(\vec{0}\right) = \frac{Q}{4\pi}\left(\frac{1}{\epsilon_0 b} + \frac{1}{\epsilon a} - \frac{1}{\epsilon b}\right)$ | 先求 $\vec{D}$、再求 $\vec{E}$、分段積分求 $V$；球殼內 $\vec{E}$ 折損 $\frac{1}{\epsilon_r}$ |
| 例題六（介質平行板電容） | $C = \epsilon_r C_0$（$Q = C\Delta V$） | 固定 $Q_f$ 時 $\vec{D}$ 不變、$\vec{E}$ 與 $\Delta V$ 均折損為 $\frac{1}{\epsilon_r}$ |
| 介質背景唯一性定理 | $0 = \int_\Omega \nabla\cdot\left(V_3\vec{D}_3\right) d\tau = -\int_\Omega \vec{D}_3\cdot\vec{E}_3\,d\tau \implies V_1 = V_2$ | 三個已知：$\rho_f$、各塊介質 $\epsilon_{r,i}$、邊界 Dirichlet 條件 |
