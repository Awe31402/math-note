---
course: 理論力學（一）（中興大學物理系，林立）
episode: 5
lecture: 2-1（數學工具：一般正交座標系）
date: —
video: https://youtu.be/HvCwfiioqhc
notes: 課本 `Thornton & Marion` Appendix F (pp. 617–620)；一般正交座標系度規、幾何法／純代數法、線段元、體積元與面積元為課堂核心推導
---

# 第 5 集 · 2-1：一般正交座標系、度規求法與線／面／體積元 [▶ 影片](https://youtu.be/HvCwfiioqhc)

← 上一集：[04](04-triple-product-and-general-coordinates.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-plane-polar-coordinates-and-angular-velocity.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 5 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（53:06，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）Appendix F, pp. 617–620
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「度規」聽成「度歸／度规」、「充要條件」聽成「沖藥／沖要條件」、「歸一正交基底」聽成「歸一正交基地」、「常向量」聽成「長相量／長向量」、「經度／緯度／子午線」聽成「精度／尾度／子五線」、「$\phi$」聽成「P／C／V／費／非」、「$h_r, h_\theta, h_\phi$」聽成「H2／hθ／HV／Hc」、「$\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$」聽成「E2／ER／以θ／EC／1 2」、「線段元」聽成「線轉圓」、「體積元」聽成「體積源」、「$dr$」聽成「第2／底2」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `21:35–23:01`、`37:18–40:11` 與 `48:23–48:52` 為擦黑板／換板空檔，字幕出現雜訊幻覺，略過。

> 這一集承接上一集的一般三維座標系，正式聚焦於本課程實際使用的**三維一般正交座標系**：先給出正交座標系成立的充要條件與右手性約定，對比最簡單的直角座標系與球座標系、圓柱座標系，接著分別示範求度規 $h_i$ 與局部單位向量 $\vec{e}_{q_i}$ 的**畫圖法（幾何法）**與**純代數法**（以球座標系為例），最後推導一般正交座標系中做積分必備的**線段元 $d\vec{r}$、體積元 $d\mathrm{vol}$ 與三個面積元 $d\vec{a}_{q_1}, d\vec{a}_{q_2}, d\vec{a}_{q_3}$**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：一般曲線座標系的軸、度規與局部基底](#1-複習一般曲線座標系的軸度規與局部基底)
- [2. 三維一般正交座標系的充要條件與右手性](#2-三維一般正交座標系的充要條件與右手性)
- [3. 三種常見正交座標系對比](#3-三種常見正交座標系對比)
  - [3.1 直角座標系的重大特色](#31-直角座標系的重大特色)
  - [3.2 球座標系（Spherical Coordinates）的定義與經緯度直覺](#32-球座標系spherical-coordinates的定義與經緯度直覺)
  - [3.3 圓柱座標系（Cylindrical Coordinates，課後練習）](#33-圓柱座標系cylindrical-coordinates課後練習)
- [4. 求度規的方法一：畫圖法（幾何法，以球座標為例）](#4-求度規的方法一畫圖法幾何法以球座標為例)
  - [4.1 求 $h_r$](#41-求-h_r)
  - [4.2 求 $h_\theta$](#42-求-h_theta)
  - [4.3 求 $h_\phi$ 與局部基底的方向變化](#43-求-h_phi-與局部基底的方向變化)
- [5. 求度規與單位向量的方法二：純代數法（以球座標為例）](#5-求度規與單位向量的方法二純代數法以球座標為例)
  - [5.1 以直角分量寫出位置向量](#51-以直角分量寫出位置向量)
  - [5.2 純代數求 $h_r$ 與單位向量 $\vec{e}_r$](#52-純代數求-h_r-與單位向量-vece_r)
  - [5.3 純代數求 $h_\theta$ 與單位向量 $\vec{e}_\theta$](#53-純代數求-h_theta-與單位向量-vece_theta)
- [6. 一般正交座標系的線段元、體積元與面積元](#6-一般正交座標系的線段元體積元與面積元)
  - [6.1 線段元 $d\vec{r}$](#61-線段元-dvecr)
  - [6.2 體積元 $d\mathrm{vol}$](#62-體積元-dmathrmvol)
  - [6.3 三個面積元 $d\vec{a}_{q_1}, d\vec{a}_{q_2}, d\vec{a}_{q_3}$](#63-三個面積元-dveca_q_1-dveca_q_2-dveca_q_3)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習一般座標系之切向量、度規 $h_i$ 與位置相依性 | [▶ 00:00](https://youtu.be/HvCwfiioqhc?t=0) | 承接第 04 集（1-3） |
| 一般正交座標系的充要條件與右手性約定 | [▶ 02:41](https://youtu.be/HvCwfiioqhc?t=161) | 課堂系統推導 |
| 直角座標系特質、球座標系定義與圓柱座標系習題 | [▶ 06:14](https://youtu.be/HvCwfiioqhc?t=374) | Appendix F §§F.1–F.3 (pp. 617–620) |
| 畫圖法（幾何法）求球座標度規 $h_r, h_\theta, h_\phi$ | [▶ 10:54](https://youtu.be/HvCwfiioqhc?t=654) | Appendix F §F.3 Fig. F-4 (p. 619) |
| 純代數法求球座標度規與單位向量 $\vec{e}_r, \vec{e}_\theta$ | [▶ 23:33](https://youtu.be/HvCwfiioqhc?t=1413) | Appendix F Eq. (F.13) (p. 619) |
| 一般正交座標系線段元 $d\vec{r}$ 與體積元 $d\mathrm{vol}$ | [▶ 40:12](https://youtu.be/HvCwfiioqhc?t=2412) | Appendix F Eqs. (F.7)–(F.8), (F.15)–(F.16) |
| 一般正交座標系三個面積元 $d\vec{a}_{q_1}, d\vec{a}_{q_2}, d\vec{a}_{q_3}$ | [▶ 48:53](https://youtu.be/HvCwfiioqhc?t=2933) | Appendix F Figs. F-2, F-4 (pp. 618–619) |

---

## 1. 複習：一般曲線座標系的軸、度規與局部基底

[▶ 00:00](https://youtu.be/HvCwfiioqhc?t=0)

先回顧上一集建立的三維一般座標系 $\left(q_1, q_2, q_3\right)$：

- **如何找 $q_1$ 軸（或與 $q_1$ 軸平行的曲線）的方向？** 保持 $q_2, q_3$ 不變、只讓 $q_1$ 變動，位置向量 $\vec{r}\left(q_1, q_2, q_3\right)$ 對 $q_1$ 的偏導數即給出該點處沿 $q_1$ 曲線的切線方向。
- **度規（scale factor / metric factor）$h_i$ 與單位向量 $\vec{e}_{q_i}$**：由於偏導數向量的長度未必等於 $1$，將其拆為「正實數長度 × 單位向量」：

$$
\left.\frac{\partial \vec{r}}{\partial q_1}\right|_{q_2, q_3} = h_1 \vec{e}_{q_1}, \qquad
\left.\frac{\partial \vec{r}}{\partial q_2}\right|_{q_3, q_1} = h_2 \vec{e}_{q_2}, \qquad
\left.\frac{\partial \vec{r}}{\partial q_3}\right|_{q_1, q_2} = h_3 \vec{e}_{q_3}
$$

其中 $h_i = \left|\left.\frac{\partial \vec{r}}{\partial q_i}\right|_{\text{其餘固定}}\right| > 0$ 稱為第 $i$ 個方向的**度規**。
- **曲線座標系的關鍵特性**（[▶ 01:07](https://youtu.be/HvCwfiioqhc?t=67)）：因為 $q_1, q_2, q_3$ 軸一般都是彎曲的線（曲線座標系，curvilinear coordinate system），在空間中不同點處切線方向不同，因此一般而言：
  - 三個度規 $h_1, h_2, h_3$ 都是 $\left(q_1, q_2, q_3\right)$ 的函數；
  - 三個單位向量 $\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$ 雖然長度恆為 $1$，但**方向會隨空間點改變**，故也是 $\left(q_1, q_2, q_3\right)$ 的向量函數。

---

## 2. 三維一般正交座標系的充要條件與右手性

[▶ 02:41](https://youtu.be/HvCwfiioqhc?t=161)

本課程後續一律只使用**正交座標系（orthogonal coordinate system）**，理由很直接：**用起來方便**。

### 充要條件（與一般座標系對比）

- **上一集（一般座標系）的充要條件**：在空間任一點上，$\left.\frac{\partial \vec{r}}{\partial q_1}\right|_{q_2, q_3}$、$\left.\frac{\partial \vec{r}}{\partial q_2}\right|_{q_3, q_1}$、$\left.\frac{\partial \vec{r}}{\partial q_3}\right|_{q_1, q_2}$ 三個向量**線性獨立**（能構成該點的基底）。
- **本集（一般正交座標系）的充要條件**：在空間任一點上，

$$
\left.\frac{\partial \vec{r}}{\partial q_1}\right|_{q_2, q_3}, \quad \left.\frac{\partial \vec{r}}{\partial q_2}\right|_{q_3, q_1}, \quad \left.\frac{\partial \vec{r}}{\partial q_3}\right|_{q_1, q_2} \quad \text{均為非零向量，且兩兩相互正交。}
$$

滿足此條件時，三個單位向量 $\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$ 在空間任一點上自動形成一組**歸一正交基底（orthonormal basis）**：

$$
\vec{e}_{q_i} \cdot \vec{e}_{q_j} = \delta_{ij}
$$

### 右手性（Right-Handed）約定

[▶ 04:44](https://youtu.be/HvCwfiioqhc?t=284)

依物理與數學的慣例，我們進一步要求座標變數的排序 $\left(q_1, q_2, q_3\right)$ 使局部基底在每一點都滿足**右手性**：

$$
\vec{e}_{q_1} \times \vec{e}_{q_2} \cdot \vec{e}_{q_3} = +1
$$

（若為左手性則三重積等於 $-1$。）右手性等價於下列循環外積關係（[▶ 43:20](https://youtu.be/HvCwfiioqhc?t=2600)）：

$$
\vec{e}_{q_1} \times \vec{e}_{q_2} = \vec{e}_{q_3}, \qquad \vec{e}_{q_2} \times \vec{e}_{q_3} = \vec{e}_{q_1}, \qquad \vec{e}_{q_3} \times \vec{e}_{q_1} = \vec{e}_{q_2}
$$

> 注意：即使已經要求「正交」，一般正交座標系的度規 $h_1, h_2, h_3$ 與單位向量 $\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$ **仍然全部都是 $\left(q_1, q_2, q_3\right)$ 的函數**。

---

## 3. 三種常見正交座標系對比

### 3.1 直角座標系的重大特色

[▶ 06:14](https://youtu.be/HvCwfiioqhc?t=374)

在所有三維正交座標系之中，**直角座標系（Cartesian coordinates）** $q_1 = x_1 = x$、$q_2 = x_2 = y$、$q_3 = x_3 = z$ 擁有兩大極度簡化的特質（黑板紅框標示）：

1. **三個度規皆為常數且等於 $1$**：
   $$
   h_1 = h_2 = h_3 = 1 \quad \text{（常數，不隨空間位置變化）}
   $$
2. **三個單位向量皆為常向量（constant vectors）**：
   $$
   \vec{e}_1, \vec{e}_2, \vec{e}_3 \text{（或 } \vec{e}_x, \vec{e}_y, \vec{e}_z\text{）在空間各點的方向完全相同，對任何座標偏微皆為 } \vec{0}\text{。}
   $$
   理由：直角座標系的三條座標軸都是直線，切線方向處處不變。這正是直角座標系比其他曲線正交座標系簡單許多的根本原因。

### 3.2 球座標系（Spherical Coordinates）的定義與經緯度直覺

[▶ 08:50](https://youtu.be/HvCwfiioqhc?t=530)

球座標系的三個座標變數相對於直角座標系定義為（配合黑板圖示與 [▶ 25:06](https://youtu.be/HvCwfiioqhc?t=1506)）：

$$
\begin{cases}
q_1 = r = \sqrt{x^2 + y^2 + z^2}, \\[4pt]
q_2 = \theta = \tan^{-1}\!\left(\dfrac{\sqrt{x^2 + y^2}}{z}\right), \\[6pt]
q_3 = \phi = \tan^{-1}\!\left(\dfrac{y}{x}\right).
\end{cases}
$$

【口頭】直觀的地球經緯度類比（[▶ 09:51](https://youtu.be/HvCwfiioqhc?t=591)）：想像原點是地球球心、$z$ 軸（$x_3$ 軸）指向北極、$xy$ 平面（$x_1 x_2$ 平面）是赤道面：
- $r$：空間點到球心（原點）的距離（$r \ge 0$）；
- $\theta$：位置向量 $\vec{r}$ 與 $z$ 軸的夾角（極角，$0 \le \theta \le \pi$），對北半球而言就是 **$90^\circ - \text{緯度}$**；
- $\phi$：該點投影至 $xy$ 平面後與 $x$ 軸的夾角（方位角，$0 \le \phi < 2\pi$），幾何上就是**經度**。

### 3.3 圓柱座標系（Cylindrical Coordinates，課後練習）

[▶ 20:57](https://youtu.be/HvCwfiioqhc?t=1257) 與 [▶ 23:02](https://youtu.be/HvCwfiioqhc?t=1382)

老師將**三維圓柱座標系**留作課後習題（要求同時以幾何法與純代數法練習），黑板給出的定義與度規答案如下：

$$
\begin{cases}
q_1 = s = \sqrt{x^2 + y^2}, \\[4pt]
q_2 = \phi = \tan^{-1}\!\left(\dfrac{y}{x}\right), \\[6pt]
q_3 = z = x_3,
\end{cases}
\qquad
\begin{cases}
h_1 = h_s = 1, \\
h_2 = h_\phi = s, \\
h_3 = h_z = 1.
\end{cases}
$$

圓柱座標系只有第二個度規 $h_\phi = s$ 不是常數，其餘兩個都等於 $1$，複雜度介於直角座標系與球座標系之間。

> 【課本補充】`Thornton & Marion` Appendix F §F.2 Eqs. (F.5)–(F.6) (p. 617) 將圓柱座標的徑向變數記為 $r$（即 $\left(r, \phi, z\right)$）；林立教授在課堂改記為 $s$（即 $\left(s, \phi, z\right)$），以避免與球座標的球半徑 $r$ 混淆。另課本 Eq. (F.14) (p. 619) 將球座標 $\theta$ 寫成 $\cos^{-1}\!\left(x_3 / r\right)$，與黑板的 $\tan^{-1}\!\left(\sqrt{x^2+y^2}/z\right)$ 在 $z > 0$ 時等價（$\cos^{-1}$ 可直接唯一涵蓋 $0 \le \theta \le \pi$）。

---

## 4. 求度規的方法一：畫圖法（幾何法，以球座標為例）

[▶ 10:54](https://youtu.be/HvCwfiioqhc?t=654)

將球座標三個度規記為 $h_1 = h_r$、$h_2 = h_\theta$、$h_3 = h_\phi$。畫圖法的核心思路是：**固定其餘兩個座標，只微調單一座標 $dq_i$，比較微小位移向量長度 $\left|\left(d\vec{r}\right)_{\text{其餘固定}}\right|$ 的定義式與幾何弧長**。

### 4.1 求 $h_r$

[▶ 11:26](https://youtu.be/HvCwfiioqhc?t=686)

固定 $\theta, \phi$ 不動，只讓 $r \to r + dr$（沿徑向直線移動）：

- 由微分定義：
  $$
  \left(d\vec{r}\right)_{\theta, \phi} = \left.\frac{\partial \vec{r}}{\partial r}\right|_{\theta, \phi} dr
  $$
  兩邊取長度（因 $dr$ 可正可負，須加絕對值，老師於 [▶ 15:05](https://youtu.be/HvCwfiioqhc?t=905) 補上絕對值）：
  $$
  \left|\left(d\vec{r}\right)_{\theta, \phi}\right| = \left|\left.\frac{\partial \vec{r}}{\partial r}\right|_{\theta, \phi}\right| \left|dr\right| = h_r \left|dr\right|
  $$
- 由幾何圖形：沿徑向移動 $dr$ 的線段長度就是 $1 \cdot \left|dr\right|$。兩式比較得：

$$
h_r = 1
$$

### 4.2 求 $h_\theta$

[▶ 13:35](https://youtu.be/HvCwfiioqhc?t=815)

固定 $r, \phi$ 不動，只讓 $\theta \to \theta + d\theta$（在半徑為 $r$ 的球面上**沿著子午線／經線**移動）：

- 由微分定義：
  $$
  \left(d\vec{r}\right)_{r, \phi} = \left.\frac{\partial \vec{r}}{\partial \theta}\right|_{r, \phi} d\theta \implies \left|\left(d\vec{r}\right)_{r, \phi}\right| = h_\theta \left|d\theta\right|
  $$
- 由幾何圖形：當 $d\theta \to 0$ 時，該微小位移就是半徑為 $r$ 的大圓弧長，長度為 $r \left|d\theta\right|$。比較得：

$$
h_\theta = r
$$

可見 $h_\theta$ **不是常數**，隨到原點的距離 $r$ 改變。

### 4.3 求 $h_\phi$ 與局部基底的方向變化

[▶ 16:13](https://youtu.be/HvCwfiioqhc?t=973)

固定 $r, \theta$ 不動，只讓 $\phi \to \phi + d\phi$（在球面上保持緯度不變，**沿著一條平行於 $xy$ 平面的緯線圓**移動）：

- 由微分定義：
  $$
  \left(d\vec{r}\right)_{r, \theta} = \left.\frac{\partial \vec{r}}{\partial \phi}\right|_{r, \theta} d\phi \implies \left|\left(d\vec{r}\right)_{r, \theta}\right| = h_\phi \left|d\phi\right|
  $$
- 由幾何圖形：該緯線圓的圓心在 $z$ 軸上，其圓半徑不是 $r$，而是 $r\sin\theta$。由於 $0 \le \theta \le \pi$ 保證 $\sin\theta \ge 0$，不須對 $\sin\theta$ 加絕對值，弧長為 $r\sin\theta \left|d\phi\right|$。比較得：

$$
h_\phi = r\sin\theta
$$

同樣**不是常數**（同時依賴 $r$ 與 $\theta$）。

**局部單位向量 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 不是常向量**（[▶ 19:21](https://youtu.be/HvCwfiioqhc?t=1161)）：在球面上任取兩個不同空間點，$\vec{e}_r$ 皆沿該點徑向向外指、$\vec{e}_\theta$ 沿該點子午線切線指向南極方向、$\vec{e}_\phi$ 沿該點緯線切線指向東方——不同點處的方向各不相同，因此三者都不是常向量。

> 【口頭】畫圖法的小缺點（[▶ 13:15](https://youtu.be/HvCwfiioqhc?t=795)）：（1）立體圖若畫得不好容易看錯半徑或方向；（2）無法一眼看出 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 用直角基底展開的顯式表達式。因此接著介紹完全不依賴畫圖的**純代數法**。

---

## 5. 求度規與單位向量的方法二：純代數法（以球座標為例）

[▶ 23:33](https://youtu.be/HvCwfiioqhc?t=1413)

### 5.1 以直角分量寫出位置向量

[▶ 25:39](https://youtu.be/HvCwfiioqhc?t=1539)

先把球座標與直角座標的關係反解出來：
- $z$ 為位置向量往 $z$ 軸的投影：$z = r\cos\theta$；
- 位置向量先往 $xy$ 平面投影得長度 $r\cos\!\left(\frac{\pi}{2} - \theta\right) = r\sin\theta$，再分別往 $x, y$ 軸投影得 $x = r\sin\theta\cos\phi$、$y = r\sin\theta\sin\phi$。

將三式代入空間中任意點的位置向量 $\vec{r} = x\vec{e}_x + y\vec{e}_y + z\vec{e}_z$，並提出公因數 $r$（[▶ 27:12](https://youtu.be/HvCwfiioqhc?t=1632)）：

$$
\vec{r}\left(r, \theta, \phi\right) = r\left(\sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z\right)
$$

### 5.2 純代數求 $h_r$ 與單位向量 $\vec{e}_r$

[▶ 28:15](https://youtu.be/HvCwfiioqhc?t=1695)

對 $\vec{r}$ 固定 $\theta, \phi$ 並對 $r$ 取偏微分（取偏微時**務必先弄清哪些變數固定不動**）：

$$
\begin{aligned}
\left.\frac{\partial \vec{r}}{\partial r}\right|_{\theta, \phi}
&= \left(\sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z\right) \\
&\quad + r\left(\sin\theta\cos\phi\,\frac{\partial \vec{e}_x}{\partial r} + \sin\theta\sin\phi\,\frac{\partial \vec{e}_y}{\partial r} + \cos\theta\,\frac{\partial \vec{e}_z}{\partial r}\right)
\end{aligned}
$$

【關鍵一步】[▶ 30:19](https://youtu.be/HvCwfiioqhc?t=1819) 照理應保留對基底的偏微項；但利用**直角座標系的重大特色**：$\vec{e}_x, \vec{e}_y, \vec{e}_z$ 皆為**常向量**，因此

$$
\frac{\partial \vec{e}_x}{\partial r} = \frac{\partial \vec{e}_y}{\partial r} = \frac{\partial \vec{e}_z}{\partial r} = \vec{0}
$$

後三項全部消失，剩下：

$$
\left.\frac{\partial \vec{r}}{\partial r}\right|_{\theta, \phi} = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z = h_r \vec{e}_r
$$

此式已寫成直角座標系的三個分量，直接算平方和開根號求長度：

$$
\begin{aligned}
h_r &= \sqrt{\left(\sin\theta\cos\phi\right)^2 + \left(\sin\theta\sin\phi\right)^2 + \cos^2\theta} \\
&= \sqrt{\sin^2\theta\left(\cos^2\phi + \sin^2\phi\right) + \cos^2\theta} = \sqrt{\sin^2\theta + \cos^2\theta} = 1
\end{aligned}
$$

**純代數法的額外紅利**（[▶ 32:23](https://youtu.be/HvCwfiioqhc?t=1943)）：因為 $\left.\frac{\partial \vec{r}}{\partial r}\right|_{\theta,\phi} = h_r \vec{e}_r = 1 \cdot \vec{e}_r$，我們不只算出 $h_r = 1$，還**順便得到 $\vec{e}_r$ 的精確分量表達式**：

$$
\vec{e}_r = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z
$$

### 5.3 純代數求 $h_\theta$ 與單位向量 $\vec{e}_\theta$

[▶ 33:25](https://youtu.be/HvCwfiioqhc?t=2005)

固定 $r, \phi$ 並對 $\theta$ 取偏微分（利用 $\frac{d}{d\theta}\sin\theta = \cos\theta$、$\frac{d}{d\theta}\cos\theta = -\sin\theta$，以及 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 為常向量故偏導為 $\vec{0}$）：

$$
\begin{aligned}
\left.\frac{\partial \vec{r}}{\partial \theta}\right|_{r, \phi}
&= r\left(\cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z\right) \\
&\quad + r\left(\sin\theta\cos\phi\,\underbrace{\frac{\partial \vec{e}_x}{\partial \theta}}_{\vec{0}} + \sin\theta\sin\phi\,\underbrace{\frac{\partial \vec{e}_y}{\partial \theta}}_{\vec{0}} + \cos\theta\,\underbrace{\frac{\partial \vec{e}_z}{\partial \theta}}_{\vec{0}}\right) \\
&= r\left(\cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z\right) = h_\theta \vec{e}_\theta
\end{aligned}
$$

（註：[▶ 34:58](https://youtu.be/HvCwfiioqhc?t=2098) 老師在寫最後一項為零的基底偏微時，口語與黑板曾筆誤寫成 $\frac{\partial \vec{e}_\phi}{\partial \theta}$，實為 $\frac{\partial \vec{e}_z}{\partial \theta} = \vec{0}$，此處已修正。）

計算括號內向量的長度：

$$
\sqrt{\cos^2\theta\cos^2\phi + \cos^2\theta\sin^2\phi + \sin^2\theta} = \sqrt{\cos^2\theta + \sin^2\theta} = 1
$$

因此立刻讀出度規與單位向量：

$$
h_\theta = r, \qquad \vec{e}_\theta = \cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z
$$

老師將球座標的 $h_\phi$ 與 $\vec{e}_\phi$，以及圓柱座標系的兩種求法留給同學回去自行練習（[▶ 35:59](https://youtu.be/HvCwfiioqhc?t=2159)）。

---

## 6. 一般正交座標系的線段元、體積元與面積元

[▶ 40:12](https://youtu.be/HvCwfiioqhc?t=2412)

回到任意的**三維一般正交座標系** $\left(q_1, q_2, q_3\right)$（涵蓋直角、球、圓柱等所有正交系），推導日後執行線積分、面積分、體積分時必用的三大微元。

### 6.1 線段元 $d\vec{r}$

[▶ 40:44](https://youtu.be/HvCwfiioqhc?t=2444)

**線段元（line element）** $d\vec{r}$ 是位置向量 $\vec{r}\left(q_1, q_2, q_3\right)$ 的微小變化量（它是一個向量）。由多變數函數的全微分公式：

$$
d\vec{r} = \left.\frac{\partial \vec{r}}{\partial q_1}\right|_{q_2, q_3} dq_1 + \left.\frac{\partial \vec{r}}{\partial q_2}\right|_{q_3, q_1} dq_2 + \left.\frac{\partial \vec{r}}{\partial q_3}\right|_{q_1, q_2} dq_3
$$

代入 $\left.\frac{\partial \vec{r}}{\partial q_i}\right| = h_i \vec{e}_{q_i}$，得到一般正交座標系的線段元公式：

$$
d\vec{r} = h_1 dq_1\,\vec{e}_{q_1} + h_2 dq_2\,\vec{e}_{q_2} + h_3 dq_3\,\vec{e}_{q_3}
$$

**幾何詮釋**（[▶ 42:49](https://youtu.be/HvCwfiioqhc?t=2569)）：在該點處，這就是把微小位移向量 $d\vec{r}$ 在局部右手歸一正交基底 $\left\{\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}\right\}$ 下展開，三個分量分別為 $h_1 dq_1$、$h_2 dq_2$、$h_3 dq_3$。

> 【課本補充】由線段元長度平方 $ds^2 = d\vec{r} \cdot d\vec{r} = h_1^2 dq_1^2 + h_2^2 dq_2^2 + h_3^2 dq_3^2$，代入圓柱與球座標度規即得 `Thornton & Marion` Appendix F Eqs. (F.7) 與 (F.15)（pp. 618–619）：$ds^2 = dr^2 + r^2 d\phi^2 + dz^2$（圓柱）、$ds^2 = dr^2 + r^2 d\theta^2 + r^2\sin^2\theta\,d\phi^2$（球）。

### 6.2 體積元 $d\mathrm{vol}$

[▶ 44:27](https://youtu.be/HvCwfiioqhc?t=2667)

以線段元 $d\vec{r}$ 的三個分量向量——$h_1 dq_1\,\vec{e}_{q_1}$、$h_2 dq_2\,\vec{e}_{q_2}$、$h_3 dq_3\,\vec{e}_{q_3}$——所張開的微小平行六面體（此處因正交即長方體）之體積定義**體積元（volume element）** $d\mathrm{vol}$。運用上一集（第 04 集）推導的向量三重積（先取底面積向量，再與高向量內積）：

$$
\begin{aligned}
d\mathrm{vol} &= \left(h_1 dq_1\,\vec{e}_{q_1}\right) \times \left(h_2 dq_2\,\vec{e}_{q_2}\right) \cdot \left(h_3 dq_3\,\vec{e}_{q_3}\right) \\
&= h_1 h_2 h_3\,dq_1 dq_2 dq_3 \left(\vec{e}_{q_1} \times \vec{e}_{q_2} \cdot \vec{e}_{q_3}\right)
\end{aligned}
$$

因為事前已約定 $\left(q_1, q_2, q_3\right)$ 為**右手性**歸一正交基底，$\vec{e}_{q_1} \times \vec{e}_{q_2} \cdot \vec{e}_{q_3} = +1$，故得：

$$
d\mathrm{vol} = h_1 h_2 h_3\,dq_1 dq_2 dq_3
$$

**立即檢驗兩個特例**（[▶ 47:00](https://youtu.be/HvCwfiioqhc?t=2820)）：
- **三維直角座標系**（$h_1 = h_2 = h_3 = 1$）：
  $$
  d\mathrm{vol} = dx\,dy\,dz
  $$
- **三維球座標系**（$h_r = 1,\; h_\theta = r,\; h_\phi = r\sin\theta$）：
  $$
  d\mathrm{vol} = \left(1\right)\left(r\right)\left(r\sin\theta\right) dr\,d\theta\,d\phi = r^2\sin\theta\,dr\,d\theta\,d\phi
  $$

### 6.3 三個面積元 $d\vec{a}_{q_1}, d\vec{a}_{q_2}, d\vec{a}_{q_3}$

[▶ 48:53](https://youtu.be/HvCwfiioqhc?t=2933)

與線段元相同，**面積元（area element）也是向量**，記為 $d\vec{a}_{q_1}, d\vec{a}_{q_2}, d\vec{a}_{q_3}$：

- **定義**：$d\vec{a}_{q_i}$ 代表「法線方向沿著 $\vec{e}_{q_i}$ 方向」的微小曲面片。
- **大小與邊長**：以 $d\vec{a}_{q_1}$ 為例，法線沿 $q_1$ 方向的面必然垂直於 $q_1$ 軸，因此其兩條鄰邊分別平行於 $q_2$ 軸與 $q_3$ 軸，邊長各為 $h_2 dq_2$ 與 $h_3 dq_3$，面積為兩者乘積；其餘兩個面積元依循環順序同理可得（[▶ 51:28](https://youtu.be/HvCwfiioqhc?t=3088)–[▶ 52:31](https://youtu.be/HvCwfiioqhc?t=3151)，註：老師於 `51:28` 一度口語與板書筆誤寫成 $h_1 dq_1 h_2 dq_2$，於 `51:59` 立即更正為 $h_2 dq_2 h_3 dq_3$）：

$$
\begin{aligned}
d\vec{a}_{q_1} &= \vec{e}_{q_1}\,h_2 dq_2\,h_3 dq_3, \\
d\vec{a}_{q_2} &= \vec{e}_{q_2}\,h_3 dq_3\,h_1 dq_1, \\
d\vec{a}_{q_3} &= \vec{e}_{q_3}\,h_1 dq_1\,h_2 dq_2.
\end{aligned}
$$

（在三維直角座標系中 $h_1 = h_2 = h_3 = 1$，三式直接化為 $d\vec{a}_x = \vec{e}_x\,dy\,dz$、$d\vec{a}_y = \vec{e}_y\,dz\,dx$、$d\vec{a}_z = \vec{e}_z\,dx\,dy$。）

---

## 7. 一頁速查表

| 概念 / 公式 | 表達式 | 關鍵推導 / 物理與幾何意義 |
|---|---|---|
| 一般正交座標系充要條件 | $\left.\frac{\partial \vec{r}}{\partial q_i}\right\rvert \ne \vec{0}$ 且兩兩正交；右手性 $\vec{e}_{q_1} \times \vec{e}_{q_2} \cdot \vec{e}_{q_3} = 1$ | 每一點處 $\left\{\vec{e}_{q_i}\right\}$ 構成局部右手歸一正交基底 |
| 度規與單位向量 | $\left.\frac{\partial \vec{r}}{\partial q_i}\right\rvert_{\text{其餘固定}} = h_i \vec{e}_{q_i}$，$h_i > 0$ | 僅直角座標 $h_i = 1$ 且 $\vec{e}_i$ 為常向量；一般曲線系皆隨位置變化 |
| 球座標度規與基底 | $h_r = 1,\; h_\theta = r,\; h_\phi = r\sin\theta$ | 幾何法看徑向線段／子午線弧／緯線弧；純代數法利用 $\partial \vec{e}_{x,y,z} / \partial q_i = \vec{0}$ 同時得 $\vec{e}_r, \vec{e}_\theta$ |
| 圓柱座標度規（習題） | $q = \left(s, \phi, z\right)$：$h_s = 1,\; h_\phi = s,\; h_z = 1$ | 僅 $h_\phi = s$ 非定值；課本以 $r$ 代 $s$ |
| 線段元 | $d\vec{r} = h_1 dq_1\,\vec{e}_{q_1} + h_2 dq_2\,\vec{e}_{q_2} + h_3 dq_3\,\vec{e}_{q_3}$ | 由多變數全微分 $d\vec{r} = \sum_i \frac{\partial \vec{r}}{\partial q_i} dq_i$ 直接代入定義 |
| 體積元 | $d\mathrm{vol} = h_1 h_2 h_3\,dq_1 dq_2 dq_3$ | 三分量向量三重積＋右手性 $\vec{e}_{q_1}\times\vec{e}_{q_2}\cdot\vec{e}_{q_3} = 1$；球座標 $= r^2\sin\theta\,dr\,d\theta\,d\phi$ |
| 面積元 | $d\vec{a}_{q_1} = \vec{e}_{q_1} h_2 h_3 dq_2 dq_3$（循環 $1 \to 2 \to 3$） | 法線沿 $\vec{e}_{q_i}$ 的微小面由另兩個正交方向分量圍成 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 局部單位向量 $\vec{e}_{q_i}$ 隨空間位置改變（非定向量） | 第 06 集（2-2 平面極座標）：推導極座標下的速度 $\vec{v}$ 與加速度 $\vec{a}$ 時，$\dot{\vec{e}}_r$ 與 $\dot{\vec{e}}_\theta$ 非零 |
| 球座標與圓柱座標的度規 $h_i$ 與線段元 $d\vec{r}$ | 第 12–14 週（拉氏力學例題）與理論力學（二）聯心力、剛體轉動慣量積分 |
| 體積元 $d\mathrm{vol} = h_1 h_2 h_3\,dq_1 dq_2 dq_3$ 與面積元 $d\vec{a}_{q_i}$ | 剛體轉動慣量計算（理論力學二 12-3 ~ 14-1）與力學積分問題 |

---

## 附：本集一句話總結

> **在三維一般正交座標系中，只要透過幾何弧長法或利用直角常基底的純代數法求出三個度規 $h_1, h_2, h_3$ 與局部右手歸一正交基底 $\left\{\vec{e}_{q_i}\right\}$，就能統一寫出任意曲線座標系的線段元 $d\vec{r}$、體積元 $d\mathrm{vol} = h_1 h_2 h_3\,dq_1 dq_2 dq_3$ 與三個向量面積元 $d\vec{a}_{q_i}$。**

---

*筆記依據林立教授「理論力學（一）」2-1 錄影逐字稿（whisper large-v3-turbo，53:06）、黑板影格與 `Thornton & Marion`（5th ed.）Appendix F 整理。*
