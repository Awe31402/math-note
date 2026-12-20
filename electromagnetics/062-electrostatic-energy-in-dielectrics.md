---
course: 電磁學（二）（中興大學物理系）
episode: 62
lecture: 電磁學（二）5-1 有介質存在時的靜電勢能
date: 2021-03-25（YouTube 上傳日）
video: https://youtu.be/Oq6lVdCgIaQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.3（pp. 197–201）
---

# 第 62 集 · 電磁學（二）5-1：例題七勘誤、變分符號 $\delta$ 與微分 $d$ 之區別、以及有介質時靜電勢能 $U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d^3 r$ 嚴格推導 [▶ 影片](https://youtu.be/Oq6lVdCgIaQ)

← 上一集：[061（例題七）](061-example-7-dielectric-sphere-in-uniform-field.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[063（介質的受力）](063-force-on-dielectrics-and-electric-current.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 62 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:01:52，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.3（SI 單位制）

---

## 本集概要

1. **勘誤與補充（第 61 集例題七）**：更正第 61 集板書將 $D_\perp$ 連接條件誤寫為 $\frac{1}{\epsilon_0}, \frac{1}{\epsilon}$（應乘 $\epsilon_0, \epsilon$，最終答案無誤）；並補充為何求解時未顯式代入「$\vec{E}_\parallel$ 連續」——因「$V$ 在交界面處處連續」本身即可自動保證 $\vec{E}_\parallel$ 連續（留作討論課習題）。
2. **有介質存在時的兩個靜電勢能表達式（$U_1$ vs. $U_2$）**：對比 $U_1 = \frac{\epsilon_0}{2}\int E^2\,d^3 r$（老天爺觀點：自由與束縛電荷一併打散搬運）與 $U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d^3 r$（人類觀點：未極化介質已就定位，外界僅準靜態搬運自由電荷 $\rho_f$）；說明全宇宙能量守恆、準靜態虛擬做功（$\Delta K = 0$）與保守力之路徑無關性。
3. **變分符號 $\delta\rho_f\left(\vec{r}\right)$ 與微分符號 $d\rho_f\left(\vec{r}\right)$ 的嚴格區分**：借鑑理論力學（一）第六章變分法，清楚界定 $d\rho_f\left(\vec{r}\right)$（函數形式不變、比較兩無窮鄰近點）與 $\delta\rho_f\left(\vec{r}\right)$（固定單一空間點 $\vec{r}$、改變函數形式），並建構全空間 $N \to \infty$ 步一點一滴累積自由電荷的虛擬過程。
4. **完整推導 $U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d^3 r$**：補全課本過於簡略的推導細節——運用 $\delta\left(\nabla\cdot\vec{D}\right) = \nabla\cdot\left(\delta\vec{D}\right)$、散度定理消去無窮遠邊界項，並指出最後一步 $\vec{E}\cdot\delta\vec{D} = \frac{1}{2}\delta\left(\vec{D}\cdot\vec{E}\right)$ 僅需介質為**線性**（即使非均勻亦成立！）。

---

## 1. 第 61 集例題七之勘誤與邊界條件補充

[▶ 00:00](https://youtu.be/Oq6lVdCgIaQ?t=0)

1. **板書勘誤**：第 61 集（編號 4-3，約 28–32 分鐘處）寫下 $D_r$ 連接條件時，板書誤將係數寫成 $\frac{1}{\epsilon_0}$ 與 $\frac{1}{\epsilon}$，正確應為 $\epsilon_0$ 與 $\epsilon$（後續結果抄自講義小抄故完全正確；本筆記第 61 集已採用正確形式 $\epsilon_0 E_{\text{外},r} = \epsilon E_{\text{內},r}$）。
2. **為何未顯式使用「$\vec{E}_\parallel$ 連續」？** [▶ 01:08](https://youtu.be/Oq6lVdCgIaQ?t=68)
   例題七僅用到「$V$ 在球面處處連續」與「$D_\perp$ 連續」，並未使用 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$。講者指出：只要在交界面各點上已強制滿足 **$V_1 = V_2$ 處處連續**，該條件本身就會**自動保證 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ 成立**！講者將此證明與例題七求 $\sigma_b$ 一併留作下週一討論課習題。

> 以下**不是逐字稿內容**，是依微積分切向導數定義所補記的直觀說明：若 $V_1\left(\vec{r}\right) = V_2\left(\vec{r}\right)$ 在整個交界面上處處相等，則沿交界面上任意切線方向取方向導數必相等，即 $-\nabla_\parallel V_1 = -\nabla_\parallel V_2 \implies \vec{E}_{1\parallel} = \vec{E}_{2\parallel}$。

---

## 2. 有介質存在時的兩個靜電勢能表達式

[▶ 03:00](https://youtu.be/Oq6lVdCgIaQ?t=180) 上學期真空背景靜電學得靜電勢能為 $U_1$；有絕緣介質存在時，會出現兩個數值不同的靜電勢能表達式：

$$U_1 = \frac{\epsilon_0}{2}\int_{\text{全空間}} \left|\vec{E}\right|^2 d^3 r, \qquad U_2 = \frac{1}{2}\int_{\text{全空間}} \vec{D}\cdot\vec{E}\,d^3 r$$

（在最簡單介質中 $\vec{D} = \epsilon\vec{E}$，故 $U_2 = \frac{\epsilon}{2}\int \left|\vec{E}\right|^2 d^3 r$，顯然 $U_2 > U_1$。）

### 2.1 兩者之物理意義對比

| 表達式 | 觀點 | 初態（勢能取 $0$） | 末態 | 外界搬運對象 |
| :--- | :--- | :--- | :--- | :--- |
| $U_1$ | **老天爺觀點**（不分彼此） | 自由電荷與束縛電荷全數徹底打散至無窮遠 | $\rho_f$ 就定位、介質處於極化狀態 | 搬運**所有電荷**（$\rho_f$ 與 $\rho_b$） |
| $U_2$ | **人類觀點**（實驗操作） | 僅**自由電荷 $\rho_f$** 徹底打散至無窮遠；未極化之絕緣介質已在定位 | $\rho_f$ 就定位、介質被自動極化 | 僅搬運**自由電荷 $\rho_f$** |

### 2.2 全宇宙能量守恆、準靜態虛擬過程與路徑無關性

[▶ 07:51](https://youtu.be/Oq6lVdCgIaQ?t=471)
- 由全宇宙能量守恆：$W_{\text{外}} = \Delta K + \Delta U$。
- 為單獨萃取系統勢能變化 $\Delta U$，構造**準靜態虛擬做功過程**：於每一瞬間令外界施於試探電荷之外力恰為系統靜電力之負（$\vec{F}_{\text{外}} = -\vec{F}_{\text{靜電}}$），確保 $\Delta K = 0$，於是 $W_{\text{外}} = \Delta U$（初態勢能取零即得末態勢能）。
- 因靜電力為**保守力**，$\vec{F}_{\text{外}} = -\vec{F}_{\text{靜電}}$ 亦為保守力，故做功量**與過程無關**，僅取決於初末態——我們可自由挑選最便於計算的虛擬搬運方式。

---

## 3. 變分符號 $\delta\rho_f\left(\vec{r}\right)$ 與微分符號 $d\rho_f\left(\vec{r}\right)$ 的區別

[▶ 12:38](https://youtu.be/Oq6lVdCgIaQ?t=758) 講者刻意不用課本的大寫 $\Delta\rho_f$，而採用理論力學（一）第六章變分法（教學影片 9-2）的小寫變分符號 $\delta\rho_f\left(\vec{r}\right)$，並詳加辨析兩者之根本差異：

| 符號 | 定義 | 空間點 | 函數形式 | 幾何／物理意義 |
| :--- | :--- | :--- | :--- | :--- |
| $d\rho_f\left(\vec{r}\right)$ | $\rho_f\left(\vec{r} + d\vec{r}\right) - \rho_f\left(\vec{r}\right) = \nabla\rho_f\left(\vec{r}\right)\cdot d\vec{r}$ | **兩個**無窮鄰近點 $\vec{r}$ 與 $\vec{r} + d\vec{r}$ | **固定不變** | 同一函數在鄰近兩點之函數值差 |
| $\delta\rho_f\left(\vec{r}\right)$ | $\bar{\rho}_f\left(\vec{r}\right) - \rho_f\left(\vec{r}\right)$ | **固定單一點** $\vec{r}$ | **由 $\rho_f$ 變為 $\bar{\rho}_f$** | 同一空間點上因函數形式改變所造成的函數值增量 |

- **泛函層次註記** [▶ 25:26](https://youtu.be/Oq6lVdCgIaQ?t=1526)：若跳脫「$\vec{r}$ 為自變數、$\rho_f\left(\vec{r}\right)$ 為三元函數」的視角，改將 $\rho_f\left(\vec{r}\right)$ 本身整體視為自變數（走入泛函觀念），則 $\delta\rho_f\left(\vec{r}\right)$ 正是以 $\rho_f$ 本身為自變數時的微分（講者引《史記・五帝本紀》「好學深思，心知其意」勉勵學生深入思考）。

### 3.1 全空間一點一滴搬運的虛擬步驟

[▶ 28:49](https://youtu.be/Oq6lVdCgIaQ?t=1729) 設末態自由電荷分布於區域 $\Omega$，將搬運分成 $N$ 步（令 $N \to \infty$）：
- 在空間中任一點 $\vec{r} \in \Omega$，每一步平均累積無窮小增量 $\delta\rho_f\left(\vec{r}\right) = \frac{\rho_f\left(\vec{r}\right)}{N}$：由 $0 \to \frac{1}{N}\rho_f \to \frac{2}{N}\rho_f \to \cdots \to \frac{N-1}{N}\rho_f \to \rho_f$；
- 對於 $\Omega$ 以外的空間點（末態 $\rho_f = 0$），同樣可視為每步累積「真正的零」（$\delta\rho_f = 0$），藉此將積分區域無痛推廣至**全三維空間**。

---

## 4. 嚴格推導 $U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d^3 r$

[▶ 38:16](https://youtu.be/Oq6lVdCgIaQ?t=2296)

### 4.1 單一步驟之微小做功 $\delta W_{\text{外}}$

假設已累積至第 $n$ 步，此時已就定位的自由電荷及其自動極化出的束縛電荷在空間各點 $\vec{r}$ 共同建立總靜電勢 $V\left(\vec{r}\right)$。進行第 $n + 1$ 步，於各微體積元 $d^3 r$ 疊加自由電荷 $\delta\rho_f\left(\vec{r}\right)\,d^3 r$，外界對此一步驟所做之微功為：

$$\delta W_{\text{外}} = \int_{\text{全空間}} V\left(\vec{r}\right)\,\delta\rho_f\left(\vec{r}\right)\,d^3 r$$

將全過程 $N \to \infty$ 步的微功全部累加（即對累積過程做積分，此處兩重積分分別針對「空間點 $\vec{r}$」與「搬運進程」，假設順序可交換），即得總功 $W_{\text{外}} = \int_{\text{初}}^{\text{末}} \delta W_{\text{外}}$。

### 4.2 引入 $\vec{D}$ 並以散度定理消去無窮遠邊界項

[▶ 45:39](https://youtu.be/Oq6lVdCgIaQ?t=2739)

1. 代入 $\rho_f = \nabla\cdot\vec{D}$，並利用可證明之算符交換性質 $\delta\left(\nabla\cdot\vec{D}\right) = \nabla\cdot\left(\delta\vec{D}\right)$（因 $\delta\vec{D}$ 本身亦定義於各空間點而構成向量場）：
   $$\delta W_{\text{外}} = \int_{\text{全空間}} V\left[\nabla\cdot\left(\delta\vec{D}\right)\right] d^3 r$$
2. 套用散度乘積法則 $V\left[\nabla\cdot\left(\delta\vec{D}\right)\right] = \nabla\cdot\left(V\,\delta\vec{D}\right) - \left(\nabla V\right)\cdot\delta\vec{D}$，並代入 $\vec{E} = -\nabla V$（吸收負號變加號）：
   $$\delta W_{\text{外}} = \int_{\text{全空間}} \nabla\cdot\left(V\,\delta\vec{D}\right) d^3 r + \int_{\text{全空間}} \vec{E}\cdot\delta\vec{D}\,d^3 r$$
3. **處理第一項** [▶ 51:50](https://youtu.be/Oq6lVdCgIaQ?t=3110)：套用散度定理轉為包圍全空間之無窮遠球面面積分 $\oint_{\infty} V\,\delta\vec{D}\cdot d\vec{a}$。因自由電荷分布於有限區域，無窮遠處 $V \sim \frac{1}{r}$、$\left|\delta\vec{D}\right| \sim \frac{1}{r^2}$、面積元 $da \sim r^2$，乘積以 $\frac{1}{r} \to 0$ 趨近於零，故第一項為零，僅留：
   $$\delta W_{\text{外}} = \int_{\text{全空間}} \vec{E}\cdot\delta\vec{D}\,d^3 r$$

### 4.3 套用線性介質條件完成進程積分

[▶ 54:03](https://youtu.be/Oq6lVdCgIaQ?t=3243) 運用變分乘積法則：
$$\delta\left(\vec{D}\cdot\vec{E}\right) = \left(\delta\vec{D}\right)\cdot\vec{E} + \vec{D}\cdot\left(\delta\vec{E}\right)$$

現在**假設絕緣介質為線性**（$\vec{D} = \epsilon\vec{E}$，其中 $\epsilon$ 與 $\vec{E}$ 無關；講者於 [▶ 58:00](https://youtu.be/Oq6lVdCgIaQ?t=3480) 特別指出，因 $\delta$ 只針對固定空間點 $\vec{r}$ 做函數形式變化，**即便介質是非均勻的 $\epsilon\left(\vec{r}\right)$，$\delta$ 仍完全不受 $\epsilon$ 影響**！）：

$$\vec{D}\cdot\left(\delta\vec{E}\right) = \left(\epsilon\vec{E}\right)\cdot\left(\delta\vec{E}\right) = \vec{E}\cdot\left(\epsilon\,\delta\vec{E}\right) = \vec{E}\cdot\delta\left(\epsilon\vec{E}\right) = \vec{E}\cdot\left(\delta\vec{D}\right)$$

於是兩項完全相等，即：
$$\delta\left(\vec{D}\cdot\vec{E}\right) = 2\,\vec{E}\cdot\delta\vec{D} \implies \vec{E}\cdot\delta\vec{D} = \frac{1}{2}\delta\left(\vec{D}\cdot\vec{E}\right)$$

代回 $\delta W_{\text{外}}$ 並對搬運進程（從初態 $\vec{D}=\vec{0}, \vec{E}=\vec{0}$ 累積至末態）積分（交換空間與進程積分順序）：

$$W_{\text{外}} = \int_{\text{初}}^{\text{末}} \left[\int_{\text{全空間}} \frac{1}{2}\delta\left(\vec{D}\cdot\vec{E}\right) d^3 r\right] = \frac{1}{2}\int_{\text{全空間}} \left[\int_{\text{初}}^{\text{末}} \delta\left(\vec{D}\cdot\vec{E}\right)\right] d^3 r = \frac{1}{2}\int_{\text{全空間}} \vec{D}\cdot\vec{E}\,d^3 r = U_2$$

證畢！（$U_2$ 與 $U_1$ 的差值物理詮釋接續於 [第 63 集](063-force-on-dielectrics-and-electric-current.md) §1。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 邊界條件補充 | 交界面 $V_1 = V_2$ 處處連續 $\implies \vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ | 並更正第 61 集板書 $\frac{1}{\epsilon_0}, \frac{1}{\epsilon}$ 筆誤 |
| 變分 $\delta$ vs. 微分 $d$ | $d\rho_f$：固定函數、鄰近兩點；$\delta\rho_f$：固定單點、改變函數 | 理解泛函觀念之關鍵；使非均勻 $\epsilon\left(\vec{r}\right)$ 可直接提出 $\delta$ 外 |
| 介質靜電勢能 $U_2$ | $\delta W_{\text{外}} = \int \vec{E}\cdot\delta\vec{D}\,d^3 r \xrightarrow{\text{線性}} U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d^3 r$ | 外界僅搬運自由電荷 $\rho_f$；推導須用到線性介質條件 |
