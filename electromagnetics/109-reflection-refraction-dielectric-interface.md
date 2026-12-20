---
course: 電磁學（三）（中興大學物理系）
episode: 109
lecture: 電磁學（三）3-3 電磁波在絕緣介質之交界面上的入反折射
date: 2021-10-08（YouTube 上傳日）
video: https://youtu.be/IH2-cs994Uc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3 Reflection and Transmission at Oblique Incidence（pp. 405–408，Eqs. 9.89–9.101）與 Problem 9.17（p. 411，垂直於入射平面偏振之菲涅耳方程推導前半）（PDF pp. 424–427, 430）
---

# 第 109 集 · 電磁學（三）3-3：電磁波在絕緣介質之交界面上的入反折射（同頻與相位匹配必要條件、共平面與入射平面 POI 證明、反射定律與司乃耳定律、$\vec{E} \perp \text{POI}$ 偏振振幅方程建立）[▶ 影片](https://youtu.be/IH2-cs994Uc)

← 上一集：[108（電磁波的偏振）](108-polarization-of-em-waves.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[110（電磁波在絕緣介質之交界面上的入反折射（續））](110-reflection-refraction-perpendicular-polarization.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 109 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06` 與第 106 集 `35:25` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（36:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（期中考考古思考題、連接條件之尊貴地位）
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「直線偏振」→ 直线偏正／直线天阵、「單頻均勻平面電磁行波」→ 单频均匀平面电磁星波／性波、「介質」→ 戒指、「$\varepsilon_1, \varepsilon_2$」→ Y1／Y2、「期中考題」→ 其中考题、「行進」→ 行径、「法拉第定律」→ 法拉第定律（正確）、「不在話下」→ 不在画像、「$\vec{k}'$／$\vec{k}''$」→ K一撇／K两铁／黑一撇／黑两撇、「入射平面（Plane of Incidence, POI）」→ Plan of Incident／POI／PO案、「三重積」→ 三重机／三重级、「司乃耳定律（Snell's law）」→ SNARE定律、「振幅比」→ 政府的比／正伏笔／正伏比、「複數表示法」→ 负数表示法、「相對相位角」→ 相对上位角／相对相围剿。

---

## 本集概要

1. **問題設定**：探討**直線偏振之單頻均勻平面電磁行波**在兩簡單絕緣介質（$\varepsilon_1, \mu_1$ 與 $\varepsilon_2, \mu_2$ 皆為實常數）交界面上任一點 $P$ 處的入射、反射與折射（曲面交界面取 $P$ 點切平面 $z = 0$，法向量 $\vec{n} = \vec{e}_z$ 由介質 1 指向介質 2）。
2. **兩大必要條件與幾何光學三大定律**：將界面連接條件 $\vec{E}_{2\parallel} = \vec{E}_{1\parallel}$ 要求於**任意時刻 $t$** 與**切平面上任意 $\left(x, y\right)$** 均成立，依序嚴謹推導出：
   - **同頻條件**：$\omega' = \omega'' = \omega$（入射波單頻迫使反射、折射波亦同頻單頻）；
   - **切向波向量匹配**：$k_x = k_x' = k_x''$、$k_y = k_y' = k_y''$；
   - **共平面證明**：由行列式（三重積）$\vec{k}\cdot\left(\vec{k}'\times\vec{k}''\right) = 0$ 證明三波向量必共落於垂直界面的**入射平面（Plane of Incidence, POI）**，選 POI 為 $xz$ 平面；
   - **反射定律**（$\theta_1' = \theta_1$）與**折射定律／司乃耳定律**（$n_1\sin\theta_1 = n_2\sin\theta_2$）。
3. **振幅比方程建立（情況一：$\vec{E}_{\text{入}} \perp \text{POI}$）**：利用線偏振正交分解，先處理電場垂直入射平面（沿 $+y$ 方向）之偏振，分別套用 $\vec{E}_\parallel$ 連續與無自由面電流之 $\vec{H}_\parallel$ 連續條件，轉化為僅含電場複振幅 $E_{\text{入}0}, E_{\text{反}0}, E_{\text{折}0}$ 的兩條聯立方程，為下集求解菲涅耳方程做好萬全準備。

---

## 1. 物理設定與三波複數形式

[▶ 00:00](https://youtu.be/IH2-cs994Uc?t=0)

- **介質與座標系**：
  - 下方為簡單絕緣介質 1（實常數 $\varepsilon_1, \mu_1$，折射率 $n_1$），上方為簡單絕緣介質 2（實常數 $\varepsilon_2, \mu_2$，折射率 $n_2$）；
  - 交界面可為曲面；針對所考察的界面點 $P$，取通過 $P$ 點的**切平面**作為 $xy$ 平面（$z = 0$），過 $P$ 點垂直切平面、由介質 1 指向介質 2 之單位向量 $\vec{n}$ 選為 **$+z$ 軸**。
- 【口頭】**期中考考古思考題** [▶ 02:36](https://youtu.be/IH2-cs994Uc?t=156)：在示意圖上，為何將折射波畫在法線（$z$ 軸）相對於入射波的**另一側**，而不是與入射波同側？請從物理觀念自行想通！
- **三列單頻平面行波（先只看電場，磁場一律由法拉第定律 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 決定）** [▶ 03:38](https://youtu.be/IH2-cs994Uc?t=218)：
  $$\vec{E}_{\text{入}} = \vec{E}_{\text{入}0}\,e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}, \qquad \vec{E}_{\text{反}} = \vec{E}_{\text{反}0}\,e^{i\left(\vec{k}'\cdot\vec{r} - \omega' t\right)}, \qquad \vec{E}_{\text{折}} = \vec{E}_{\text{折}0}\,e^{i\left(\vec{k}''\cdot\vec{r} - \omega'' t\right)}$$
  （最初謹慎地不假設 $\omega', \omega''$ 與 $\omega$ 相等，也不假設 $\vec{k}, \vec{k}', \vec{k}''$ 共平面！）

---

## 2. 必要條件、入射平面（POI）與反射／折射定律

[▶ 07:20](https://youtu.be/IH2-cs994Uc?t=440)

界面連接條件源自麥克斯韋方程組的積分形式，邏輯地位等同於麥克斯韋方程組，**必須對切平面（$z = 0$）上任意點 $\left(x, y\right)$ 與任意時刻 $t$ 皆成立**！

取電場切向連續條件 $\vec{E}_{2\parallel} = \vec{E}_{1\parallel}$（介質 1 含入射＋反射，介質 2 僅含折射）：
$$\vec{E}_{\text{入}0\parallel}\,e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)} + \vec{E}_{\text{反}0\parallel}\,e^{i\left(\vec{k}'\cdot\vec{r} - \omega' t\right)} = \vec{E}_{\text{折}0\parallel}\,e^{i\left(\vec{k}''\cdot\vec{r} - \omega'' t\right)} \qquad \left(\forall\,t,\; z = 0,\; \forall\,x, y\right)$$

### 2.1 第一道必要條件：同頻（$\omega' = \omega'' = \omega$）

[▶ 09:21](https://youtu.be/IH2-cs994Uc?t=561) 欲使上式對**任意時刻 $t$** 恆成立，三項之時間指數因子 $e^{-i\omega t}, e^{-i\omega' t}, e^{-i\omega'' t}$ 必須完全一致：
$$\omega' = \omega'' = \omega$$
此即說明為何當實驗者送入單頻入射波時，反射波與折射波必隨之為**同頻率之單頻波**！消去共同時間因子 $e^{-i\omega t}$ 後，僅剩空間指數項。

### 2.2 第二道必要條件：切平面相位匹配與共平面證明

[▶ 11:25](https://youtu.be/IH2-cs994Uc?t=685) 切平面 $z = 0$ 中原點可任意平移，故 $P$ 點的 $\left(x, y\right)$ 座標為任意相互獨立實數。欲使連接條件對 $z = 0$ 上**任意 $\left(x, y\right)$** 恆成立，空間相位在 $z = 0$ 上必須處處相等：
$$\left.\vec{k}\cdot\vec{r}\right|_{z=0} = \left.\vec{k}'\cdot\vec{r}\right|_{z=0} = \left.\vec{k}''\cdot\vec{r}\right|_{z=0} \implies k_x = k_x' = k_x'', \quad k_y = k_y' = k_y''$$

**證明三波向量共平面（Plane of Incidence, POI）** [▶ 16:08](https://youtu.be/IH2-cs994Uc?t=968)：計算三波向量之純量三重積：
$$\vec{k}\cdot\left(\vec{k}'\times\vec{k}''\right) = \begin{vmatrix} k_x & k_y & k_z \\ k_x' & k_y' & k_z' \\ k_x'' & k_y'' & k_z'' \end{vmatrix} = \begin{vmatrix} k_x & k_y & k_z \\ k_x & k_y & k_z' \\ k_x & k_y & k_z'' \end{vmatrix} = 0$$
因第一行與第二行各分量完全相同（成比例），行列式恆為零！故 $\vec{k}, \vec{k}', \vec{k}''$ 必共落於同一垂直切平面的平面內，稱為**入射平面（Plane of Incidence, POI）**。

旋轉切平面內之 $x, y$ 軸，選取 **POI 為 $xz$ 平面**（$+y$ 軸垂直黑板指入紙內），於是：
$$k_y = k_y' = k_y'' = 0$$

### 2.3 反射定律與司乃耳折射定律

[▶ 20:12](https://youtu.be/IH2-cs994Uc?t=1212) 設入射角 $\theta_1$、反射角 $\theta_1'$、折射角 $\theta_2$（均與法線 $z$ 軸之夾角）：

1. **反射定律**：由 $k_x = k_x'$ 得 $k\sin\theta_1 = k'\sin\theta_1'$；因入射與反射皆位於介質 1 中，$k = k' = \omega\sqrt{\varepsilon_1\mu_1}$，消去即得：
   $$\theta_1' = \theta_1$$
2. **折射定律（司乃耳定律，Snell's law）**：由 $k_x = k_x''$ 得 $k\sin\theta_1 = k''\sin\theta_2$；代入 $k = \omega\sqrt{\varepsilon_1\mu_1} = \frac{\omega}{c}n_1$ 與 $k'' = \omega\sqrt{\varepsilon_2\mu_2} = \frac{\omega}{c}n_2$，消去 $\frac{\omega}{c}$ 立得：
   $$n_1\sin\theta_1 = n_2\sin\theta_2$$

---

## 3. 振幅比與相對相位角：情況一（$\vec{E}_{\text{入}} \perp \text{POI}$）

[▶ 23:19](https://youtu.be/IH2-cs994Uc?t=1399)

由[第 108 集](108-polarization-of-em-waves.md)知，任意單頻均勻平面波皆可拆解為兩種互相正交的直線偏振之線性組合：
- **情況一**：電場偏振**垂直於入射平面（$\vec{E} \perp \text{POI}$）**（沿 $y$ 方向）；
- **情況二**：電場偏振**平行於入射平面（$\vec{E} \parallel \text{POI}$）**（躺於 $xz$ 平面內，留待下集）。

### 3.1 情況一（$\vec{E} \perp \text{POI}$）之兩條聯立邊界方程

[▶ 24:55](https://youtu.be/IH2-cs994Uc?t=1495)

- 由後見之明（為滿足界面連接條件），反射波與折射波之電場亦垂直於 POI（均沿 $+y$ 方向，即垂直指向黑板內）；
- 對應磁場 $\vec{B}$ 依橫波右手系（$\vec{E}\times\vec{B} \parallel \vec{k}$）落於 POI（$xz$ 平面）內；
- **重大特色**：三列波之電場完全平行於交界面（無垂直界面分量）。

1. **第一式（由法拉第連接條件 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$）** [▶ 27:27](https://youtu.be/IH2-cs994Uc?t=1647)：消去共同時間與空間相位因子以及單位向量 $\vec{e}_y$，直接得：
   $$E_{\text{入}0} + E_{\text{反}0} = E_{\text{折}0} \qquad \text{（第一式）}$$
2. **第二式（由安培連接條件 $\vec{H}_{1\parallel} = \vec{H}_{2\parallel}$，兩絕緣介質界面上無傳導面電流 $\vec{K}_f = \vec{0}$）** [▶ 28:57](https://youtu.be/IH2-cs994Uc?t=1737)：
   - 檢視各波 $\vec{H} = \frac{1}{\mu}\vec{B}$ 於 $x$ 軸（界面切向）投影之正負號（入射與折射波磁場切向同向，反射波磁場切向反向）：
     $$H_{\text{入}0}\cos\theta_1 - H_{\text{反}0}\cos\theta_1 = H_{\text{折}0}\cos\theta_2 \qquad \text{（第二式）}$$
3. **第三式（將 $H$ 轉化為 $E$）** [▶ 30:29](https://youtu.be/IH2-cs994Uc?t=1829)：
   - 在簡單絕緣介質中，$B = \frac{n}{c}E = \sqrt{\varepsilon\mu}\,E$，且 $H = \frac{B}{\mu}$，故得換算關係：
     $$H = \frac{\sqrt{\varepsilon\mu}}{\mu}E = \sqrt{\frac{\varepsilon}{\mu}}\,E$$
   - 分別對介質 1（入射、反射）與介質 2（折射）代入第二式，即得：
     $$\sqrt{\frac{\varepsilon_1}{\mu_1}}\left(E_{\text{入}0} - E_{\text{反}0}\right)\cos\theta_1 = \sqrt{\frac{\varepsilon_2}{\mu_2}}\,E_{\text{折}0}\cos\theta_2 \qquad \text{（第三式）}$$

- **下集預告** [▶ 32:30](https://youtu.be/IH2-cs994Uc?t=1950)：聯立第一式與第三式（將 $E_{\text{折}0} = E_{\text{入}0} + E_{\text{反}0}$ 代入第三式），即可解得複數振幅比 $\frac{E_{\text{反}0}}{E_{\text{入}0}}$ 與 $\frac{E_{\text{折}0}}{E_{\text{入}0}}$（在複數表示法下，這兩個比值不僅給出大小比，更同時包含**相對相位角**資訊！）。下週開課（第 110 集）將直接算出情況一答案，並續推情況二（$\vec{E} \parallel \text{POI}$）與其應用。

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」3-3 錄影逐字稿（whisper large-v3-turbo，36:20）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.3.3 整理。*
