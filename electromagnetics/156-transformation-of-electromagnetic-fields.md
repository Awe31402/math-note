---
course: 電磁學（四）（中興大學物理系）
episode: 156
lecture: 電磁學（四）1-2 電磁場的變換性質
date: 2021-06-16（YouTube 上傳日）
video: https://youtu.be/n6X7Ve9t-tY
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §12.3.2（Ex. 12.14、Eqs. 12.109、12.112；Prob. 12.47）與 §12.3.3（pp. 553–565）。講者用 $x_4 = ict$ 記法（見第 155 集）
---

# 第 156 集 · 電磁學（四）1-2：電磁場的變換性質——$F' = AFA^{\mathrm{T}}$、平行／垂直分量的變換式、兩個不變量 $B^2 - E^2/c^2$ 與 $\vec{E}\cdot\vec{B}$、橫波條件的不變性、等速運動點電荷的電場（時變但非輻射）、近光速與低速兩個極限、Biot–Savart 近似 [▶ 影片](https://youtu.be/n6X7Ve9t-tY)

← 上一集：[155（電磁學規律的羅倫茲協變性）](155-lorentz-covariance-of-electromagnetism.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：（全系列最後一集）

> **課程**：電磁學（四）（Electromagnetism IV），國立中興大學物理學系 — 第 156 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（25:41，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §12.3.2–12.3.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：本集沒有靜音幻覺；板書的變換式字幕沒念出，依 Griffiths Eq. 12.109 補出並標明。聽錯的字：「轉置」→ 转质；「乘積」→ 成绩；「張量」→ 张亮／照亮；「反對稱」→ 反对层；「自洽性」→ 自下性；「秘訣」→ 秘据；「變換式」→ 变幻式；「$\epsilon_{\alpha\beta\mu\nu}$」→ Yαβμn；「$\vec{k}\cdot\vec{E}$」→ K dot 1；「$\frac{1}{\hbar}$」→ h分之一；「協變」→ 斜变；「靜止」→ 禁止；「從 S' 轉到 S」→ 从S' 转到S'；「點電荷」→ 点点和／点变和；「場點」→ 长点；「時變」→ 十变／十遍；「成反比」→ 程反比；「慣性系」→ 冠性鞋；「$\theta = \frac{\pi}{2}$」→ θ等于三分之二；「極限」→ 期限；「習題」→ 洗题；「第零階近似」→ 地零阶近似／地零接近似；「靜電場」→ 进电场；「不動時」→ 不动缩；「Biot–Savart 定律」→ Biosava定律；「穩恆電流」→ 吻恒电流／稳衡电流；「自洽」→ 自强；「代」→ 靠／套；「近似成立」→ 近似乘米；「取內一取外積」→ 一曲内一曲外极。

> $F_{\mu\nu}$ 是二階張量場，所以 $F'_{\mu\nu}\left(x'\right) = a_{\mu\alpha}a_{\nu\beta}F_{\alpha\beta}\left(x\right)$，寫成方陣是 $F' = AFA^{\mathrm{T}}$——硬算就好，沒有秘訣；反對稱張量變換後仍反對稱，可順便做自洽性檢驗。得到電磁場的變換式：**平行分量不變，垂直分量乘 $\gamma$ 並和另一個場混在一起**。由此有兩個 Lorentz 不變量：$F_{\mu\nu}F_{\mu\nu} \propto B^2 - E^2/c^2$，$\epsilon_{\alpha\beta\mu\nu}F_{\alpha\beta}F_{\mu\nu} \propto \vec{E}\cdot\vec{B}$。$\vec{k}\cdot\vec{E} = 0$、$\vec{k}\cdot\vec{B} = 0$ 這兩個**等式**在 Lorentz 變換下不變（講者先說「$\vec{k}\cdot\vec{E}$ 是不變量」，再更正），配合 $\vec{E}\cdot\vec{B}$ 不變：電磁波在一個慣性系是橫波，在所有慣性系都是橫波。特例：等速運動的點電荷，在它的靜止系只有靜電場，變換回實驗室得 $\vec{E} = \frac{q}{4\pi\epsilon_0}\frac{1 - \beta^2}{\left(1 - \beta^2\sin^2\theta\right)^{3/2}}\frac{\hat{R}}{R^2}$——時變（$t$ 藏在 $\vec{R} = \vec{r} - \vec{v}t$ 裡），但不是輻射場（$\propto 1/R^2$）。近光速：垂直方向極強、平行方向極弱，電力線集中在垂直平面。低速：電場 ≈ 靜電場，磁場 ≈ 把 $\vec{J} \to q\vec{v}$ 代入 Biot–Savart 定律——嚴格說代錯了（單一點電荷不是穩恆電流），但低速時誤差很小。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 場強張量的變換](#1-場強張量的變換)
- [2. 電磁場的變換式](#2-電磁場的變換式)
- [3. 兩個不變量與橫波條件](#3-兩個不變量與橫波條件)
- [4. 等速運動點電荷的電場](#4-等速運動點電荷的電場)
- [5. 兩個極限](#5-兩個極限)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與前後集數的連結](#7-與前後集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| $F' = AFA^{\mathrm{T}}$ | [▶ 00:00](https://youtu.be/n6X7Ve9t-tY?t=0) | §12.3.3、Prob. 12.50 |
| 變換式 | [▶ 05:13](https://youtu.be/n6X7Ve9t-tY?t=313) | Eq. 12.109 |
| 不變量 | [▶ 06:14](https://youtu.be/n6X7Ve9t-tY?t=374) | Prob. 12.47 |
| 橫波條件 | [▶ 09:18](https://youtu.be/n6X7Ve9t-tY?t=558) | — |
| 等速點電荷 | [▶ 11:56](https://youtu.be/n6X7Ve9t-tY?t=716) | Ex. 12.14、Eq. 12.112 |
| 極限、Biot–Savart | [▶ 19:07](https://youtu.be/n6X7Ve9t-tY?t=1147) | — |

---

## 1. 場強張量的變換

[▶ 00:00](https://youtu.be/n6X7Ve9t-tY?t=0)

**出發點**（[▶ 00:00](https://youtu.be/n6X7Ve9t-tY?t=0)–[▶ 00:31](https://youtu.be/n6X7Ve9t-tY?t=31)）：上一集看到 $\vec{E}$、$\vec{B}$ 是場強張量場 $F_{\mu\nu}$ 的六個獨立分量。$F_{\mu\nu}$ 是二階張量場，在 Lorentz 變換下照二階張量場的定義變換。

**Step 1：簡單的 Lorentz 變換**（[▶ 00:31](https://youtu.be/n6X7Ve9t-tY?t=31)–[▶ 01:36](https://youtu.be/n6X7Ve9t-tY?t=96)）：先看兩慣性系座標軸兩兩正平行（$x \parallel x'$、$y \parallel y'$、$z \parallel z'$）。描述 Lorentz 變換的四階方陣 $A = \left(a_{\mu\nu}\right)$ 是**正交方陣**，逆就是轉置。二階張量場的變換：

$$
F'_{\mu\nu}\left(x'\right) = a_{\mu\alpha}a_{\nu\beta}F_{\alpha\beta}\left(x\right)
$$

**Step 2：寫成方陣乘法**（[▶ 01:36](https://youtu.be/n6X7Ve9t-tY?t=96)–[▶ 02:38](https://youtu.be/n6X7Ve9t-tY?t=158)）：方陣乘法要「相鄰指標相同」，這裡 $a_{\nu\beta}$ 的指標位置不對；改寫成 $a_{\nu\beta} = \left(A^{\mathrm{T}}\right)_{\beta\nu}$，指標位置就對了：

$$
F' = AFA^{\mathrm{T}}
$$

**Step 3：硬算＋自洽性檢驗**（[▶ 02:38](https://youtu.be/n6X7Ve9t-tY?t=158)–[▶ 05:13](https://youtu.be/n6X7Ve9t-tY?t=313)）：把三個四階方陣乘出來，「沒有任何秘訣，也沒有什麼了不起的大道理，就是硬算」，交給大家耐著性子做。可以證明：二階對稱張量（場）變換後仍對稱，二階反對稱張量（場）變換後仍反對稱。所以算完順便檢查：
- 對角四個元素只要有一個不是零，一定算錯；
- 右上三角形的六個獨立分量，左下對應的必須是它們的負，否則一定算錯。

> 以下**不是逐字稿內容**：講者沒寫出 $A$，依第 155 集的記法（$S'$ 相對 $S$ 沿 $x$ 以 $v$ 運動，$\beta = v/c$）補出：
> $$A = \begin{pmatrix} \gamma & 0 & 0 & i\beta\gamma \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ -i\beta\gamma & 0 & 0 & \gamma \end{pmatrix}$$
> 它是正交方陣（$AA^{\mathrm{T}} = I$，因 $\gamma^2 - \beta^2\gamma^2 = 1$），$\det A = 1$。例：$F'_{14} = a_{1\alpha}a_{4\beta}F_{\alpha\beta} = \left(\gamma^2 - \beta^2\gamma^2\right)F_{14} = F_{14}$，所以 $E'_x = E_x$。

【課本補充】Griffiths Prob. 12.50：證明張量的對稱（反對稱）在 Lorentz 變換下保持。

---

## 2. 電磁場的變換式

[▶ 05:13](https://youtu.be/n6X7Ve9t-tY?t=313)

**從特殊到一般**（[▶ 05:13](https://youtu.be/n6X7Ve9t-tY?t=313)–[▶ 06:14](https://youtu.be/n6X7Ve9t-tY?t=374)）：算出的六個分量，就是座標軸兩兩正平行時電磁場的變換式。一般情況座標軸不必兩兩正平行：特殊情形的**第一分量其實是平行分量**（平行於兩慣性系相對速度的方向），第二、三分量是垂直分量。因為是**場**的變換，左邊是 $x'$、右邊是 $x$（同一時空點；懶人符號）。

> 以下**不是逐字稿內容**：板書式子字幕沒念出，依 Griffiths Eq. 12.109 寫成向量形式（$S'$ 相對 $S$ 以 $\vec{v}$ 運動）：
> $$\vec{E}'_\parallel = \vec{E}_\parallel,\qquad \vec{E}'_\perp = \gamma\left(\vec{E}_\perp + \vec{v}\times\vec{B}\right)$$
> $$\vec{B}'_\parallel = \vec{B}_\parallel,\qquad \vec{B}'_\perp = \gamma\left(\vec{B}_\perp - \frac{1}{c^2}\vec{v}\times\vec{E}\right)$$
> 反變換把 $\vec{v}$ 換成 $-\vec{v}$。平行分量不變，垂直分量乘 $\gamma$ 並和另一個場交織——正是上一集「電與磁在 Lorentz 變換下互相交織」的具體樣子。

---

## 3. 兩個不變量與橫波條件

[▶ 06:14](https://youtu.be/n6X7Ve9t-tY?t=374)

**不變量一：$B^2 - E^2/c^2$**（[▶ 06:14](https://youtu.be/n6X7Ve9t-tY?t=374)–[▶ 07:15](https://youtu.be/n6X7Ve9t-tY?t=435)）：兩種證法。
1. 把變換式代進去硬算，用 $E^2 = E_\parallel^2 + E_\perp^2$、$B^2 = B_\parallel^2 + B_\perp^2$。
2. 聰明的算法：$F_{\mu\nu}$ 是二階張量場，所以 $F_{\mu\nu}F_{\mu\nu}$（所有指標求和掉）是純量場，直接從這裡驗證最快。

> 以下**不是逐字稿內容**，是依第 155 集的 $F_{\mu\nu}$ 推論的：$F_{\mu\nu}F_{\mu\nu} = 2\sum_{i<j}F_{ij}^2 + 2\sum_jF_{j4}^2 = 2B^2 + 2\left(-\frac{i}{c}\right)^2E^2 = 2\left(B^2 - \frac{E^2}{c^2}\right)$。

**不變量二：$\vec{E}\cdot\vec{B}$**（[▶ 07:15](https://youtu.be/n6X7Ve9t-tY?t=435)–[▶ 09:18](https://youtu.be/n6X7Ve9t-tY?t=558)）：
1. 代變換式：取內積時交叉項為什麼不見了？仔細看，有兩組交叉項的內積各為零，乘 $\gamma^2$ 後只有兩項存活；其中一項要會處理（向量三重積），再用 $\gamma^2 = \frac{1}{1 - v^2/c^2}$，就驗算出它不變。
2. 另一方法：先證明 $\epsilon_{\alpha\beta\mu\nu}$（四維 Levi-Civita 符號）是**四階張量**（簡單習題，「這不是我說了算」），則 $\epsilon_{\alpha\beta\mu\nu}F_{\alpha\beta}F_{\mu\nu}$ 所有指標都求和掉，是純量場；代入 $F$ 的表示式就得證。

> 以下**不是逐字稿內容**，是推論的兩個驗算：
> - 方法 1：$\vec{E}'\cdot\vec{B}' = \vec{E}_\parallel\cdot\vec{B}_\parallel + \gamma^2\left(\vec{E}_\perp + \vec{v}\times\vec{B}\right)\cdot\left(\vec{B}_\perp - \frac{1}{c^2}\vec{v}\times\vec{E}\right)$。$\vec{E}_\perp\cdot\left(\vec{v}\times\vec{E}\right) = 0$、$\left(\vec{v}\times\vec{B}\right)\cdot\vec{B}_\perp = 0$；存活的是 $\vec{E}_\perp\cdot\vec{B}_\perp$ 與 $-\frac{1}{c^2}\left(\vec{v}\times\vec{B}\right)\cdot\left(\vec{v}\times\vec{E}\right) = -\frac{v^2}{c^2}\vec{B}_\perp\cdot\vec{E}_\perp$（要會處理的那一項）。所以 $\gamma^2\left(1 - \frac{v^2}{c^2}\right)\vec{E}_\perp\cdot\vec{B}_\perp = \vec{E}_\perp\cdot\vec{B}_\perp$，總和不變。
> - 方法 2：$\epsilon_{\alpha\beta\mu\nu}F_{\alpha\beta}F_{\mu\nu} = 8\left(F_{12}F_{34} + F_{13}F_{42} + F_{14}F_{23}\right) = 8\left(-\frac{i}{c}\right)\left(-B_3E_3 - B_2E_2 - B_1E_1\right) \propto \vec{E}\cdot\vec{B}$。

**橫波條件**（[▶ 09:18](https://youtu.be/n6X7Ve9t-tY?t=558)–[▶ 11:56](https://youtu.be/n6X7Ve9t-tY?t=716)）：$\vec{k}$ 是電磁學（三）講電磁波時的波向量。要用光量子理論：$\vec{k} = \frac{1}{\hbar}\vec{p}$，光子動量是四維動量的前三分量，可寫成協變形式。講者先說要證明 $\vec{k}\cdot\vec{E}$、$\vec{k}\cdot\vec{B}$ 是不變量，隨即更正：「我這樣寫不對，它們不是不變量」，它們（寫成協變形式後）是一階張量場（向量場）；要證明的是 **$\vec{k}\cdot\vec{E} = 0$、$\vec{k}\cdot\vec{B} = 0$ 這兩個等式**在 Lorentz 變換下不變。再配合 $\vec{E}\cdot\vec{B}$ 是純量場，結論：**電磁波的橫波條件在 Lorentz 變換下不變**——在某慣性系觀察電磁波在全空間傳播是橫波，換到任何其他慣性系觀察也是橫波。

> 以下**不是逐字稿內容**，是依第 155 集記法推論的協變寫法：四維波向量 $k_\mu = \left(\vec{k}, \frac{i\omega}{c}\right)$。$k_\nu F_{\mu\nu} = 0$ 的第四分量是 $k_jF_{4j} = \frac{i}{c}\vec{k}\cdot\vec{E} = 0$；前三分量是 $\vec{k}\times\vec{B} + \frac{\omega}{c^2}\vec{E} = \vec{0}$（平面波的 Maxwell 方程，正負號依慣例）。等式兩邊都是四維向量場，所以在所有慣性系成立；$\vec{k}\cdot\vec{B} = 0$ 則由對偶張量 $\epsilon_{\mu\nu\alpha\beta}F_{\alpha\beta}$ 的同樣式子得到。

---

## 4. 等速運動點電荷的電場

[▶ 11:56](https://youtu.be/n6X7Ve9t-tY?t=716)

**問題**（[▶ 11:56](https://youtu.be/n6X7Ve9t-tY?t=716)–[▶ 12:59](https://youtu.be/n6X7Ve9t-tY?t=779)）：電荷 $q$ 的點電荷相對慣性系 $S$ 等速運動。它的電場不會是靜電場；但沒有加速度，也不是輻射場。

**Step 1：選慣性系**（[▶ 12:59](https://youtu.be/n6X7Ve9t-tY?t=779)–[▶ 14:33](https://youtu.be/n6X7Ve9t-tY?t=873)）：點電荷沿 $S$ 的 $x$ 軸等速運動。點電荷為什麼有靜止系？因為至今發現的帶電粒子（基本或複合），只要電量不為零，靜止質量都大於零，相對任何慣性系都以次光速運動。選它的靜止系為 $S'$，座標軸兩兩正平行。在 $S'$ 中點電荷靜止：**磁場處處為零**，電場是靜電場：

$$
\vec{E}'\left(\vec{r}'\right) = \frac{q}{4\pi\epsilon_0}\frac{\vec{r}'}{r'^3},\qquad \vec{B}' = \vec{0}
$$

**Step 2：變換回 $S$**（[▶ 14:33](https://youtu.be/n6X7Ve9t-tY?t=873)–[▶ 16:05](https://youtu.be/n6X7Ve9t-tY?t=965)）：用上一節的變換式（從 $S'$ 轉到 $S$），電場分平行（$x$）、垂直（$y$、$z$）分量做。別忘了座標變數也要轉回 $S$ 的 $x, y, z$：$x' = \gamma\left(x - vt\right)$、$y' = y$、$z' = z$。為什麼不用 $t'$？因為在 $S'$ 中是靜電場，與 $t'$ 無關。

> 以下**不是逐字稿內容**，是依反變換（$\vec{B}' = \vec{0}$）推論的中間式：$E_x = E'_x$、$E_{y,z} = \gamma E'_{y,z}$，所以
> $$\vec{E} = \frac{q}{4\pi\epsilon_0}\frac{\gamma\left[\left(x - vt\right)\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z\right]}{\left[\gamma^2\left(x - vt\right)^2 + y^2 + z^2\right]^{3/2}}$$

**Step 3：整理**（[▶ 16:05](https://youtu.be/n6X7Ve9t-tY?t=965)–[▶ 18:06](https://youtu.be/n6X7Ve9t-tY?t=1086)）：已經是答案，但不夠清楚。定義（都相對 $S$）：$t = 0$ 時點電荷在原點；$\vec{r}$ 是 $t$ 時刻場點相對原點的位置向量；

$$
\vec{R} \equiv \vec{r} - \vec{v}t
$$

是場點相對「那一瞬間點電荷所在位置」的位置向量。$\vec{R}$ 也分平行、垂直分量，$R^2 = R_\parallel^2 + R_\perp^2$；$\theta$ 是 $\vec{R}$ 與 $x$ 軸的夾角，$R_\perp = R\sin\theta$。代入整理：

$$
\vec{E}\left(\vec{r}, t\right) = \frac{q}{4\pi\epsilon_0}\frac{1 - \beta^2}{\left(1 - \beta^2\sin^2\theta\right)^{3/2}}\frac{\hat{R}}{R^2}
$$

要磁場，就代入磁場的變換式，取一次外積就得到。

> 以下**不是逐字稿內容**，是推論的最後一步：分母 $\gamma^2R_\parallel^2 + R_\perp^2 = \gamma^2\left(R^2 - \beta^2R^2\sin^2\theta\right)$，所以 $\frac{\gamma\vec{R}}{\gamma^3R^3\left(1 - \beta^2\sin^2\theta\right)^{3/2}} = \frac{1 - \beta^2}{\left(1 - \beta^2\sin^2\theta\right)^{3/2}}\frac{\vec{R}}{R^3}$。磁場：$\vec{B} = \gamma\frac{1}{c^2}\vec{v}\times\vec{E}' = \frac{1}{c^2}\vec{v}\times\vec{E}$（只有垂直分量有貢獻）。與 Griffiths Ex. 12.14 及 Eq. 12.112 前的 $\vec{B} = \frac{1}{c^2}\vec{v}\times\vec{E}$ 相同，也與第 150–151 集用 Liénard–Wiechert 勢算出的速度場一致。

**分析：時變但非輻射**（[▶ 18:06](https://youtu.be/n6X7Ve9t-tY?t=1086)–[▶ 19:07](https://youtu.be/n6X7Ve9t-tY?t=1147)）：這個電場是**時變**的。別弄糊塗：表示式裡看不到 $t$，但 $t$ 藏在 $\vec{R} = \vec{r} - \vec{v}t$ 裡，$\vec{R}$ 本身與 $R^3$ 都和 $t$ 有關。所以等速運動點電荷的電場不是靜電場，是時變電場；但與 $R^2$ 成反比，**不是輻射場**（輻射場與 $R$ 的一次方成反比）。

---

## 5. 兩個極限

[▶ 19:07](https://youtu.be/n6X7Ve9t-tY?t=1147)

**極限一：近光速**（[▶ 19:07](https://youtu.be/n6X7Ve9t-tY?t=1147)–[▶ 21:42](https://youtu.be/n6X7Ve9t-tY?t=1302)）：$v$ 只比光速少一點點，$\beta \to 1$。平行分量是平行於 $\vec{v}$ 的分量（$\theta = 0$），垂直分量對應 $\theta = \frac{\pi}{2}$：

$$
E_\perp = \frac{q}{4\pi\epsilon_0R^2}\frac{1}{\sqrt{1 - \beta^2}},\qquad E_\parallel = \frac{q}{4\pi\epsilon_0R^2}\left(1 - \beta^2\right)
$$

- 垂直：分母 $\sqrt{1 - \beta^2}$ 是比零大一點點的正數，強度比相對靜止點電荷的靜電場**強很多**；
- 平行：$1 - \beta^2$ 在分子，強度比靜電場**弱很多**。

所以畫電力線的話，電力線集中在垂直方向上（像被壓扁成一張餅）。

**普通速度**（[▶ 21:42](https://youtu.be/n6X7Ve9t-tY?t=1302)–[▶ 22:45](https://youtu.be/n6X7Ve9t-tY?t=1365)）：$v$ 沒有很接近光速，仍然是垂直分量比較強、平行分量比較弱。怎麼看？給學生的簡單習題。

> 以下**不是逐字稿內容**，是推論的答案：同一 $R$ 下 $\frac{E_\perp}{E_\parallel} = \frac{1}{\left(1 - \beta^2\right)^{3/2}} = \gamma^3 > 1$，只要 $v \neq 0$ 就成立；而且 $E\left(\theta\right)$ 的因子 $\left(1 - \beta^2\sin^2\theta\right)^{-3/2}$ 隨 $\theta$ 從 0 到 $\frac{\pi}{2}$ 單調增加。

**極限二：低速**（[▶ 22:45](https://youtu.be/n6X7Ve9t-tY?t=1365)–[▶ 23:46](https://youtu.be/n6X7Ve9t-tY?t=1426)）：$v$ 非常慢但不是零（$v \ll c$）。直接做第零階近似（還可加一階、二階修正）：電場 ≈ 相對靜止時的靜電場。有意思的是磁場：代入磁場變換式，第零階近似：

$$
\vec{E} \approx \frac{q}{4\pi\epsilon_0}\frac{\hat{R}}{R^2},\qquad \vec{B} \approx \frac{1}{c^2}\vec{v}\times\vec{E} = \frac{\mu_0}{4\pi}\frac{q\vec{v}\times\hat{R}}{R^2}
$$

**Biot–Savart 的提醒**（[▶ 23:46](https://youtu.be/n6X7Ve9t-tY?t=1426)–[▶ 25:21](https://youtu.be/n6X7Ve9t-tY?t=1521)）：電磁學（二）講 Biot–Savart 定律時說過：靜磁學 Biot–Savart 定律裡的 $\vec{J}$ 必須是**穩恆電流**才自洽。空間中只有一個點電荷在運動，流出的電流不可能是穩恆電流；糊裡糊塗把 $\vec{J}$ 硬代成 $q\vec{v}$，得到的 $\vec{B}$ 是錯的——以前警告過。但在 $v \ll c$ 的極限下，這樣代雖然錯了，誤差很小：Biot–Savart 定律近似成立、可以用。所以 $\vec{J}$ 代 $q\vec{v}$，只有 $v$ 遠低於光速才可以，得到的是近似正確的答案。

講完這個特例，本節課結束（[▶ 25:21](https://youtu.be/n6X7Ve9t-tY?t=1521)）。

【課本補充】Griffiths Eq. 12.112 給出等速點電荷的完整磁場；在 $v^2 \ll c^2$ 時它化為 $\frac{\mu_0}{4\pi}q\frac{\vec{v}\times\hat{R}}{R^2}$，課本說這正是把 Biot–Savart 定律「天真地」套到點電荷（Eq. 5.43）得到的結果。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 張量變換 | $F' = AFA^{\mathrm{T}}$ | $a_{\nu\beta} = \left(A^{\mathrm{T}}\right)_{\beta\nu}$ |
| 自洽性檢驗 | 對角為零、反對稱 | 反對稱在變換下保持 |
| 場變換 | $\vec{E}'_\parallel = \vec{E}_\parallel$，$\vec{E}'_\perp = \gamma\left(\vec{E}_\perp + \vec{v}\times\vec{B}\right)$ | 平行不變 |
| | $\vec{B}'_\parallel = \vec{B}_\parallel$，$\vec{B}'_\perp = \gamma\left(\vec{B}_\perp - \frac{1}{c^2}\vec{v}\times\vec{E}\right)$ | 垂直乘 $\gamma$ 並交織 |
| 不變量一 | $B^2 - E^2/c^2$ | $F_{\mu\nu}F_{\mu\nu}$ 是純量 |
| 不變量二 | $\vec{E}\cdot\vec{B}$ | $\epsilon_{\alpha\beta\mu\nu}F_{\alpha\beta}F_{\mu\nu}$ 是純量 |
| 橫波 | $\vec{k}\cdot\vec{E} = 0$、$\vec{k}\cdot\vec{B} = 0$ 在所有慣性系成立 | 等式不變，不是 $\vec{k}\cdot\vec{E}$ 不變 |
| 等速點電荷 | $\vec{E} = \frac{q}{4\pi\epsilon_0}\frac{1 - \beta^2}{\left(1 - \beta^2\sin^2\theta\right)^{3/2}}\frac{\hat{R}}{R^2}$，$\vec{B} = \frac{1}{c^2}\vec{v}\times\vec{E}$ | 靜止系只有靜電場 |
| 時變非輻射 | $\vec{R} = \vec{r} - \vec{v}t$；$\propto 1/R^2$ | $t$ 藏在 $\vec{R}$ 裡 |
| 近光速 | $E_\perp \propto \gamma$，$E_\parallel \propto 1/\gamma^2$ | 電力線集中在垂直平面 |
| 低速 | $\vec{B} \approx \frac{\mu_0}{4\pi}\frac{q\vec{v}\times\hat{R}}{R^2}$ | Biot–Savart 只近似成立 |

---

## 7. 與前後集數的連結

| 本集觀念 | 相關集數 |
|---|---|
| $F_{\mu\nu}$、$x_4 = ict$ 記法 | 第 155 集 |
| 等速點電荷的速度場 | 第 150–152 集（由 Liénard–Wiechert 勢得到同一結果） |
| 橫波條件 | 電磁學（三）電磁波各集 |
| Biot–Savart 定律與穩恆電流 | 電磁學（二）靜磁學各集 |
| 全系列 | 本集是播放清單最後一集 |

---

## 附：本集一句話總結

> **$F_{\mu\nu}$ 照二階張量變換（$F' = AFA^{\mathrm{T}}$），所以電磁場平行分量不變、垂直分量乘 $\gamma$ 並與另一個場交織，$B^2 - E^2/c^2$ 與 $\vec{E}\cdot\vec{B}$ 是不變量，橫波在所有慣性系都是橫波；把靜止點電荷的靜電場變換到實驗室，得到時變但非輻射的 $\frac{1 - \beta^2}{\left(1 - \beta^2\sin^2\theta\right)^{3/2}}\frac{\hat{R}}{R^2}$：近光速時電力線壓成垂直的一張餅，低速時磁場回到只近似成立的點電荷 Biot–Savart 定律。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（四）」1-2 錄影逐字稿（whisper large-v3-turbo，25:41）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §12.3.2–12.3.3 整理。*
