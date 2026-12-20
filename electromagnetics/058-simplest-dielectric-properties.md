---
course: 電磁學（二）（中興大學物理系）
episode: 58
lecture: 電磁學（二）3-3 最簡單的介質之性質
date: 2021-03-11（YouTube 上傳日）
video: https://youtu.be/MgnCKKpBWOk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3.1–§4.3.3（pp. 181–186）、§4.4.1–§4.4.2（pp. 185–192）、Problem 2.18
---

# 第 58 集 · 電磁學（二）3-3：最簡單的介質之性質、Example 4.4 對稱性檢討與交界面連接條件引入 [▶ 影片](https://youtu.be/MgnCKKpBWOk)

← 上一集：[057（最一般的靜電學方程）](057-general-electrostatic-equations-in-media.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[059（界面上的連接條件和例題四）](059-interface-boundary-conditions-and-example-4.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 58 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（48:21，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3–4.4（SI 單位制）

---

## 本集概要

1. **最簡單介質內部的成比例性質與拉普拉斯方程式**：嚴格限定於線性、均勻、各向同性介質**內部**（不跨越邊界），證明束縛體電荷密度與自由體電荷密度成反號正比 $\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f$；進而推得當介質內部處處 $\rho_f = 0$ 時必有 $\rho_{\mathrm{total}} = 0$，故靜電勢在內部滿足拉普拉斯方程式 $\nabla^2 V = 0$，第三章所有解法皆可直接移用。
2. **回歸一般介質：$\nabla\times\vec{D} \neq \vec{0}$ 的兩種情形與課本 pp. 184–185 導讀**：總結 $\nabla\times\vec{D} \neq \vec{0}$ 發生於（一）非最簡單介質內部、（二）介質與真空（或另一介質）之交界面；強調 Griffiths p. 185 所稱「*if the problem exhibits symmetry*」中的「整個問題」同時包含**自由電荷分布 $\rho_f$** 與**介質電性 $\chi_e$** 兩部分。
3. **例題三（Griffiths Example 4.4）之嚴格檢討與題目修正**：指出課本 Example 4.4（無限長均勻線電荷外包橡膠絕緣圓柱求 $\vec{D}$）原題未交代橡膠是否為線性、均勻、各向同性，逕用圓柱對稱高斯面求出 $\nabla\times\vec{D} = \vec{0}$ 的解在邏輯上有破綻；示範透過於題幹補上「線性、均勻、各向同性」三條件來使原解嚴謹成立。
4. **介質交界面連接條件之快速引入**：沿用第二章柱盒與迴路技巧，快速推得 $D_{1\perp} - D_{2\perp} = \sigma_f$ 與 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$，並強調即使兩側皆為最簡單介質，交界面上仍無 $\nabla\times\vec{D} = \vec{0}$（完整總結與靜電勢表述見第 59 集）。
5. **討論課習題佈置**：指派兩道運用「線性疊加／線性拆解＋對稱性」的經典靜電習題——Griffiths Problem 2.18（兩重疊異號均勻帶電球）與偏心球形空腔帶電實心球。

---

## 1. 最簡單介質內部的第二個性質：體電荷密度成比例

[▶ 00:00](https://youtu.be/MgnCKKpBWOk?t=0) 承接第 57 集討論「最簡單的介質」（線性、均勻、各向同性）。講者反覆叮嚀：以下所有推論皆嚴格限定於**此介質的內部**，**絕不跨越邊界**——一旦跨越邊界進入真空或另一介質，會出現不連續變化且 $\nabla\times\vec{P} \neq \vec{0}$、$\nabla\times\vec{D} \neq \vec{0}$。

### 1.1 推導 $\rho_b$ 與 $\rho_f$ 的比例關係

[▶ 02:05](https://youtu.be/MgnCKKpBWOk?t=125) 在最簡單介質內部，電容率 $\epsilon = \epsilon_0\left(1 + \chi_e\right)$ 與電極化率 $\chi_e > 0$ 皆為常數，且 $\vec{D} = \epsilon \vec{E}$：

1. 從 $\nabla\cdot\vec{D} = \rho_f$ 出發，將常數 $\epsilon$ 提出散度算子外：
   $$\rho_f = \nabla\cdot\vec{D} = \nabla\cdot\left(\epsilon\vec{E}\right) = \epsilon\left(\nabla\cdot\vec{E}\right)$$
2. 代入永遠成立的靜電場高斯定律 $\nabla\cdot\vec{E} = \frac{\rho_{\mathrm{total}}}{\epsilon_0}$：
   $$\rho_f = \frac{\epsilon}{\epsilon_0}\rho_{\mathrm{total}} = \left(1 + \chi_e\right)\rho_{\mathrm{total}}$$
3. 代入 $\rho_{\mathrm{total}} = \rho_f + \rho_b$：
   $$\rho_f = \left(1 + \chi_e\right)\left(\rho_f + \rho_b\right) = \rho_f + \chi_e \rho_f + \left(1 + \chi_e\right)\rho_b$$
4. 移項化簡即得：
   $$\rho_b = -\frac{\chi_e}{1 + \chi_e}\rho_f$$
   （亦可順手整理出 $\rho_{\mathrm{total}} = \frac{1}{1+\chi_e}\rho_f$ 與 $\rho_b = -\chi_e \rho_{\mathrm{total}}$，講者留給學生自行練習。）

- **物理意義**：在最簡單介質內部，繼 $\vec{D}, \vec{E}, \vec{P}$ 三者處處成比例之後，$\rho_f, \rho_{\mathrm{total}}, \rho_b$ 亦處處成比例；因一般物質 $\chi_e > 0$，故 $\rho_b$ 與 $\rho_f$ **符號相反**。
- （講者幽默評註 [▶ 04:08](https://youtu.be/MgnCKKpBWOk?t=248)：最簡單介質雖在數學上最好求解，卻正因其性質過於單純而缺乏工程應用價值；真正能替人類服務的實用材料往往兼具非線性、非均勻與各向異性。）

### 1.2 推論：內部無自由電荷時滿足拉普拉斯方程式

[▶ 04:38](https://youtu.be/MgnCKKpBWOk?t=278) 由上述比例關係立即可得：若在最簡單介質**內部**處處沒有自由電荷（$\rho_f = 0$），則必然連帶導致內部處處：

$$\rho_f = 0 \implies \rho_b = 0 \implies \rho_{\mathrm{total}} = 0$$

代入靜電學理論基礎第六種說法（泊松方程式 $\nabla^2 V = -\frac{\rho_{\mathrm{total}}}{\epsilon_0}$），得：

$$\nabla^2 V = 0 \qquad \left(\text{最簡單介質內部，且 }\rho_f = 0\right)$$

因此，只要在最簡單介質內部且無自由電荷，第三章求解拉普拉斯方程式的所有數學技巧（分離變數法等）全部都可以直接搬來使用（但仍須注意邊界上的連接條件）。

---

## 2. 一般介質的警告：$\nabla\times\vec{D} \neq \vec{0}$ 與對稱性條件

[▶ 10:11](https://youtu.be/MgnCKKpBWOk?t=611) 回到**一般絕緣介質**（可能非線性、非均勻、各向異性）。靜電場的旋度在任何時間與地點永遠為零（$\nabla\times\vec{E} = \vec{0}$），但電位移向量場滿足 $\nabla\times\vec{D} = \nabla\times\vec{P}$，一般不為零。因此求解 $\vec{E}$ 的技巧**絕不可盲目類比套用於 $\vec{D}$**。

### 2.1 $\nabla\times\vec{D} \neq \vec{0}$ 出現的兩種場合

1. **「不簡單的介質」內部**：只要介質不是同時滿足線性、均勻、各向同性（哪怕只帶有一點點各向異性），其內部 $\nabla\times\vec{D}$ 就很可能不為零；
2. **介質與真空（或不同介質間）的交界面上**：即使介質內部是最簡單的，在交界面上 $\vec{P}$ 跳變亦導致 $\nabla\times\vec{D} \neq \vec{0}$。

### 2.2 指定閱讀：Griffiths §4.3.2（pp. 184–185）

[▶ 13:15](https://youtu.be/MgnCKKpBWOk?t=795) 講者特別指定閱讀課本第 184 頁中段至第 185 頁前段（*A Deceptive Parallel*）：
- **p. 184**：核心在於提出警告，說明 $\nabla\times\vec{D} = \nabla\times\vec{P}$ 一般不為零，不能將 $\vec{D}$ 與 $\vec{E}$ 做簡單一對一類比。
- **p. 185**：說明何時仍可比照求 $\vec{E}$ 的方式求 $\vec{D}$——課本原文寫道：*"If the problem exhibits spherical, cylindrical, or planar symmetry..."*
- **講者關鍵補強（「the problem＝整個問題」）** [▶ 16:21](https://youtu.be/MgnCKKpBWOk?t=981)：
  一個介質靜電學「整個問題」包含**兩大部分**：
  1. **自由電荷的分布 $\rho_f$**；
  2. **介質本身的電性**（體現於 $\chi_e$，進而決定 $\epsilon, \epsilon_r$）。
  
  若只知道 $\rho_f$ 具備球／圓柱／平面對稱，但介質電性**不具對稱性**或**根本未知是否具對稱性**（「知之為知之，不知為不知，是知也」），則仍**不能**斷言「整個問題」具有對稱性！

---

## 3. 例題三（Griffiths Example 4.4）：原題漏洞批判與修正

[▶ 23:28](https://youtu.be/MgnCKKpBWOk?t=1408) 對應 Griffiths 4th Ed. **Example 4.4**（p. 182）。

### 3.1 原題敘述與課本解法

- **原題**：一條沿 $z$ 軸放置的無限長直導線，均勻帶有自由線電荷密度 $\lambda_f$；導線外以 $z$ 軸為中心軸，包覆一層橫截面半徑為 $a$ 的無限長圓柱狀**橡膠絕緣體**（*rubber insulation*）。求電位移向量場 $\vec{D}$。
- **課本直接解法**：僅觀察 $\lambda_f$ 具備三項圓柱對稱性——（1）沿 $z$ 軸空間平移不變、（2）$+z \leftrightarrow -z$ 鏡像對稱、（3）繞 $z$ 軸旋轉不變——便直接選取三維圓柱座標 $\left(s, \phi, z\right)$（$s = \sqrt{x^2 + y^2}$），取半徑 $s$ 的同軸高斯圓柱面套用 $\oint \vec{D}\cdot d\vec{a} = Q_f$，得出內外處處皆為：
  $$\vec{D}\left(\vec{r}\right) = \frac{\lambda_f}{2\pi s}\vec{e}_s$$

### 3.2 邏輯漏洞剖析：為何原解法一開始就錯了？

[▶ 29:42](https://youtu.be/MgnCKKpBWOk?t=1782)

1. **檢驗旋度**：將課本解出的 $\vec{D} = \frac{\lambda_f}{2\pi s}\vec{e}_s$ 代入三維圓柱座標旋度公式（第一學期數學工具），可得在圓柱內部（$s > 0$）處處 $\nabla\times\vec{D} = \vec{0}$。
2. **隱藏前提矛盾**：由 $\nabla\times\vec{D} = \nabla\times\vec{P}$，這等同於斷言橡膠內部處處 $\nabla\times\vec{P} = \vec{0}$！
3. **未驗證「整個問題」之對稱性**：原題只說這是橡膠絕緣體，**完全沒說**它是線性、均勻且各向同性的！若該橡膠為非均勻、各向異性或非線性，則「整個問題」並不確定具有圓柱對稱，且由亥姆霍茲定理知 $\vec{D}$ 除了取決於散度 $\rho_f$，還取決於未知的旋度 $\nabla\times\vec{P}$，根本不能直接宣稱 $\vec{D}$ 僅由 $\lambda_f$ 決定！

### 3.3 修正題目以「挽回作者面子」

[▶ 33:20](https://youtu.be/MgnCKKpBWOk?t=2000) 不改解法，改在題目敘述中明確補上三個條件：

> 將原題之「橡膠絕緣體」明確限定為**線性、均勻且各向同性（linear, homogeneous, and isotropic）**之絕緣介質。

補上此條件後，介質電性本身自然滿足 $z$ 平移、$+z \leftrightarrow -z$ 與繞 $z$ 軸旋轉三項對稱性，使「整個問題」確實具備圓柱對稱性，且介質內部確有 $\nabla\times\vec{P} = \nabla\times\vec{D} = \vec{0}$；此時高斯面推導出的 $\vec{D} = \frac{\lambda_f}{2\pi s}\vec{e}_s$ 才真正嚴謹無誤。

---

## 4. 介質交界面的連接條件（快速引入）

[▶ 38:21](https://youtu.be/MgnCKKpBWOk?t=2301) 考慮兩個介質（介質 $1$ 與介質 $2$，其中之一可為真空）之一般曲面交界面。取界面上任一點 $P$（第 59 集起改記為 $W$ 以免與 $\vec{P}$ 混淆），並作過 $P$ 點的切平面。沿用第二章完全相同的極扁柱盒與極窄迴路技巧：

1. **法向分量（由 $\oint_{\partial\Omega} \vec{D}\cdot d\vec{a} = Q_f$，先令柱高 $\to 0^+$、再令底面積 $\to 0^+$）**：
   $$D_{1\perp}\left(P\right) - D_{2\perp}\left(P\right) = \sigma_f\left(P\right)$$
   - 當該點 $\sigma_f\left(P\right) = 0$ 時，$D_\perp$ 連續。
   - 若改用 $\vec{E}$ 的高斯定律可得 $E_{1\perp}\left(P\right) - E_{2\perp}\left(P\right) = \frac{\sigma_{\mathrm{total}}\left(P\right)}{\epsilon_0}$，雖正確但因內含未知的 $\sigma_b$ 而不實用。
2. **切向分量（由 $\oint \vec{E}\cdot d\vec{\ell} = 0$）**：
   $$\vec{E}_{1\parallel}\left(P\right) = \vec{E}_{2\parallel}\left(P\right)$$
   - **重要警示** [▶ 43:42](https://youtu.be/MgnCKKpBWOk?t=2622)：無論兩側介質是否為最簡單介質，**交界面上皆無 $\nabla\times\vec{D} = \vec{0}$**，故絕不可套用 $\oint \vec{D}\cdot d\vec{\ell} = 0$ 來得出錯誤的「$\vec{D}_\parallel$ 連續」。

（靜電勢表述與更深入討論接續於 [第 59 集](059-interface-boundary-conditions-and-example-4.md)。）

---

## 5. 討論課習題佈置（線性疊加與拆解練習）

[▶ 44:44](https://youtu.be/MgnCKKpBWOk?t=2684) 講者佈置兩道靜電練習題（預計下週討論課檢討），提醒解題關鍵在於緊抓靜電學的線性本質——**「可線性疊加，亦可線性拆解」**並善用球對稱性：

1. **習題一（Griffiths Problem 2.18）**：兩個半徑皆為 $R$ 且互相重疊的正圓球，左／右非重疊部分分別均勻帶體電荷密度 $+\rho$（$\rho > 0$）與 $-\rho$（重疊交會處為電中性）。求**兩球重疊區域**內各點的靜電場（強度與方向）。
2. **習題二（偏心球形空腔實心球）**：一個半徑為 $R$ 的實心正圓球內被挖空一個半徑為 $a$ 的偏心球形空腔，兩球心距離為 $d$（滿足 $d > a$ 且 $d + a < R$），未挖空部分均勻帶正體電荷密度 $\rho > 0$。求**被挖空球腔內部**各點的靜電場（強度與方向）。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 最簡單介質內部比例 | $\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f$；若 $\rho_f = 0 \implies \nabla^2 V = 0$ | 嚴格限於介質**內部**，不可跨越邊界 |
| $\nabla\times\vec{D} \neq \vec{0}$ 時機 | 非最簡單介質內部；或任意介質交界面上 | 不可盲目將求 $\vec{E}$ 的技巧照搬至 $\vec{D}$ |
| Griffiths Example 4.4 | 原題缺「線性、均勻、各向同性」條件 | 「整個問題有對稱性」須同時檢視 $\rho_f$ 與介質電性 $\chi_e$ |
| 交界面連接條件 | $D_{1\perp} - D_{2\perp} = \sigma_f$，$\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ | 交界面上絕不可用 $\oint \vec{D}\cdot d\vec{\ell} = 0$ |
