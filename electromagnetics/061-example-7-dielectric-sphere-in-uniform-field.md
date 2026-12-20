---
course: 電磁學（二）（中興大學物理系）
episode: 61
lecture: 電磁學（二）4-3 例題七
date: 2021-03-19（YouTube 上傳日）
video: https://youtu.be/I5XbWGefS_o
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.2 Example 4.7（pp. 193–194）、Problem 4.24（p. 197）、Problem 4.38（p. 207）
---

# 第 61 集 · 電磁學（二）4-3：唯一性定理補講與例題七（均勻外場中的最簡單介質正圓球）[▶ 影片](https://youtu.be/I5XbWGefS_o)

← 上一集：[060（例題五六和唯一性定理）](060-examples-5-6-and-uniqueness-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[062（有介質存在時的靜電勢能）](062-electrostatic-energy-in-dielectrics.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 61 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:15，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.2（SI 單位制）

---

## 本集概要

1. **介質背景靜電學唯一性定理之補講與兩個思考題**：重新梳理以反證法證明介質存在時 Dirichlet 邊界條件定解唯一性的符號與步驟，並提出兩個延伸思考題：（一）此證明是否僅限於線性均勻各向同性介質？（二）為何不能直接沿用第三章拉普拉斯方程極值原理的簡潔證法？
2. **例題七（均勻外加靜電場中的最簡單介質正圓球）**：對應 Griffiths Example 4.7。先確認球內外皆有 $\rho_{\mathrm{total}} = 0$ 而滿足拉普拉斯方程式，再運用軸對稱球座標分離變數法、遠場條件與球面 $r = R$ 之連接條件（$V$ 連續與 $D_r$ 連續），透過勒讓德多項式線性獨立性解出球內外總靜電勢 $V_{\mathrm{total}}$，並得出球內總靜電場竟為均勻場 $\vec{E}_{\text{內}} = \frac{3}{\epsilon_r + 2}\vec{E}_{\text{外}}$。
3. **思考題與課後習題佈置**：解釋為何球內外 $\rho_{\mathrm{total}} = 0$ 卻仍有 $\vec{E}_b \neq \vec{0}$（來自球面束縛面電荷 $\sigma_b$）；指派 Griffiths Problem 4.24、例題七後續求 $\sigma_b$ 並驗證總束縛電荷為零，以及與 Problem 4.13 呼應之「兩重疊異號均勻帶電無限長圓柱」重疊區電場習題。

---

## 1. 介質背景唯一性定理的補講與思考題

### 1.1 反證法證明脈絡重新梳理

[▶ 00:00](https://youtu.be/I5XbWGefS_o?t=0) 因課間有學生提問，講者重新整理第 60 集證畢之介質背景靜電學唯一性定理（對應 Griffiths Problem 4.38，p. 207）：

1. **假設兩組定解（反證法）**：
   - 第一組定解：靜電勢 $V_1$、靜電場 $\vec{E}_1$、電位移向量場 $\vec{D}_1$；
   - 第二組定解：靜電勢 $V_2$、靜電場 $\vec{E}_2$、電位移向量場 $\vec{D}_2$。
   兩組解對應相同的自由電荷分布 $\rho_f$ 與相同的邊界 Dirichlet 條件。
2. **定義差值場**：
   $$V_3 \equiv V_1 - V_2, \qquad \vec{E}_3 \equiv \vec{E}_1 - \vec{E}_2, \qquad \vec{D}_3 \equiv \vec{D}_1 - \vec{D}_2$$
   目標是先證 $\vec{E}_3 \equiv \vec{0}$（即 $\vec{E}_1 = \vec{E}_2$），再證 $V_1 = V_2$。
3. **本構關係（補上解的角標）** [▶ 01:34](https://youtu.be/I5XbWGefS_o?t=94)：
   對第 $k$ 組解（$k = 1, 2$），在真空區域有 $\vec{D}_k = \epsilon_0 \vec{E}_k$；在第 $i$ 塊最簡單介質中有 $\vec{D}_k = \epsilon_0 \epsilon_{r,i} \vec{E}_k$（講者特別稱讚課間指出漏寫角標 $1, 2$ 的同學）。因此差值場亦滿足相同比例關係：真空中 $\vec{D}_3 = \epsilon_0 \vec{E}_3$，第 $i$ 塊介質中 $\vec{D}_3 = \epsilon_0 \epsilon_{r,i} \vec{E}_3$。
4. **能量型積分推導半正定和為零** [▶ 02:41](https://youtu.be/I5XbWGefS_o?t=161)：
   > 以下**不是逐字稿內容**，是依 Griffiths Problem 4.38 提示與講者黑板結論補全的中間步驟：對 $\nabla \cdot \left(V_3 \vec{D}_3\right) = \left(\nabla V_3\right)\cdot\vec{D}_3 + V_3\left(\nabla\cdot\vec{D}_3\right) = -\vec{E}_3\cdot\vec{D}_3$（因 $\nabla\cdot\vec{D}_3 = \rho_f - \rho_f = 0$）在區域 $\Omega$ 積分並套用散度定理，邊界面上因 $V_3|_{\partial\Omega} = 0$ 使面積分為零。
   
   由此得到若干半正定積分之和等於零：
   $$0 = \int_{\Omega} \vec{D}_3 \cdot \vec{E}_3 \, d\tau = \int_{\text{真空}} \epsilon_0 \left|\vec{E}_3\right|^2 d\tau + \sum_i \int_{\text{介質 } i} \epsilon_0 \epsilon_{r,i} \left|\vec{E}_3\right|^2 d\tau \ge 0$$
   因此每一項必各自為零，故處處 $\vec{E}_3 \equiv \vec{0} \implies \vec{E}_1 = \vec{E}_2$。
5. **由 Dirichlet 邊界條件確定 $V_1 = V_2$** [▶ 03:12](https://youtu.be/I5XbWGefS_o?t=192)：
   因 $-\nabla V_1 = -\nabla V_2$，兩靜電勢至多相差一任意常數 $C$（$V_1 = V_2 + C$）；又因兩者在邊界上滿足相同的 Dirichlet 邊界條件，故 $C = 0$，即 $V_1 = V_2$，定解唯一。

### 1.2 兩個延伸思考題（口頭提問，留待討論課）

1. **思考題一（適用介質範圍）** [▶ 03:43](https://youtu.be/I5XbWGefS_o?t=223)：
   上述唯一性定理的證明過程，是否只適用於「線性、均勻、各向同性」的介質？還是也能推廣適用於非線性、非均勻、或各向異性的介質？
2. **思考題二（較深：為何不沿用第三章的簡潔證法？）** [▶ 04:46](https://youtu.be/I5XbWGefS_o?t=286)：
   回顧第三章真空背景下的泊松方程唯一性證明：令 $V_3 = V_1 - V_2$，則 $\nabla^2 V_3 = 0$ 且邊界上 $V_3 = 0$，直接利用拉普拉斯方程解的**極值原理**（極大值與極小值必出現於邊界）立刻得出 $V_3 \equiv 0$，既快又直觀。為何到了第四章介質背景時，不能照樣套用此法，而必須迂迴構造 $\nabla\cdot\left(V_3 \vec{D}_3\right)$ 的積分來證明？

> 以下**不是逐字稿內容**，是依介質邊界條件推論的參考方向：（一）上述積分證明僅須 $\vec{D}_3 = \overleftrightarrow{\epsilon}\left(\vec{r}\right)\vec{E}_3$ 具線性且 $\overleftrightarrow{\epsilon}\left(\vec{r}\right)$ 為正定張量，故對**線性但非均勻、各向異性**介質仍成立，但對一般非線性介質因 $\vec{D}_1 - \vec{D}_2$ 不再線性正比於 $\vec{E}_1 - \vec{E}_2$ 而失效；（二）在多塊不同介質並存時，交界面上 $\epsilon$ 跳變會出現與未知場量相依的束縛面電荷 $\sigma_b$，使 $\nabla^2 V_3$ 在交界面處出現面狀 $\delta$ 函數而非處處為零，因此不能對整個區域直接套用全域拉普拉斯極值原理。

---

## 2. 例題七：均勻外加靜電場中的最簡單介質正圓球

[▶ 11:50](https://youtu.be/I5XbWGefS_o?t=710) 對應 Griffiths 4th Ed. **Example 4.7**（pp. 193–194，Fig. 4.27）。本例題旨在示範：在某些絕緣介質背景問題中，仍可藉助第三章求解**拉普拉斯方程式**（非泊松方程式）的分離變數法求解。

### 2.1 題目設定與物理圖像

- 一個原本電中性、半徑為 $R$、電容率為常數 $\epsilon$（相對電容率 $\epsilon_r = \frac{\epsilon}{\epsilon_0}$）的線性、均勻、各向同性絕緣介質正圓球。
- 將其置於原本充滿全三維空間的均勻外加靜電場 $\vec{E}_{\text{外}}$ 中。選取直角座標系使 $+z$ 軸沿 $\vec{E}_{\text{外}}$ 方向、原點位於球心，則：
  $$\vec{E}_{\text{外}} = E_0 \vec{e}_z \qquad \left(E_0 > 0\right)$$
- **所求**：重新達到靜電平衡後，空間各點的總靜電場 $\vec{E}_{\mathrm{total}}\left(\vec{r}\right)$（求得 $\vec{E}_{\mathrm{total}}$ 後，減去 $\vec{E}_{\text{外}}$ 即得 $\vec{E}_b$）。
- 此問題與第三章「均勻外電場中的實心導體球／導體球殼」似曾相識，但此時球體改為最簡單絕緣介質。

### 2.2 荷源檢討：為何球內外皆滿足拉普拉斯方程式？

[▶ 13:51](https://youtu.be/I5XbWGefS_o?t=831)

1. **自由電荷 $\rho_f$**：產生全空間均勻外場 $\vec{E}_{\text{外}}$ 的自由電荷位於 $z \to -\infty$ 與 $z \to +\infty$ 處（雖不切實際但為標準理想化模型），故有限空間中處處 $\rho_f = 0$。
2. **球外部（$r > R$，真空）**：真空中 $\chi_e = 0 \implies \vec{P} = \vec{0} \implies \rho_b = 0$，因此 $\rho_{\mathrm{total}} = \rho_f + \rho_b = 0$，故 $V_{\text{外}}$ 滿足拉普拉斯方程式 $\nabla^2 V_{\text{外}} = 0$。
3. **球內部（$r < R$，最簡單介質）**：在線性、均勻、各向同性介質內部，體束縛電荷密度與體自由電荷密度成正比：
   $$\rho_b = -\frac{\chi_e}{1 + \chi_e}\rho_f = -\frac{\epsilon_r - 1}{\epsilon_r}\rho_f$$
   因球內處處 $\rho_f = 0$，故必有 $\rho_b = 0$，進而 $\rho_{\mathrm{total}} = 0$，故 $V_{\text{內}}$ 亦滿足拉普拉斯方程式 $\nabla^2 V_{\text{內}} = 0$。

> [▶ 18:29](https://youtu.be/I5XbWGefS_o?t=1109) **方法提醒**：分離變數法一般**無法**用來求解非齊次的泊松方程式 $\nabla^2 V = -\frac{\rho}{\epsilon_0}$（須看右側 $\rho\left(\vec{r}\right)$ 是否配合，一般泊松方程須在物理數學（二）中以格林函數法等方法處理）。正因球內外皆滿足齊次的拉普拉斯方程式，第三章的分離變數法才得以派上用場。

### 2.3 球座標分離變數一般解與漸近／正規條件

[▶ 23:25](https://youtu.be/I5XbWGefS_o?t=1405) 採以球心為原點的三維球座標 $\left(r, \theta, \phi\right)$。由於系統繞 $z$ 軸具**軸對稱性**，靜電勢與方位角 $\phi$ 無關，僅為 $V\left(r, \theta\right)$：

1. **球外部（$r > R$）**：
   拉普拉斯方程軸對稱一般解為：
   $$V_{\text{外}}\left(r, \theta\right) = \sum_{\ell=0}^\infty \left(A_\ell' r^\ell + \frac{B_\ell'}{r^{\ell+1}}\right) P_\ell\left(\cos\theta\right)$$
   - **遠場條件（$r \to \infty$）** [▶ 24:25](https://youtu.be/I5XbWGefS_o?t=1465)：
     在極遠處看，半徑 $R$ 的極化介質球近似一點，其束縛電荷產生的 $\vec{E}_b$ 隨距離衰減至零，總靜電場趨近於外加均勻場 $\vec{E}_{\text{外}} = E_0 \vec{e}_z$。
     因此當 $r \to \infty$ 時，靜電勢須滿足 $-\nabla V_{\text{外}} \to E_0 \vec{e}_z$，即：
     $$V_{\text{外}}\left(r, \theta\right) \xrightarrow{r\to\infty} -E_0 z = -E_0 r \cos\theta = -E_0 r P_1\left(\cos\theta\right)$$
     故與一般有限源問題不同，$A_1'$ **必須存活**（$A_1' = -E_0$），其餘 $A_0' = A_2' = A_3' = \cdots = 0$：
     $$V_{\text{外}}\left(r, \theta\right) = -E_0 r \cos\theta + \sum_{\ell=0}^\infty \frac{B_\ell'}{r^{\ell+1}} P_\ell\left(\cos\theta\right)$$

2. **球內部（$r < R$）** [▶ 26:00](https://youtu.be/I5XbWGefS_o?t=1560)：
   球心 $r = 0$ 處靜電勢不可發散，故所有 $r^{-\left(\ell+1\right)}$ 項係數皆為零，僅留 $r^\ell$ 項：
   $$V_{\text{內}}\left(r, \theta\right) = \sum_{\ell=0}^\infty A_\ell r^\ell P_\ell\left(\cos\theta\right)$$

### 2.4 球面 $r = R$ 上的連接條件與係數求解

[▶ 28:42](https://youtu.be/I5XbWGefS_o?t=1722) 在球面 $r = R$ 上沒有自由面電荷（$\sigma_f = 0$），套用兩條靜電勢連接條件：

1. **條件（一）：靜電勢本身連續**（$V_{\text{內}}\left(R, \theta\right) = V_{\text{外}}\left(R, \theta\right)$）：
   $$\sum_{\ell=0}^\infty A_\ell R^\ell P_\ell\left(\cos\theta\right) = -E_0 R P_1\left(\cos\theta\right) + \sum_{\ell=0}^\infty \frac{B_\ell'}{R^{\ell+1}} P_\ell\left(\cos\theta\right) \tag{1}$$

2. **條件（二）：$\vec{D}$ 的法向（徑向）分量連續**（因 $\sigma_f = 0$）：
   $$D_{\text{外}, r}\left(R, \theta\right) = D_{\text{內}, r}\left(R, \theta\right) \implies \epsilon_0 E_{\text{外}, r}\left(R, \theta\right) = \epsilon E_{\text{內}, r}\left(R, \theta\right)$$
   代入 $E_r = -\frac{\partial V}{\partial r}$ 與 $\epsilon_r = \frac{\epsilon}{\epsilon_0}$，得：
   $$\left.\frac{\partial V_{\text{外}}}{\partial r}\right|_{r=R} = \epsilon_r \left.\frac{\partial V_{\text{內}}}{\partial r}\right|_{r=R}$$
   將展開式對 $r$ 偏微分並令 $r = R$：
   $$-E_0 P_1\left(\cos\theta\right) - \sum_{\ell=0}^\infty \frac{\left(\ell + 1\right) B_\ell'}{R^{\ell+2}} P_\ell\left(\cos\theta\right) = \epsilon_r \sum_{\ell=0}^\infty \ell A_\ell R^{\ell-1} P_\ell\left(\cos\theta\right) \tag{2}$$

3. **利用勒讓德多項式的線性獨立性比較係數** [▶ 30:47](https://youtu.be/I5XbWGefS_o?t=1847)：
   勒讓德多項式 $\left\{P_0\left(\cos\theta\right), P_1\left(\cos\theta\right), P_2\left(\cos\theta\right), \ldots\right\}$ 不僅兩兩正交，更是**線性獨立**函數組（此處只需用到線性獨立性即足以逐項比較係數）：
   - **對所有 $\ell \neq 1$**：
     $$\begin{cases} A_\ell R^\ell = \dfrac{B_\ell'}{R^{\ell+1}} \\ \epsilon_r \ell A_\ell R^{\ell-1} = -\dfrac{\left(\ell + 1\right) B_\ell'}{R^{\ell+2}} \end{cases}$$
     > 以下**不是逐字稿內容**，是依講者留作練習的代數推導補齊：將第一式 $B_\ell' = A_\ell R^{2\ell+1}$ 代入第二式得 $\left[\epsilon_r \ell + \left(\ell + 1\right)\right] A_\ell R^{\ell-1} = 0$。因 $\epsilon_r > 0$ 且 $\ell \ge 0$，括號必恆正，故唯一解為：
     $$A_\ell = 0, \qquad B_\ell' = 0 \qquad \left(\forall \ell \neq 1\right)$$
   - **對 $\ell = 1$**：
     $$\begin{cases} A_1 R = -E_0 R + \dfrac{B_1'}{R^2} \\ \epsilon_r A_1 = -E_0 - \dfrac{2 B_1'}{R^3} \end{cases}$$
     > 以下**不是逐字稿內容**，是補齊上述二元一次方程組之求解步驟：第一式兩邊同乘 $\frac{2}{R}$ 得 $2 A_1 = -2 E_0 + \frac{2 B_1'}{R^3}$，與第二式相加消去 $B_1'$ 得 $\left(\epsilon_r + 2\right) A_1 = -3 E_0$，代回第一式求 $B_1'$：
     $$A_1 = -\frac{3}{\epsilon_r + 2} E_0, \qquad B_1' = \frac{\epsilon_r - 1}{\epsilon_r + 2} R^3 E_0$$

### 2.5 最終解與球內均勻電場

[▶ 40:09](https://youtu.be/I5XbWGefS_o?t=2409) 將唯一存活的 $\ell = 1$ 係數代回，得球內外之總靜電勢（講者於 [▶ 42:16](https://youtu.be/I5XbWGefS_o?t=2536) 特別核對並確認 $V_{\text{外}}$ 第二項為正號）：

$$V_{\text{內}}\left(r, \theta\right) = -\frac{3}{\epsilon_r + 2} E_0 r \cos\theta = -\frac{3}{\epsilon_r + 2} E_0 z \qquad \left(r \le R\right)$$

$$V_{\text{外}}\left(r, \theta\right) = -E_0 r \cos\theta + \frac{\epsilon_r - 1}{\epsilon_r + 2} \frac{R^3 E_0}{r^2} \cos\theta \qquad \left(r \ge R\right)$$

對 $V_{\text{內}}$ 直接於直角座標系取負梯度，即得介質球內部的總靜電場 [▶ 42:16](https://youtu.be/I5XbWGefS_o?t=2536)：

$$\vec{E}_{\text{內}} = -\nabla V_{\text{內}} = \frac{3}{\epsilon_r + 2} E_0 \vec{e}_z = \frac{3}{\epsilon_r + 2} \vec{E}_{\text{外}}$$

- **驚人結果**：球內部的總靜電場竟是一個**常向量場（均勻靜電場）**！其方向與外加電場 $\vec{E}_{\text{外}}$ 完全相同，強度因極化屏蔽效應縮減為原來的 $\frac{3}{\epsilon_r + 2}$ 倍（因 $\epsilon_r > 1$，故 $0 < \frac{3}{\epsilon_r + 2} < 1$）。
- （檢驗：當 $\epsilon_r \to 1$ 退化為真空時，$\vec{E}_{\text{內}} = \vec{E}_{\text{外}}$；當 $\epsilon_r \to \infty$ 趨近導體極限時，$\vec{E}_{\text{內}} \to \vec{0}$。）

---

## 3. 課堂思考題與延伸習題

### 3.1 思考題：球內外處處 $\rho_{\mathrm{total}} = 0$，為何會有 $\vec{E}_b \neq \vec{0}$？

[▶ 46:35](https://youtu.be/I5XbWGefS_o?t=2795) 講者反問全班：既然例題七在空間各點皆滿足 $\rho_f = 0$、$\rho_b = 0$、$\rho_{\mathrm{total}} = 0$，那為何重新達到靜電平衡後的總電場 $\vec{E}_{\mathrm{total}}$ 與原本的 $\vec{E}_{\text{外}}$ 不同（代表存在非零的 $\vec{E}_b$）？

- **解答**（由學生作答、講者確認）：$\rho_b = 0$ 僅代表**體**束縛電荷密度為零；在介質球表面 $r = R$ 上，存在非零的**束縛面電荷密度 $\sigma_b$**！正是這層球面上的束縛面電荷產生了 $\vec{E}_b$。

### 3.2 課後習題彙整

1. **Griffiths Problem 4.24** [▶ 43:56](https://youtu.be/I5XbWGefS_o?t=2636)（p. 197）：一個原本電中性的實心金屬球，外包一層同樣原本電中性且為線性、均勻、各向同性的絕緣介質球殼，置於原本均勻的外加靜電場 $\vec{E}_{\text{外}}$ 中，求重新達靜電平衡後空間各點的總靜電場。
2. **例題七後續練習** [▶ 48:42](https://youtu.be/I5XbWGefS_o?t=2922)：
   - 承例題七結果，求出球面 $r = R$ 上的束縛面電荷密度 $\sigma_b\left(\theta\right)$；
   - 依電荷守恆（原為電中性，極化後仍必為電中性），積分驗證球面上束縛面電荷的總和為零：$\oint_{r=R} \sigma_b \, da = 0$。
   > 以下**不是逐字稿內容**，是依例題七結果補充的檢驗答案：球內極化強度為均勻場 $\vec{P} = \epsilon_0 \chi_e \vec{E}_{\text{內}} = 3\epsilon_0 \frac{\epsilon_r - 1}{\epsilon_r + 2} E_0 \vec{e}_z$，故球面 $r = R$ 上 $\sigma_b\left(\theta\right) = \vec{P}\cdot\vec{e}_r = 3\epsilon_0 \frac{\epsilon_r - 1}{\epsilon_r + 2} E_0 \cos\theta$，積分 $\int_0^\pi \cos\theta \cdot 2\pi R^2 \sin\theta \, d\theta = 0$。
3. **額外補充習題（呼應 Griffiths Problem 4.13）** [▶ 49:13](https://youtu.be/I5XbWGefS_o?t=2953)：
   考慮兩根完全相同、橫截面半徑皆為 $a$ 的無限長實心圓柱，其軸線互相平行且軸距小於 $2a$（使兩圓柱有所重疊）。上方圓柱非重疊區域均勻布滿正電荷（體密度 $+\rho > 0$），下方圓柱非重疊區域均勻布滿負電荷（體密度 $-\rho < 0$；重疊區域為電中性）。試計算**兩圓柱重疊區域**內各點的靜電場（提示：與上週做過之均勻帶電重疊球習題方法相通）。

---

## 本集重點小結

| 主題 | 核心結論 / 公式 | 關鍵要點 |
| :--- | :--- | :--- |
| 介質唯一性定理 | $0 = \int_\Omega \vec{D}_3 \cdot \vec{E}_3 \, d\tau \implies \vec{E}_3 \equiv \vec{0} \implies V_1 = V_2$ | 思考：對非均勻／各向異性／非線性是否適用？為何不能直接套用第三章極值原理？ |
| 例題七之拉普拉斯條件 | 球外真空與球內最簡單介質皆有 $\rho_f = 0 \implies \rho_b = 0 \implies \nabla^2 V = 0$ | 分離變數法一般僅解拉普拉斯方程，不解一般泊松方程 |
| 球面連接條件（$\sigma_f = 0$） | $V_{\text{內}} = V_{\text{外}}$ 且 $\left.\frac{\partial V_{\text{外}}}{\partial r}\right|_{R} = \epsilon_r \left.\frac{\partial V_{\text{內}}}{\partial r}\right|_{R}$ | 靠 $\left\{P_\ell\left(\cos\theta\right)\right\}$ 線性獨立性得僅 $\ell = 1$ 存活 |
| 介質球內外靜電勢與場 | $V_{\text{內}} = -\frac{3}{\epsilon_r + 2} E_0 z$，$\vec{E}_{\text{內}} = \frac{3}{\epsilon_r + 2} \vec{E}_{\text{外}}$ | 球內總電場為均勻場；$\vec{E}_b$ 源自球面束縛面電荷 $\sigma_b$ |
