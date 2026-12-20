---
course: 電磁學（二）（中興大學物理系）
episode: 59
lecture: 電磁學（二）4-1 界面上的連接條件和例題四
date: 2021-03-19（YouTube 上傳日）
video: https://youtu.be/LHG_rxhlDlQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3.3–§4.4.2（pp. 183–192）
---

# 第 59 集 · 電磁學（二）4-1：界面上的連接條件、總場線性拆解與例題四（介質屏蔽效應）[▶ 影片](https://youtu.be/LHG_rxhlDlQ)

← 上一集：[058（最簡單的介質之性質）](058-simplest-dielectric-properties.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[060（例題五六和唯一性定理）](060-examples-5-6-and-uniqueness-theorem.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 59 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（55:38，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3–4.4（SI 單位制）

---

## 本集概要

1. **介質交界面的連接條件（完整整理與靜電勢表述）**：回顧 $\vec{D}$ 的法向不連續條件與 $\vec{E}$ 的切向連續條件，強調即便兩側皆為「最簡單的介質」（線性、均勻、各向同性），$\vec{D}_\parallel$ 一般仍不連續；進一步將連接條件改寫為靜電勢 $V$ 的三個條件（$V$ 本身連續、切向偏導連續、線性均勻各向同性時的法向偏導條件）。
2. **總場與線性拆解（「老天爺的觀點」vs.「人類的觀點」）**：釐清邊界條件與本構關係中的 $\vec{E}$、$V$ 皆為總場 $\vec{E}_{\mathrm{total}}$、$V_{\mathrm{total}}$；說明 $\rho_{\mathrm{total}} = \rho_f + \rho_b$、$\vec{E}_{\mathrm{total}} = \vec{E}_{\text{外}} + \vec{E}_b$、$V_{\mathrm{total}} = V_{\text{外}} + V_b$ 之線性拆解是理論分析工具，實驗儀器量測到的則是 $\vec{E}_{\mathrm{total}}$。
3. **最簡單介質內部的成比例關係總整理與思考題**：列表總結介質內部 $\vec{D} : \epsilon_0\vec{E} : \vec{P}$ 與 $\rho_f : \rho_{\mathrm{total}} : \rho_b$ 的比例，並拋出「交界面上的面電荷密度是否仍成比例？」之思考題。
4. **例題四（無窮大最簡單介質中的點電荷與屏蔽效應）**：採「先求 $\vec{D}$、再求 $\vec{E}$」策略得出 $\vec{E}\left(\vec{r}\right) = \frac{1}{\epsilon_r}\frac{q}{4\pi\epsilon_0 r^2}\vec{e}_r$，深入闡釋介質內部的部分屏蔽效應，並與大塊導體內的完全屏蔽及第二章導體屏蔽效應做對比。
5. **例題五（題設與解題策略）**：預告「帶電金屬球外包覆一層最簡單絕緣介質殼層」求空間各處 $V_{\mathrm{total}}\left(\vec{r}\right)$ 的問題設定與求解路線（詳細計算待第 60 集接續）。

---

## 1. 介質交界面的連接條件

### 1.1 幾何設定與單側極限記號

[▶ 00:00](https://youtu.be/LHG_rxhlDlQ?t=0) 考慮兩個介質（記為介質 $1$ 與介質 $2$）的交界面（interface），此交界面一般**不一定**是平面。取交界面上任一關心的點 $W$（講者刻意不用符號 $P$，以免與極化強度向量 $\vec{P}$ 混淆），並作一通過 $W$ 且與交界面**相切的平面**。

[▶ 01:32](https://youtu.be/LHG_rxhlDlQ?t=92) 記號 $1W$ 與 $2W$ 分別代表從介質 $1$ 內部逼近 $W$ 點、以及從介質 $2$ 內部逼近 $W$ 點的單側極限（類比微積分中一維函數 $f\left(x\right)$ 在 $x \to x_0^\pm$ 的左右極限）。法向量 $\vec{n}$ 選為由介質 $2$ 指向介質 $1$。

### 1.2 場量的連接條件（$\vec{D}_\perp$ 與 $\vec{E}_\parallel$）

1. **電位移向量場的垂直（法向）分量** [▶ 00:30](https://youtu.be/LHG_rxhlDlQ?t=30)：
   將積分形式的高斯定律 $\oint_{\partial\Omega} \vec{D}\cdot d\vec{a} = Q_f$ 巧妙套用於跨越交界面、包含 $W$ 點的極扁高斯柱盒，得到：
   $$D_{1\perp}\left(W\right) - D_{2\perp}\left(W\right) = \sigma_f\left(W\right)$$
   - 一般而言，$\vec{D}$ 的垂直分量在交界面上**不連續**，其躍變量等於該處的**自由面電荷密度** $\sigma_f\left(W\right)$。
   - [▶ 02:35](https://youtu.be/LHG_rxhlDlQ?t=155) 若改把靜電場的高斯定律 $\oint_{\partial\Omega} \vec{E}\cdot d\vec{a} = \frac{Q_{\mathrm{total}}}{\epsilon_0}$ 套用於同一柱盒，亦會得到：
     $$E_{1\perp}\left(W\right) - E_{2\perp}\left(W\right) = \frac{\sigma_{\mathrm{total}}\left(W\right)}{\epsilon_0}$$
     此式雖完全正確，但實務上**不實用**，因為 $\sigma_{\mathrm{total}} = \sigma_f + \sigma_b$ 含有事先未知、實驗者無法直接擺弄的束縛面電荷密度 $\sigma_b$，因此一般邊界條件改寫 $\vec{D}_\perp$ 而不寫 $E_\perp$。

2. **靜電場的平行（切向）分量** [▶ 03:36](https://youtu.be/LHG_rxhlDlQ?t=216)：
   由於靜電場旋度處處為零（$\nabla \times \vec{E} = \vec{0}$），其積分形式為任意封閉迴路 $\oint \vec{E}\cdot d\vec{\ell} = 0$。套用於跨越交界面、包含 $W$ 點的極窄長方形迴路，得到：
   $$\vec{E}_{1\parallel}\left(W\right) = \vec{E}_{2\parallel}\left(W\right)$$
   即靜電場的平行分量在交界面上**永遠連續**。

3. **切記：$\vec{D}$ 的平行分量一般不連續** [▶ 04:07](https://youtu.be/LHG_rxhlDlQ?t=247)：
   由定義式 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P} \implies \vec{E} = \frac{\vec{D} - \vec{P}}{\epsilon_0}$ 代入 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$，改寫可得：
   $$\vec{D}_{1\parallel}\left(W\right) - \vec{D}_{2\parallel}\left(W\right) = \vec{P}_{1\parallel}\left(W\right) - \vec{P}_{2\parallel}\left(W\right)$$
   - 一般情況下 $\nabla \times \vec{D} = \nabla \times \vec{P}$ 不一定為零，故 $\oint \vec{D}\cdot d\vec{\ell}$ 不一定為零，因此 $\vec{D}_\parallel$ 一般**不連續**。
   - [▶ 05:38](https://youtu.be/LHG_rxhlDlQ?t=338) **重要提醒**：即便介質 $1$ 與介質 $2$ **皆為最簡單的介質**（線性、均勻、各向同性），在兩介質內部分別滿足 $\vec{D}_1 = \epsilon_1 \vec{E}_1$、$\vec{D}_2 = \epsilon_2 \vec{E}_2$，將此代入 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ 僅得到：
     $$\frac{\vec{D}_{1\parallel}\left(W\right)}{\epsilon_1} = \frac{\vec{D}_{2\parallel}\left(W\right)}{\epsilon_2}$$
     當 $\epsilon_1 \neq \epsilon_2$ 時，$\vec{D}_\parallel$ **依然不連續**！

### 1.3 以靜電勢 $V$ 表述連接條件

[▶ 07:13](https://youtu.be/LHG_rxhlDlQ?t=433) 在 $W$ 點選取局部直角座標系：使 $+z$ 軸垂直於切平面、方向由介質 $2$ 指向介質 $1$，則該切平面即與 $xy$ 平面平行（切向分量對應 $x$、$y$ 方向，法向分量對應 $z$ 方向）。以靜電勢 $V$ 表述之連接條件共包含三條：

1. **第零條（最基本條件）：靜電勢本身處處連續** [▶ 10:23](https://youtu.be/LHG_rxhlDlQ?t=623)：
   $$V_1\left(W\right) = V_2\left(W\right)$$
   **物理理由**：靜電場 $\vec{E} = -\nabla V$ 是可量測的物理量，實驗上從未測得發散的靜電場強度；若 $V\left(\vec{r}\right)$ 在某點不連續，取負梯度將在該點發散，故 $V\left(\vec{r}\right)$ 必處處連續，在交界面各點上亦然。

2. **切向偏導連續（任何介質永遠成立）** [▶ 07:13](https://youtu.be/LHG_rxhlDlQ?t=433)：
   因靜電場在任何情況下皆滿足 $\nabla \times \vec{E} = \vec{0}$，必可寫成 $\vec{E} = -\nabla V$，故 $\vec{E}_{1\parallel}\left(W\right) = \vec{E}_{2\parallel}\left(W\right)$ 永遠可改寫為：
   $$\left.\frac{\partial V_1}{\partial x}\right|_W = \left.\frac{\partial V_2}{\partial x}\right|_W, \qquad \left.\frac{\partial V_1}{\partial y}\right|_W = \left.\frac{\partial V_2}{\partial y}\right|_W$$

3. **法向偏導條件（僅當兩側皆為最簡單介質時適用）** [▶ 08:46](https://youtu.be/LHG_rxhlDlQ?t=526)：
   - 一般而言 $\nabla \times \vec{D} \neq \vec{0}$，$\vec{D}$ 不能寫成某純量場的負梯度，因此 $D_{1\perp} - D_{2\perp} = \sigma_f$ 無法直接改寫成 $V$ 的偏導式。
   - 當介質 $1$、$2$ **皆為線性、均勻、各向同性**時，各介質內部有 $\nabla \times \vec{D} = \nabla \times \vec{P} = \vec{0}$，且 $\vec{D}_1 = \epsilon_1 \vec{E}_1 = -\epsilon_1 \nabla V_1$、$\vec{D}_2 = \epsilon_2 \vec{E}_2 = -\epsilon_2 \nabla V_2$，代入法向條件即得：
     $$-\epsilon_1 \left.\frac{\partial V_1}{\partial z}\right|_W + \epsilon_2 \left.\frac{\partial V_2}{\partial z}\right|_W = \sigma_f\left(W\right) \quad \Longleftrightarrow \quad \epsilon_1 \left.\frac{\partial V_1}{\partial z}\right|_W - \epsilon_2 \left.\frac{\partial V_2}{\partial z}\right|_W = -\sigma_f\left(W\right)$$

> 對應 Griffiths §4.4.2 Eqs. (4.40)–(4.42)（p. 192）。

---

## 2. 總場與線性拆解：老天爺的觀點 vs. 人類的觀點

[▶ 13:48](https://youtu.be/LHG_rxhlDlQ?t=828) 講者特別補充一項極關鍵的概念：前述所有連接條件中的 $\vec{E}$ 與 $V$，全都是**總靜電場** $\vec{E}_{\mathrm{total}}$ 與**總靜電勢** $V_{\mathrm{total}}$。

| 觀點 | 電荷密度 | 靜電場 | 靜電勢 |
| :--- | :---: | :---: | :---: |
| **老天爺的觀點**（自然界本質） | $\rho_{\mathrm{total}}$ | $\vec{E}_{\mathrm{total}}$（$\nabla\times\vec{E}_{\mathrm{total}} = \vec{0}$） | $V_{\mathrm{total}}$（$\vec{E}_{\mathrm{total}} = -\nabla V_{\mathrm{total}}$） |
| **人類的觀點**（線性拆解分析） | $\rho_{\mathrm{total}} = \rho_f + \rho_b$ | $\vec{E}_{\mathrm{total}} = \vec{E}_{\text{外}} + \vec{E}_b$ | $V_{\mathrm{total}} = V_{\text{外}} + V_b$ |

- **為何可以拆解** [▶ 15:59](https://youtu.be/LHG_rxhlDlQ?t=959)：靜電學（乃至整個電磁學）理論是**線性**的——從右往左看是「線性疊加」，從左往右看則是「線性拆解」。自由電荷 $\rho_f$（實驗者可控）產生外加靜電場 $\vec{E}_{\text{外}} = -\nabla V_{\text{外}}$（$\nabla \times \vec{E}_{\text{外}} = \vec{0}$）；被極化出的束縛電荷 $\rho_b$ 亦產生靜電場 $\vec{E}_b = -\nabla V_b$（$\nabla \times \vec{E}_b = \vec{0}$）；兩者之和構成總場與總勢：
  $$\vec{E}_{\mathrm{total}} = \vec{E}_{\text{外}} + \vec{E}_b, \qquad V_{\mathrm{total}} = V_{\text{外}} + V_b$$
- **實驗與理論的區分** [▶ 19:41](https://youtu.be/LHG_rxhlDlQ?t=1181)：實驗儀器去量測空間靜電場時，無法區分「只測束縛電荷」或「只測自由電荷」，儀器直接量到的是 $\vec{E}_{\mathrm{total}}$；上述線性拆解是理論分析者在紙上或腦中進行的步驟。
- **閱讀課本例題與習題的警覺** [▶ 20:41](https://youtu.be/LHG_rxhlDlQ?t=1241)：
  - 讀題時必須自行辨別作者要算的是 $\vec{E}_{\mathrm{total}}$ 還是 $\vec{E}_b$。
  - 例如上週討論的 **Griffiths Example 4.4** 要求的是 $\vec{E}_{\mathrm{total}}$；而 **Problem 4.13** 要求的則是 $\vec{E}_b$。
- **本構關係中的 $\vec{E}$ 亦必為 $\vec{E}_{\mathrm{total}}$** [▶ 30:08](https://youtu.be/LHG_rxhlDlQ?t=1808)：
  - 定義式 $\vec{D} \equiv \epsilon_0 \vec{E} + \vec{P}$ 中的 $\vec{E}$ 是 $\vec{E}_{\mathrm{total}}$；
  - 極化關係 $\vec{P} = \epsilon_0 \chi_e \vec{E}$（包含非線性情況下 $\chi_e\left(\vec{E}\right)$ 所依賴的場）中的 $\vec{E}$ 也全部都是 $\vec{E}_{\mathrm{total}}$。
- **課後討論課作業預告** [▶ 31:10](https://youtu.be/LHG_rxhlDlQ?t=1870)：Griffiths 第四章 **Problem 4.33**（立方體凍結極化求束縛電荷）與 **Problem 4.36**（介質交界面電場線折射關係 $\frac{\tan\theta_2}{\tan\theta_1} = \frac{\epsilon_2}{\epsilon_1}$），將於下週一討論課討論。

---

## 3. 最簡單介質內部的成比例關係總整理

[▶ 22:58](https://youtu.be/LHG_rxhlDlQ?t=1378) 在「線性、均勻、各向同性」的絕緣介質**內部**，電極化率 $\chi_e > 0$ 為無量綱實常數，各物理量滿足下列成比例關係：

1. **向量場量（同方向且正平行，絕無反平行）** [▶ 25:20](https://youtu.be/LHG_rxhlDlQ?t=1520)：
   刻意將靜電場寫成 $\epsilon_0 \vec{E}$，使三者量綱完全相同，比例係數全為無量綱常數：
   $$\vec{D} : \epsilon_0 \vec{E} : \vec{P} = \left(1 + \chi_e\right) : 1 : \chi_e = \epsilon_r : 1 : \left(\epsilon_r - 1\right)$$

2. **體電荷密度（兩邊取散度）** [▶ 26:20](https://youtu.be/LHG_rxhlDlQ?t=1580)：
   由 $\nabla\cdot\vec{D} = \rho_f$、$\nabla\cdot\left(\epsilon_0\vec{E}\right) = \rho_{\mathrm{total}}$、$\nabla\cdot\vec{P} = -\rho_b$（注意此處多出一個負號！），得：
   $$\rho_f : \rho_{\mathrm{total}} : \rho_b = \left(1 + \chi_e\right) : 1 : \left(-\chi_e\right)$$
   - 因 $\chi_e > 0$，束縛體電荷密度 $\rho_b$ 一般與自由體電荷密度 $\rho_f$ **符號相反**。
   - **特例** [▶ 26:53](https://youtu.be/LHG_rxhlDlQ?t=1613)：在介質內部任何 $\rho_f = 0$ 的點上，必然連帶導致 $\rho_b = 0$ 與 $\rho_{\mathrm{total}} = 0$（比例呈現 $0 : 0 : 0$）。

3. **思考題（留待學生思考）** [▶ 27:23](https://youtu.be/LHG_rxhlDlQ?t=1643)：
   上述比例關係講者刻意限定在介質**內部**。請問在**交界面**上，面電荷密度 $\sigma_f$、$\sigma_{\mathrm{total}}$、$\sigma_b$ 是否也具有類似的成比例關係？

> 以下**不是逐字稿內容**，是依 Griffiths §4.4.2 註腳 13（p. 192）推論的：交界面上 $\chi_e$ 發生跳變（不再均勻），因此 $\sigma_b$ 與 $\sigma_f$ **一般不成比例**；即使界面上 $\sigma_f = 0$，只要兩側 $\vec{P}\cdot\vec{n}$ 不同，界面上仍可存在非零的 $\sigma_b$（例如例題五的外表面 $r = b$）。

---

## 4. 例題四：無窮大最簡單介質中的點電荷與屏蔽效應

[▶ 35:02](https://youtu.be/LHG_rxhlDlQ?t=2102) 對應 Griffiths §4.4.1 Eq. (4.36)（p. 189）。

### 4.1 題目設定

考慮一塊「很大」的線性、均勻、各向同性絕緣介質（電容率 $\epsilon = \epsilon_0 \epsilon_r$，「很大」為修辭說法，意即邊界在極遠處可不予考慮）。在介質內部某點擺放一個自由點電荷 $q > 0$（$q_f$，$q < 0$ 情況完全類似），求介質內部各點的總靜電場 $\vec{E}\left(\vec{r}\right)$（即 $\vec{E}_{\mathrm{total}}$）。

### 4.2 求解步驟：「先求 $\vec{D}$，再求 $\vec{E}$」

[▶ 38:10](https://youtu.be/LHG_rxhlDlQ?t=2290) 將三維球座標系的原點置於點電荷 $q$ 所在位置：

1. **判定策略可行性**：因空間充滿最簡單的介質，處處滿足 $\nabla \times \vec{D} = \vec{0}$ 且 $\nabla \cdot \vec{D} = \rho_f$，故 $\vec{D}$ 完全由 $\rho_f$ 決定，可用與真空高斯定律相同的對稱性技巧直接求 $\vec{D}$。
2. **求電位移向量場 $\vec{D}$**：取半徑為 $r$ 的同心高斯球面，由球對稱性與 $\oint_{\partial\Omega} \vec{D}\cdot d\vec{a} = q$ 得：
   $$D\left(r\right) \cdot 4\pi r^2 = q \implies \vec{D}\left(\vec{r}\right) = \frac{q}{4\pi r^2} \vec{e}_r$$
3. **求總靜電場 $\vec{E}$**：利用本構關係 $\vec{D} = \epsilon \vec{E}$（$\epsilon = \epsilon_0 \epsilon_r > \epsilon_0 > 0$ 為純常數），直接除以 $\epsilon$：
   $$\vec{E}\left(\vec{r}\right) = \frac{q}{4\pi \epsilon r^2} \vec{e}_r = \frac{1}{\epsilon_r} \left(\frac{q}{4\pi \epsilon_0 r^2} \vec{e}_r\right) = \frac{q / \epsilon_r}{4\pi \epsilon_0 r^2} \vec{e}_r$$

### 4.3 物理解讀：介質內部的屏蔽效應

[▶ 40:16](https://youtu.be/LHG_rxhlDlQ?t=2416)

- **方向不變、強度折損**：與真空中的點電荷靜電場相比，
  - **方向完全不變**（維持徑向向外 $\vec{e}_r$），原因在於介質是**各向同性**的；
  - **強度折損為原來的 $\frac{1}{\epsilon_r}$ 倍**（因一般物質的介電常數 $\epsilon_r = 1 + \chi_e > 1$，故 $0 < \frac{1}{\epsilon_r} < 1$）。
- **物理來源（束縛電荷的部分抵消）** [▶ 42:20](https://youtu.be/LHG_rxhlDlQ?t=2540)：
  - 自由點電荷 $q$ 擺入後，其外加電場 $\vec{E}_{\text{外}}$ 將周圍介質極化；
  - 由於介質其他位置處處 $\rho_f = 0$，依成比例關係知體內其他處處 $\rho_b = 0$；
  - 所有束縛電荷皆聚集在緊貼原點、半徑為 $0^+$ 的極小球殼上，且與 $q$ 異號，部分抵消了 $q$ 的電量，使外部觀察者所看到的等效電量縮減為 $\frac{q}{\epsilon_r}$。

> 以下**不是逐字稿內容**，是依上述結果所做的簡單代數核對：緊貼 $q$ 的束縛電荷總量為 $q_b = \frac{q}{\epsilon_r} - q = -\frac{\epsilon_r - 1}{\epsilon_r} q = -\frac{\chi_e}{1 + \chi_e} q$，與介質內部比例關係 $\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f$ 一致。

### 4.4 對比：大塊導體中的完全屏蔽 vs. 第二章的導體屏蔽

[▶ 44:24](https://youtu.be/LHG_rxhlDlQ?t=2664)

- **大塊導體 vs. 最簡單絕緣介質**：
  - 若將點電荷 $q > 0$ 放入一塊「很大」且原為電中性的**導體**中，達靜電平衡時導體內部處處 $\vec{E} = \vec{0}$——緊貼 $q$ 周圍會感應出總量恰為 $-q$ 的負電荷（而 $+q$ 移至極遠的外表面），造成**完全屏蔽**；
  - 絕緣介質因缺乏可自由移動的**傳導電荷**（conduction charges），自我調節能力遠弱於導體，故僅能達成**部分屏蔽**（折損因子 $\frac{1}{\epsilon_r}$）。
- **與第二章導體屏蔽效應的區別** [▶ 36:34](https://youtu.be/LHG_rxhlDlQ?t=2194) [▶ 47:00](https://youtu.be/LHG_rxhlDlQ?t=2820)：
  - **第二章（第 36 集）的屏蔽效應**：觀察者位於導體**外部**，或位於導體被挖空後所形成的**空洞內部**；
  - **本章例題四的屏蔽效應**：觀察者本身就處於**介質內部**（如同我們日常身處於大氣層此一介質之中）。兩者觀察者位置不同，切勿混淆。

---

## 5. 例題五（題設與解題策略預告）

[▶ 51:05](https://youtu.be/LHG_rxhlDlQ?t=3065) 對應 Griffiths 4th Ed. **Example 4.5**（pp. 187–188，Fig. 4.20）。

### 5.1 題目設定

- 一個半徑為 $a$ 的金屬球（導體球），帶自由電荷 $Q$（$Q_f$）。
- 金屬球外緊密包覆一層最簡單的（線性、均勻、各向同性）絕緣介質球殼，內徑為 $a$、外徑為 $b$，電容率為常數 $\epsilon$。
- $r > b$ 之外部空間為真空（電容率 $\epsilon_0$）。
- **所求**：課本原本僅求球心處的靜電勢 $V\left(\vec{0}\right)$；講者將題目推廣為求**空間中各點的總靜電勢 $V_{\mathrm{total}}\left(\vec{r}\right)$**（取無窮遠處 $V_{\mathrm{total}}\left(\infty\right) = 0$）。

### 5.2 物理狀態與解題策略

[▶ 52:37](https://youtu.be/LHG_rxhlDlQ?t=3157)

1. **金屬球內部（$r < a$）**：導體達靜電平衡，內部處處無淨電荷且 $\vec{E}_{\mathrm{total}} = \vec{0}$；由整個系統的球對稱性，自由電荷 $Q$ 均勻分布於金屬球表面 $r = a$。
2. **求解路線**：
   - 在介質層（$a < r < b$）與真空區（$r > b$）內部皆滿足 $\nabla \times \vec{D} = \vec{0}$，且系統具球對稱性，因此可先由 $\oint \vec{D}\cdot d\vec{a} = Q_f$ 求出各處 $\vec{D}\left(\vec{r}\right)$；
   - 再由本構關係（介質層 $\vec{E} = \frac{\vec{D}}{\epsilon}$、真空區 $\vec{E} = \frac{\vec{D}}{\epsilon_0}$）求得空間各處的總靜電場 $\vec{E}_{\mathrm{total}}\left(\vec{r}\right)$；
   - 最後由 $\Delta V_{\mathrm{total}} = -\int \vec{E}_{\mathrm{total}} \cdot d\vec{\ell}$ 從無窮遠處積分，即可求得空間各點的 $V_{\mathrm{total}}\left(\vec{r}\right)$。

（具體積分計算與束縛電荷分析將於下一集第 60 集繼續。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 適用條件 |
| :--- | :--- | :--- |
| 交界面場量條件 | $D_{1\perp} - D_{2\perp} = \sigma_f$，$\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ | 任意兩介質（$\vec{D}_\parallel$ 一般不連續，即使最簡單介質亦然） |
| 交界面靜電勢條件 | $V_1 = V_2$；$\frac{\partial V_1}{\partial x} = \frac{\partial V_2}{\partial x}$，$\frac{\partial V_1}{\partial y} = \frac{\partial V_2}{\partial y}$；$\epsilon_1 \frac{\partial V_1}{\partial z} - \epsilon_2 \frac{\partial V_2}{\partial z} = -\sigma_f$ | 前兩條永遠成立；法向偏導式限兩側皆為最簡單介質 |
| 線性拆解與總場 | $\rho_{\mathrm{total}} = \rho_f + \rho_b$，$\vec{E}_{\mathrm{total}} = \vec{E}_{\text{外}} + \vec{E}_b$，$V_{\mathrm{total}} = V_{\text{外}} + V_b$ | 儀器量測及本構關係中的 $\vec{E}$ 皆為 $\vec{E}_{\mathrm{total}}$ |
| 最簡單介質內部比例 | $\vec{D} : \epsilon_0\vec{E} : \vec{P} = \epsilon_r : 1 : \chi_e$；$\rho_f : \rho_{\mathrm{total}} : \rho_b = \epsilon_r : 1 : \left(-\chi_e\right)$ | 線性、均勻、各向同性介質內部（交界面一般不適用） |
| 介質中點電荷屏蔽 | $\vec{E}\left(\vec{r}\right) = \frac{1}{\epsilon_r}\frac{q}{4\pi\epsilon_0 r^2}\vec{e}_r$ | 觀察者在無窮大最簡單介質內部；對比導體為完全屏蔽 |
