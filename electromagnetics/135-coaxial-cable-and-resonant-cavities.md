---
course: 電磁學（三）
episode: 135
lecture: 12-2 同軸電纜和共振腔
date: 2021-12-17
video: https://www.youtube.com/watch?v=BUf-pfy9-os
notes: 135-coaxial-cable-and-resonant-cavities.md
---

← 上一集：[134（關於 TEM 型的行波）](134-tem-waves.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[136（共振腔中的 TM 振動模）](136-tm-modes-in-resonant-cavities.md) →

# 第 135 集：12-2 同軸電纜和共振腔

- **影片**：[中興大學物理系 電磁學(三)12-2同軸電纜和共振腔](https://www.youtube.com/watch?v=BUf-pfy9-os)（片長 `55:41`，上傳日期 `2021-12-17`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §9.5.3（同軸電纜之 TEM 解檢驗；同軸電纜 TM／TE 模與軸線型共振腔則為課外延伸，對應 Jackson *Classical Electrodynamics* §8.7）
- **主要內容**：驗證同軸電纜 TEM 解滿足馬克士威方程（示範無源高斯定律），接著討論同軸電纜亦支持之 **TM／TE 模**（因二重連通區間 $a < s < b$ 不含原點 $s = 0$，**必須保留第二類貝索函數 $N_n$**，並由 $2\times 2$ 行列式為零求得離散本徵值 $k_T$，故亦有色散與截止頻率）；後半堂正式轉入**共振腔（諧振腔）**，比較駐波與行波的核心差異（$\partial_z \ne i k_z$ 但 $\partial_z^2 = -k_z^2$ 仍成立），沿用橫向／縱向分解架構推導出駐波下以縱向場 $E_z, B_z$ 表達橫向場 $\vec{E}_T, \vec{B}_T$ 的通用關係式。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段安靜書寫板書期間 Whisper 產生靜默幻覺（如 `16:21`、`20:40–25:10`、`29:56–34:26`、`37:59–39:06`、`43:24–45:54`、`47:51–50:51`、`53:44` 之「中文字幕提供」「請不吝點讚訂閱」「謝謝觀看」「以上 AULT」等），但每段寫完後講者皆逐式覆核關鍵結構（含保留第二類貝索函數、行列式條件、對 $z$ 再微分一次以 $\partial_z^2 \to -k_z^2$ 取代、以及「多了 $\partial/\partial z$」之最終橫向場公式），推導鏈條完全無缺口。

---

## 一、同軸電纜 TEM 模檢驗與 TM／TE 模

### 1.1 驗證同軸電纜 TEM 解滿足馬克士威方程

[▶ 00:00](https://youtu.be/BUf-pfy9-os?t=0) 接續第 134 集，回復至**理想導體**材質。講者強調良好習慣：無論用什麼「取巧方法」（如借用靜電線電荷與靜磁線電流解）得到場解，最終都必須驗證其滿足四條無源馬克士威方程。

[▶ 01:36](https://youtu.be/BUf-pfy9-os?t=96) 承第 134 集，將常數 $\frac{\lambda}{2\pi\varepsilon}$ 與 $\frac{\mu I}{2\pi}$ 分別吸收為 $A$ 與 $A'$，同軸電纜（內半徑 $a$、外半徑 $b$）內之 TEM 場為：

$$\vec{E} = \frac{A}{s}e^{i\left(k_z z - \omega t\right)}\vec{e}_s, \qquad \vec{B} = \frac{A'}{s}e^{i\left(k_z z - \omega t\right)}\vec{e}_\varphi$$

於三維圓柱座標系 $\left(s,\varphi,z\right)$ 檢驗無源高斯定律 $\nabla\cdot\vec{E} = 0$（因 $E_\varphi = 0, E_z = 0$）：

$$\nabla\cdot\vec{E} = \frac{1}{s}\frac{\partial}{\partial s}\left(s E_s\right) = \frac{1}{s}\frac{\partial}{\partial s}\left(A e^{i\left(k_z z - \omega t\right)}\right) = 0 \qquad \checkmark$$

[▶ 03:07](https://youtu.be/BUf-pfy9-os?t=187) 其餘三條方程（$\nabla\cdot\vec{B} = 0$、法拉第定律、無源安培定律）留作學生自行檢驗；其中由法拉第定律與無源安培定律即可定出電場常數 $A$ 與磁場常數 $A'$ 之間的關係（$A' = \sqrt{\varepsilon\mu}\,A$，見第 134 集）。

### 1.2 同軸電纜的 TM 模：必須保留第二類貝索函數 $N_n$

[▶ 04:10](https://youtu.be/BUf-pfy9-os?t=250) 同軸電纜也是軸線型波導管（橫截面為**二重連通**環狀區域 $a < s < b$），除了 TEM 模之外，**同樣支持 TM 模與 TE 模**。其三部曲與中空波導管原則上完全相同，**唯一關鍵差異在第一部曲**：

[▶ 06:14](https://youtu.be/BUf-pfy9-os?t=374) 在平面極座標 $\left(s,\varphi\right)$ 下分離變數求解二維亥姆霍茲方程 $\nabla_T^2 W + k_T^2 W = 0$ 時，徑向方程（整數階貝索方程）有兩組線性獨立解：第一類貝索函數 $J_n\left(k_T s\right)$ 與第二類貝索函數（諾伊曼函數，Neumann function）$N_n\left(k_T s\right)$。
- 在實心／中空圓柱形波導管中，區域包含軸線 $s = 0$，因 $N_n\left(k_T s\right)$ 在 $s = 0$ 處發散而必須捨棄；
- **在同軸電纜中，場存在的區域為 $a < s < b$，根本不會碰到 $s = 0$**，故 $N_n\left(k_T s\right)$ 不發生發散，**必須保留**！

> 以下**不是逐字稿內容**，是依圓柱波導管分離變數（第 128 集）與講者於 [▶ 07:48](https://youtu.be/BUf-pfy9-os?t=468)–[▶ 10:58](https://youtu.be/BUf-pfy9-os?t=658) 口述 $D_n, G_n$ 係數與二階方陣行列式條件還原的板書式：

對 **TM 模**（$W = E_z$），分離變數通解之徑向部分為 $D_n J_n\left(k_T s\right) + G_n N_n\left(k_T s\right)$。套入第三部曲理想導體內、外壁主邊界條件 $\left.E_z\right|_{s=a} = 0$ 與 $\left.E_z\right|_{s=b} = 0$，寫成矩陣形式：

$$\begin{pmatrix} J_n\left(k_T a\right) & N_n\left(k_T a\right) \\ J_n\left(k_T b\right) & N_n\left(k_T b\right) \end{pmatrix}\begin{pmatrix} D_n \\ G_n \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$

欲求非零解（$D_n, G_n$ 不同時為 $0$），充要條件為係數矩陣行列式為零：

$$\det\begin{pmatrix} J_n\left(k_T a\right) & N_n\left(k_T a\right) \\ J_n\left(k_T b\right) & N_n\left(k_T b\right) \end{pmatrix} = J_n\left(k_T a\right)N_n\left(k_T b\right) - N_n\left(k_T a\right)J_n\left(k_T b\right) = 0$$

[▶ 09:51](https://youtu.be/BUf-pfy9-os?t=591)–[▶ 11:59](https://youtu.be/BUf-pfy9-os?t=719) 此超越方程數值求解雖較繁複，但原則上可解出離散本徵值 $k_{Tn}$（實為一組無窮多個根），代回色散關係：

$$k_z = \sqrt{k^2 - k_{Tn}^2} = \sqrt{\omega^2\varepsilon\mu - k_{Tn}^2}$$

由此立刻看出：**同軸電纜的 TM 模與中空波導管一樣，既有色散（$v_p = \omega/k_z$ 隨 $\omega$ 變動），也有截止頻率**（$\omega$ 過低將使 $k_z$ 為純虛數）——只有 TEM 模無色散、無截止頻率。

### 1.3 同軸電纜的 TE 模

[▶ 14:02](https://youtu.be/BUf-pfy9-os?t=842)–[▶ 19:26](https://youtu.be/BUf-pfy9-os?t=1166) 對 **TE 模**（$W = B_z$），同樣必須保留 $N_n\left(k_T s\right)$，差異在於第三部曲邊界條件為磁場法向（徑向）分量在內、外壁為零：$\left.B_s\right|_{s=a} = \left.B_s\right|_{s=b} = 0$。由第二部曲 $\vec{B}_T = \frac{i k_z}{k_T^2}\nabla_T B_z$（$k_T^2 \ne 0$）取徑向分量 $B_s = \frac{i k_z}{k_T^2}\frac{\partial B_z}{\partial s}$，透過連鎖律微分後得：

> 以下**不是逐字稿內容**，是依講者於 [▶ 17:54](https://youtu.be/BUf-pfy9-os?t=1074)–[▶ 19:26](https://youtu.be/BUf-pfy9-os?t=1166) 口述徑向偏微與連鎖律修改行列式條件還原的板書式：

$$\det\begin{pmatrix} J'_n\left(k_T a\right) & N'_n\left(k_T a\right) \\ J'_n\left(k_T b\right) & N'_n\left(k_T b\right) \end{pmatrix} = J'_n\left(k_T a\right)N'_n\left(k_T b\right) - N'_n\left(k_T a\right)J'_n\left(k_T b\right) = 0$$

同樣解出離散本徵值 $k_T$，故同軸電纜的 TE 模亦具色散與截止頻率。至此波導管專題告一段落。

---

## 二、共振腔（諧振腔）的物理功能與數學架構

[▶ 25:10](https://youtu.be/BUf-pfy9-os?t=1510) 進入新子題：**共振腔**（resonant cavity，亦稱**諧振腔**）。
- **物理用途**：利用**駐波**（standing wave）原理進行**選頻**（選出特定角頻率 $\omega$ 的單頻電磁波），選出後再設法耦合灌入波導管進行定向傳輸。
- **軸線與橫／縱向分解的意義轉變**：[▶ 26:44](https://youtu.be/BUf-pfy9-os?t=1604) 本課程仍考慮軸線型共振腔（橫截面可為矩形或正圓形，前後兩端加上理想導體蓋板封閉），並仍選定軸線為 $z$ 軸、將 $\vec{E}, \vec{B}, \nabla$ 拆解為橫向分量（$T$）與縱向分量（$z$）。**但須認清物理意義已不同**：
  - 在波導管中，$z$ 方向是行波傳播方向，橫向與縱向具有實質物理區別；
  - 在共振腔中，沒有沿軸線傳播的行波，**沿用 $z$ 軸分解與 TM／TE 名稱純粹是圖數學形式之方便**，以便重用波導管的推導框架。

---

## 三、駐波的橫向場與縱向場關係式推導

### 3.1 橫向／縱向分解後的法拉第定律與安培定律（第一式、第二式）

[▶ 34:26](https://youtu.be/BUf-pfy9-os?t=2066) 考慮時間依賴為單頻 $e^{-i\omega t}$ 的複數場，將 $\vec{E} = \vec{E}_T + E_z\vec{e}_z$、$\vec{B} = \vec{B}_T + B_z\vec{e}_z$ 與 $\nabla = \nabla_T + \vec{e}_z\frac{\partial}{\partial z}$ 代入法拉第定律 $\nabla\times\vec{E} = i\omega\vec{B}$ 與無源安培定律 $\nabla\times\vec{B} = -i\omega\varepsilon\mu\,\vec{E}$，拆解為縱向與橫向兩組方程。

> 以下**不是逐字稿內容**，是依第 123 集橫縱向分解結果與講者於 [▶ 35:57](https://youtu.be/BUf-pfy9-os?t=2157)–[▶ 37:29](https://youtu.be/BUf-pfy9-os?t=2249) 口述「左右同從左側取 $\vec{e}_z\times\left(\cdot\right)$」還原的板書第一式與第二式：

- 由法拉第定律橫向分量 $\vec{e}_z\times\dfrac{\partial\vec{E}_T}{\partial z} - \vec{e}_z\times\nabla_T E_z = i\omega\vec{B}_T$，等式兩側由左作外積 $\vec{e}_z\times\left(\cdot\right)$，利用 $\vec{e}_z\times\left(\vec{e}_z\times\vec{A}_T\right) = -\vec{A}_T$ 得**第一式**：
  $$\frac{\partial\vec{E}_T}{\partial z} = \nabla_T E_z - i\omega\left(\vec{e}_z\times\vec{B}_T\right) \tag{1}$$
- 同理，由無源安培定律橫向分量 $\vec{e}_z\times\dfrac{\partial\vec{B}_T}{\partial z} - \vec{e}_z\times\nabla_T B_z = -i\omega\varepsilon\mu\,\vec{E}_T$，由左作外積 $\vec{e}_z\times\left(\cdot\right)$ 得**第二式**：
  $$\frac{\partial\vec{B}_T}{\partial z} = \nabla_T B_z + i\omega\varepsilon\mu\left(\vec{e}_z\times\vec{E}_T\right) \tag{2}$$

### 3.2 行波與駐波的關鍵分水嶺：$\partial_z \ne i k_z$，但 $\partial_z^2 = -k_z^2$

[▶ 40:06](https://youtu.be/BUf-pfy9-os?t=2406) 至此皆與波導管相同，但下一步出現本質差異：
- **波導管（行波）**：$z, t$ 依賴為 $e^{i\left(k_z z - \omega t\right)}$，故一次偏微可直接代換 $\dfrac{\partial}{\partial z} \to i k_z$；
- **共振腔（駐波）**：$z$ 與 $t$ 變數分離，其 $z, t$ 依賴形如 $\left(C_1\cos k_z z + C_2\sin k_z z\right)e^{-i\omega t}$（取實部後時間因子 $\cos\omega t$ 獨立出來，節點位置 $z$ 不隨時間移動）。因此**不可將 $\dfrac{\partial}{\partial z}$ 盲目替換為 $i k_z$**（講者在黑板上劃大叉提醒切勿犯糊塗）！
- **解決之道**：[▶ 42:39](https://youtu.be/BUf-pfy9-os?t=2559) 駐波雖不滿足 $\partial_z = i k_z$，但對 $z$ 偏微**兩次**仍滿足：
  $$\frac{\partial^2}{\partial z^2} = -k_z^2$$

### 3.3 二次偏微消去耦合，求得駐波橫向場公式

[▶ 46:24](https://youtu.be/BUf-pfy9-os?t=2784) 將式 $(1)$ 與式 $(2)$ 兩側各自**再對 $z$ 偏微一次**，並把 $\dfrac{\partial^2}{\partial z^2}$ 置換為 $-k_z^2$，得到**第三式**與**第四式**：

$$-k_z^2\vec{E}_T = \frac{\partial}{\partial z}\nabla_T E_z - i\omega\left(\vec{e}_z\times\frac{\partial\vec{B}_T}{\partial z}\right) \tag{3}$$

$$-k_z^2\vec{B}_T = \frac{\partial}{\partial z}\nabla_T B_z + i\omega\varepsilon\mu\left(\vec{e}_z\times\frac{\partial\vec{E}_T}{\partial z}\right) \tag{4}$$

[▶ 50:51](https://youtu.be/BUf-pfy9-os?t=3051) 目標是將橫向場集中至左側、縱向場留於右側。將式 $(3)$ 移項並代入式 $(2)$ 中的 $\dfrac{\partial\vec{B}_T}{\partial z}$：

$$-k_z^2\vec{E}_T + i\omega\left(\vec{e}_z\times\left[\nabla_T B_z + i\omega\varepsilon\mu\left(\vec{e}_z\times\vec{E}_T\right)\right]\right) = \frac{\partial}{\partial z}\nabla_T E_z$$

利用 $i^2 = -1$、$\vec{e}_z\times\left(\vec{e}_z\times\vec{E}_T\right) = -\vec{E}_T$（負負得正）以及 $k^2 = \omega^2\varepsilon\mu$，展開後將 $i\omega\left(\vec{e}_z\times\nabla_T B_z\right)$ 移至右側：

$$\underbrace{\left(k^2 - k_z^2\right)}_{=\,k_T^2}\vec{E}_T = \frac{\partial}{\partial z}\nabla_T E_z - i\omega\left(\vec{e}_z\times\nabla_T B_z\right)$$

除以 $k_T^2$（$k_T^2 \ne 0$），並以完全對稱方式將式 $(1)$ 代入式 $(4)$ 求得 $\vec{B}_T$，最終得到**共振腔駐波之橫向場與縱向場通用關係式**：

$$\vec{E}_T = \frac{1}{k_T^2}\left[\frac{\partial}{\partial z}\nabla_T E_z - i\omega\left(\vec{e}_z\times\nabla_T B_z\right)\right]$$

$$\vec{B}_T = \frac{1}{k_T^2}\left[\frac{\partial}{\partial z}\nabla_T B_z + i\omega\varepsilon\mu\left(\vec{e}_z\times\nabla_T E_z\right)\right]$$

[▶ 54:14](https://youtu.be/BUf-pfy9-os?t=3254)–[▶ 55:15](https://youtu.be/BUf-pfy9-os?t=3315) **結構對照與自由度意義**：
- 與波導管行波公式相比，差別僅在於原本的 $i k_z$ 變為微分算符 $\dfrac{\partial}{\partial z}$（若退回行波 $\partial_z \to i k_z$，立即完全還原波導管公式！）。
- 此式再次凸顯獨立自由度僅為兩個純量縱向場（$E_z, B_z$），故仍可拆為兩組線性獨立解：
  - **TE 振動模**：$E_z = 0,\; B_z \ne 0$；
  - **TM 振動模**：$E_z \ne 0,\; B_z = 0$。
  （講者最後重申：在共振腔中 TE／TM 名稱主要為數學分類便利，已無行波「橫向於傳播方向」的實質物理意涵。）

---

## 四、本集重點總整理

| 主題 | 核心結論與公式 |
| :--- | :--- |
| 同軸電纜 TEM 檢驗 | $\vec{E} = \frac{A}{s}e^{i\left(k_z z - \omega t\right)}\vec{e}_s$ 直接滿足 $\nabla\cdot\vec{E} = \frac{1}{s}\partial_s\left(s E_s\right) = 0$；法拉第與安培定律定出 $A' = \sqrt{\varepsilon\mu}\,A$ |
| 同軸電纜 TM／TE 模 | 區間 $a < s < b$ 不含 $s = 0$，**須保留 $N_n\left(k_T s\right)$**；由 $2\times 2$ 邊界行列式（TM：$J_n, N_n$；TE：$J'_n, N'_n$）為零定出 $k_T$，兩者皆具色散與截止頻率 |
| 共振腔（諧振腔）駐波 | 選頻元件；雖 $\partial_z \ne i k_z$，但 $\partial_z^2 = -k_z^2$ 仍成立 |
| 駐波橫向場公式 | $\vec{E}_T = \dfrac{1}{k_T^2}\left[\dfrac{\partial}{\partial z}\nabla_T E_z - i\omega\left(\vec{e}_z\times\nabla_T B_z\right)\right]$，$\vec{B}_T = \dfrac{1}{k_T^2}\left[\dfrac{\partial}{\partial z}\nabla_T B_z + i\omega\varepsilon\mu\left(\vec{e}_z\times\nabla_T E_z\right)\right]$ |

---

## 五、待確認事項

無（本集所有推導與邊界條件、符號正負號皆與逐字稿及行波極限完全吻合；待第 136 集完稿後將補齊下一集導覽列連結）。

---

← 上一集：[134（關於 TEM 型的行波）](134-tem-waves.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[136（共振腔中的 TM 振動模）](136-tm-modes-in-resonant-cavities.md) →
