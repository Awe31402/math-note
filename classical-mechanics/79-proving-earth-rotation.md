---
course: 理論力學（二）（中興大學物理系，林立）
episode: 79
lecture: 11-1（證明地球在自轉）
date: —
video: https://youtu.be/ObKQMLFXUPM
notes: 課本 `Thornton & Marion` Ch. 10 §10.4, Example 10.5 (pp. 404–407), Problem 10-12 (p. 409)
---

# 第 79 集 · 11-1：證明地球在自轉 [▶ 影片](https://youtu.be/ObKQMLFXUPM)

← 上一集：[78](78-coriolis-force-effects-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[80](80-rigid-body-definition-and-properties.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 79 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（59:39，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§10.4, Example 10.5 (pp. 404–407), Problem 10-12 (p. 409)
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「傅科擺」聽成「福科版／福克白／復刻板／輔刻板／福科百」、「鉛直」聽成「牽直／牽制／牽紙」、「柯氏力」聽成「可視力／科式立項」、「質點」聽成「指點／值點／取點」、「剛體」聽成「鋼體」、「第零階／第一階」聽成「D0接／D1接」、「去耦合」聽成「去偶合／去偶和」、「輻角」聽成「浮角／福角」、「$\varepsilon$」聽成「y」、「$\omega_z$」聽成「OmegaZ」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集為第 10 章收尾。前半段補充**等效重力加速度** $\vec g_{\text{eff}}$ 與鉛垂線偏折角 $\varepsilon$（課本習題 10-12）；後半段完整推導**傅科擺（Foucault pendulum）**在地面參考系中的運動：透過複變數技巧 $q\left(t\right) = x\left(t\right) + i\,y\left(t\right)$ 求解，證明北半球的傅科擺擺動平面會以角速率 $\omega_z = \omega\sin\lambda$ **順時針進動**，直接證明地球正在自轉。最後勾選第 10 章習題。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 等效重力加速度與偏折角（習題 10-12）](#1-等效重力加速度與偏折角習題-10-12)
- [2. 傅科擺的物理概念與近似假設](#2-傅科擺的物理概念與近似假設)
- [3. 建立座標系與分量運動方程](#3-建立座標系與分量運動方程)
- [4. 用複變數技巧求解傅科擺方程](#4-用複變數技巧求解傅科擺方程)
- [5. 幾何詮釋：擺動平面順時針進動與週期](#5-幾何詮釋擺動平面順時針進動與週期)
- [6. 第 10 章勾選習題](#6-第-10-章勾選習題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 等效重力加速度 $\vec g_{\text{eff}}$ | [▶ 00:00](https://youtu.be/ObKQMLFXUPM?t=0) | §10.4 (pp. 395–397) |
| 鉛垂線偏折角 $\varepsilon$（習題 10-12） | [▶ 09:19](https://youtu.be/ObKQMLFXUPM?t=559) | Problem 10-12 (p. 409) |
| 傅科擺的概念：慣性系平面擺 vs. 地面系球面擺 | [▶ 17:19](https://youtu.be/ObKQMLFXUPM?t=1039) | §10.4, Example 10.5 (pp. 404–405) |
| 近似假設清單與局部直角座標系 | [▶ 21:39](https://youtu.be/ObKQMLFXUPM?t=1299) | Example 10.5, Fig. 10-11 (p. 405) |
| 展開張力、重力、柯氏力的三分量 | [▶ 28:50](https://youtu.be/ObKQMLFXUPM?t=1730) | Eqs. (10.42)–(10.45) (pp. 405–406) |
| 引入 $q\left(t\right) = x\left(t\right) + i\,y\left(t\right)$ 求解 | [▶ 43:53](https://youtu.be/ObKQMLFXUPM?t=2633) | Eqs. (10.46)–(10.48) (pp. 406–407) |
| 複數平面極式與進動週期 $T = 2\pi / \left(\omega\sin\lambda\right)$ | [▶ 52:40](https://youtu.be/ObKQMLFXUPM?t=3160) | Example 10.5 (pp. 406–407) |
| 勾選第 10 章習題 | [▶ 58:54](https://youtu.be/ObKQMLFXUPM?t=3534) | Ch. 10 Problems (pp. 408–410) |

> **符號沿用（同第 73–78 集）**：地面參考系（轉動參考系，下標 $r$）原點設在北緯 $\lambda$ 的地表（如台中北緯 $24^\circ$），$x$ 軸向南、$y$ 軸向東、$z$ 軸鉛直向上；$\vec R$ 為地心到地表原點的位置向量（長度 $R_E \approx 6300\ \text{km}$），$\vec\omega$ 為地球自轉角速度，一點 $\dot{}$ 皆表示**相對於轉動參考系**的時間微分（慣性系則標註下標 $f$）。

---

## 1. 等效重力加速度與偏折角（習題 10-12）

[▶ 00:00](https://youtu.be/ObKQMLFXUPM?t=0)

### 1.1 等效重力加速度 $\vec g_{\text{eff}}$

在地表上用磅秤量體重時，測到的是相對於地面（轉動參考系）的加速度 $\vec a_r$ 所對應的視重，而不是純粹的萬有引力 $m\vec g$。

【口頭】老師笑說，由於地球自轉效應，我們在地表量到的體重比真正體重略輕一點，聽起來像是「想減肥的人的福音」[▶ 00:31](https://youtu.be/ObKQMLFXUPM?t=31)。

暫時忽略柯氏力（靜止物體 $\vec v_r = 0$），集中看重力與離心力項：

$$
\vec a_r = \vec a_f - \ddot{\vec R}_f - \vec\omega\times\left(\vec\omega\times\vec r\right)
$$

其中 $\ddot{\vec R}_f$ 是地表原點隨地球等速圓周運動的向心加速度（對慣性系微分兩次），因此可以寫成

$$
\ddot{\vec R}_f = \vec\omega\times\left(\vec\omega\times\vec R\right)
$$

兩項離心力可以合併 [▶ 11:55](https://youtu.be/ObKQMLFXUPM?t=715)：

$$
-\ddot{\vec R}_f - \vec\omega\times\left(\vec\omega\times\vec r\right) = -\vec\omega\times\left[\vec\omega\times\left(\vec R + \vec r\right)\right]
$$

由於我們討論的是地表附近的運動，$\lvert\vec r\rvert$ 了不起幾公尺到十公里，遠小於地球半徑 $R_E \approx 6300\ \text{km}$，故可忽略 $\vec r$，只保留 $-\ddot{\vec R}_f = -\vec\omega\times\left(\vec\omega\times\vec R\right)$。

將這個離心加速度在地面直角座標系（$x$ 向南、$z$ 鉛直向上）中展開。在北緯 $\lambda$，圓周運動的向心加速度指向自轉軸，大小為 $\omega^2 R_E\cos\lambda$；加上負號後的離心加速度 $-\ddot{\vec R}_f$ 指向**遠離自轉軸**的方向（在 $xz$ 平面內指向斜上方偏南，與 $+x$ 軸夾角為 $90^\circ - \lambda$，與 $+z$ 軸夾角為 $\lambda$）：

$$
-\ddot{\vec R}_f = \left(\omega^2 R_E\cos\lambda\sin\lambda\right)\hat e_x + \left(\omega^2 R_E\cos^2\lambda\right)\hat e_z
$$

與真正的重力加速度 $\vec g = -g\hat e_z$（指向地心）相加，即定義為**等效重力加速度（effective gravitational acceleration）** [▶ 03:05](https://youtu.be/ObKQMLFXUPM?t=185)：

$$
\boxed{\vec g_{\text{eff}} \equiv \vec g - \ddot{\vec R}_f = \left(\omega^2 R_E\cos\lambda\sin\lambda\right)\hat e_x - \left(g - \omega^2 R_E\cos^2\lambda\right)\hat e_z}
$$

- **注意方向**：老師在黑板原本隨手把 $\vec g_{\text{eff}}$ 寫成 $-g_{\text{eff}}\hat e_z$，隨即自行更正並擦掉 [▶ 03:40](https://youtu.be/ObKQMLFXUPM?t=220)——$\vec g_{\text{eff}}$ 的方向**並不是**真正的鉛直向下（$-\hat e_z$），而是略微**向南偏折**了一個小角度 $\varepsilon$！
- **大小比較**：鉛直分量為 $g - \omega^2 R_E\cos^2\lambda < g$，因此視重比純引力略小。這裡同樣有第 74、77 集的小參數：$\omega^2 R_E$ 相較於 $g$ 是第一階小量（千分之幾），$g$ 是第零階項。

### 1.2 偏折角 $\varepsilon$（課本習題 10-12）

[▶ 09:19](https://youtu.be/ObKQMLFXUPM?t=559)

鉛垂線（靜止懸掛的重錘）會沿著 $\vec g_{\text{eff}}$ 的方向，它與指向地心的方向（$-\hat e_z$）之間的夾角記為偏折角 $\varepsilon$。由直角三角形的幾何關係：

$$
\tan\varepsilon = \frac{\left(\vec g_{\text{eff}}\right)_x}{\left\lvert\left(\vec g_{\text{eff}}\right)_z\right\rvert} = \frac{\omega^2 R_E\cos\lambda\sin\lambda}{g - \omega^2 R_E\cos^2\lambda}
$$

因為分子是第一階小量、分母是「第零階減第一階」，整體約為第一階小量，所以 $\varepsilon \ll 1$，可做小角近似 $\tan\varepsilon \approx \varepsilon$：

$$
\boxed{\varepsilon \approx \frac{\omega^2 R_E\cos\lambda\sin\lambda}{g - \omega^2 R_E\cos^2\lambda}}
$$

【口頭】課本 Problem 10-12（p. 409）還問了「在北緯多少度時 $\varepsilon$ 取極值？是極大還是極小？」老師故意留下一小段尾巴讓同學自己完成 [▶ 13:27](https://youtu.be/ObKQMLFXUPM?t=807)。

> 以下**不是逐字稿內容**，是依上述公式做微積分求極值推論的：
> - 若先忽略分母中的第一階小量 $\omega^2 R_E\cos^2\lambda$，則 $\varepsilon \approx \frac{\omega^2 R_E}{2g}\sin\left(2\lambda\right)$，在 $\lambda = 45^\circ$ 時取得**極大值** $\varepsilon_{\max} \approx \frac{\omega^2 R_E}{2g} \approx 1.7\times 10^{-3}\ \text{rad} \approx 0.1^\circ$（而在赤道 $\lambda = 0^\circ$ 與極點 $\lambda = 90^\circ$ 皆有 $\varepsilon = 0$，為極小值）。
> - 若保留分母的 $\omega^2 R_E\cos^2\lambda$，對 $\lambda$ 微分令 $\frac{d\varepsilon}{d\lambda} = 0$，分子化簡得 $g\cos\left(2\lambda\right) - \omega^2 R_E\cos^2\lambda = 0$，即
>   $$\left(2g - \omega^2 R_E\right)\cos\left(2\lambda\right) = \omega^2 R_E \implies \cos\left(2\lambda\right) = \frac{\omega^2 R_E}{2g - \omega^2 R_E} \approx 1.7\times 10^{-3}$$
>   故精確的極大值位置略小於 $45^\circ$（約 $44.95^\circ$）。

---

## 2. 傅科擺的物理概念與近似假設

[▶ 17:19](https://youtu.be/ObKQMLFXUPM?t=1039)

### 2.1 為什麼傅科擺能證明地球自轉？

**傅科擺（Foucault pendulum）**本質上是一個**球面擺（spherical pendulum）**（擺繩可在三維空間任意方向擺動，並非被機構限制在單一平面內）。

- **初始條件**：我們在起始時刻讓它只在某一個鉛直面內釋放，也就是讓它相對於**某個慣性系**的球座標方位角速度 $\dot\phi_{\text{inertial}} = 0$。
- **在慣性系裡看**：因為初始沒有方位角動量，接下來它就會一直維持在同一個鉛直面裡來回擺動，表現成一個**平面擺**。
- **在地面參考系裡看**：地面參考系隨地球自轉，不是慣性系。因此相對於地面，$\dot\phi$ 不再為零——我們站在地面上會看到那個原本固定的擺動鉛直面**慢慢轉動**，擺的軌跡看起來是一個球面擺！這就構成了地球正在自轉的直接力學證據。

### 2.2 課堂列出的近似假設清單

[▶ 21:39](https://youtu.be/ObKQMLFXUPM?t=1299)

地表非慣性系中的運動方程相當複雜，老師先集中列出一連串必要的近似假設，並笑稱「族繁不及備載，有漏掉的就放進『$\cdots$』裡面」：

1. **忽略空氣阻力**（這個量級確實極小）。
2. **忽略懸掛點（支點）的摩擦力**：傅科擺通常掛在大型建築大廳的天花板上；老師特別提醒，實驗裝置的支點若沒做好、摩擦力太大，接下來的理論分析就不適用 [▶ 26:22](https://youtu.be/ObKQMLFXUPM?t=1582)。
3. **忽略擺繩質量**，且擺繩**不可伸縮、不會斷**（擺長固定為 $l$）[▶ 40:02](https://youtu.be/ObKQMLFXUPM?t=2402)。
4. **把擺錘視為質點**（質量 $m$）。
5. **只考慮地球自轉這一種非慣性效應**（忽略公轉、章動等其他非慣性效應）。
6. **地球視為正圓球形剛體**。
7. **忽略 $\omega^2 R_E$ 的離心力項，令 $\vec g_{\text{eff}} \approx \vec g$** [▶ 25:18](https://youtu.be/ObKQMLFXUPM?t=1518)：老師講到一半補進來的近似，如此平衡位置就是真正的鉛直向下（$-\hat e_z$）。
8. **小擺幅（小角度）近似** [▶ 33:41](https://youtu.be/ObKQMLFXUPM?t=2021)：擺角極小，擺錘近似在水平 $xy$ 平面內運動（$\dot z \approx 0$、$\ddot z \approx 0$）。

---

## 3. 建立座標系與分量運動方程

[▶ 27:24](https://youtu.be/ObKQMLFXUPM?t=1644)

### 3.1 座標系與向量運動方程

把原本放在地表的地面參考系直角座標原點，做一個小小的平移，放到**擺錘的靜止平衡位置**；三個座標軸方向不變：

- $+x$ 軸：向南；
- $+y$ 軸：向東（垂直黑板指向黑板內）；
- $+z$ 軸：鉛直向上（重力加速度 $\vec g = -g\hat e_z$ 指向 $-z$）。

擺錘受到兩個真力：重力 $m\vec g$ 與擺繩張力 $\vec T$，因此慣性系加速度對應的真力項為 $\vec a_f = \frac{\vec T}{m} + \vec g$。在忽略離心力與空氣阻力之後，轉動參考系的運動方程為 [▶ 28:50](https://youtu.be/ObKQMLFXUPM?t=1730)：

$$
\boxed{\vec a_r = \underbrace{\frac{\vec T}{m} + \vec g}_{\text{第零階項}} \underbrace{- 2\,\vec\omega\times\vec v_r}_{\text{第一階項（柯氏力）}}}
$$

老師強調數量級分層：張力大小與重力同一數量級，所以 $\frac{\vec T}{m}$ 與 $\vec g$ 同屬**第零階項**，而柯氏力項 $-2\,\vec\omega\times\vec v_r$ 屬於**第一階項**。

### 3.2 各項展開為 $x, y, z$ 分量

[▶ 33:41](https://youtu.be/ObKQMLFXUPM?t=2021)

注意傅科擺在地面系是球面擺，**沒有**被限制在 $xz$ 平面內，因此 $y$ 座標不可忽略。

1. **張力項 $\frac{\vec T}{m}$**（設擺長為 $l$，在小擺幅近似下）：
   擺錘在 $\left(x, y, z\right)$ 處，懸掛點在 $\left(0, 0, l\right)$，因此由擺錘指向懸掛點的單位向量為 $\left(-\frac{x}{l}, -\frac{y}{l}, \frac{l - z}{l}\right) \approx \left(-\frac{x}{l}, -\frac{y}{l}, 1\right)$，故

   $$
   \frac{T_x}{m} = -\frac{T}{m}\frac{x}{l}, \qquad \frac{T_y}{m} = -\frac{T}{m}\frac{y}{l}, \qquad \frac{T_z}{m} \approx +\frac{T}{m}
   $$

   （老師在 [▶ 35:12](https://youtu.be/ObKQMLFXUPM?t=2112) 口誤把 $z$ 方向說成「沿著 $x$ 方向」，但隨即確認 $z$ 分量鉛直向上為正、符號正確。）

2. **重力項 $\vec g$**：

   $$
   g_x = 0, \qquad g_y = 0, \qquad g_z = -g
   $$

3. **柯氏力項 $-2\,\vec\omega\times\vec v_r$** [▶ 37:34](https://youtu.be/ObKQMLFXUPM?t=2254)：
   沿用第 74 集展開的結果（$\vec\omega = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$，$\vec v_r = \dot x\hat e_x + \dot y\hat e_y + \dot z\hat e_z$）：

   $$
   -2\,\vec\omega\times\vec v_r = 2\omega\sin\lambda\,\dot y\,\hat e_x + \left(-2\omega\cos\lambda\,\dot z - 2\omega\sin\lambda\,\dot x\right)\hat e_y + 2\omega\cos\lambda\,\dot y\,\hat e_z
   $$

   套用小擺幅近似 $\dot z \approx 0$，得

   $$
   \left(-2\,\vec\omega\times\vec v_r\right)_x = 2\omega\sin\lambda\,\dot y, \qquad \left(-2\,\vec\omega\times\vec v_r\right)_y = -2\omega\sin\lambda\,\dot x, \qquad \left(-2\,\vec\omega\times\vec v_r\right)_z = 2\omega\cos\lambda\,\dot y
   $$

4. **合併為三分量運動方程** [▶ 39:32](https://youtu.be/ObKQMLFXUPM?t=2372)：

   $$
   \begin{aligned}
   \ddot x &= -\frac{T}{ml}x + 2\omega\sin\lambda\,\dot y \\
   \ddot y &= -\frac{T}{ml}y - 2\omega\sin\lambda\,\dot x \\
   \ddot z &= \frac{T}{m} - g + 2\omega\cos\lambda\,\dot y
   \end{aligned}
   $$

   （註：黑板於 39:50 寫 $z$ 分量時已直接略去第一階的柯氏力項 $2\omega\cos\lambda\,\dot y$，簡寫為 $a_{rz} \simeq -g + \frac{T}{m}$。）

   > 【課本補充】這組方程對應課本 Example 10.5 的 Eqs. (10.42)–(10.45) (pp. 405–406)：Eq. (10.42) 為向量式、Eq. (10.43) 為張力分量、合併後的水平 $x, y$ 分量式為 Eq. (10.45)，耦合方程與最終近似解分別為 Eqs. (10.46) 與 (10.48) (pp. 406–407)。

### 3.3 消去未知張力 $T$

[▶ 43:53](https://youtu.be/ObKQMLFXUPM?t=2633)

在小擺幅近似下，$\dot z \approx 0 \implies \ddot z \approx 0$。在 $z$ 方向方程中取第零階近似（忽略第一階的柯氏力項 $2\omega\cos\lambda\,\dot y$），得

$$
\frac{T}{m} - g \approx 0 \implies T \approx mg
$$

代回 $x$ 與 $y$ 方程，得到水平面上的**耦合微分方程組**：

$$
\begin{aligned}
\ddot x &= -\frac{g}{l}x + 2\omega\sin\lambda\,\dot y \\
\ddot y &= -\frac{g}{l}y - 2\omega\sin\lambda\,\dot x
\end{aligned}
$$

---

## 4. 用複變數技巧求解傅科擺方程

[▶ 44:57](https://youtu.be/ObKQMLFXUPM?t=2697)

### 4.1 為什麼不用「直接再微分一次」去耦合？

老師先回顧理論力學（一）第 2 章「帶電粒子在均勻靜磁場中的運動」：當時遇到耦合方程時，把其中一式再對時間微分一次就能直接去耦合。但這一次多了 $-\frac{g}{l}x$ 與 $-\frac{g}{l}y$ 這兩項，直接微分沒辦法乾淨消掉另一個變數 [▶ 45:28](https://youtu.be/ObKQMLFXUPM?t=2728)。

### 4.2 引入複變數 $q\left(t\right)$ 合併兩式

純粹為了求解方便，定義複數函數 [▶ 45:58](https://youtu.be/ObKQMLFXUPM?t=2758)：

$$
\boxed{q\left(t\right) \equiv x\left(t\right) + i\,y\left(t\right), \qquad i^2 = -1}
$$

（老師特別說明：不用 $z$ 當複數符號，因為 $z$ 已經用來表示鉛直軸 [▶ 53:42](https://youtu.be/ObKQMLFXUPM?t=3222)。）

同時定義兩個常數參數：

$$
\alpha \equiv \sqrt{\frac{g}{l}} > 0 \quad\text{（無自轉時的單擺角頻率，第零階）}, \qquad \omega_z \equiv \omega\sin\lambda \quad\text{（地球自轉角速度的鉛直分量，第一階）}
$$

將 $x$ 方程加上 $i$ 倍的 $y$ 方程：

$$
\ddot x + i\,\ddot y = -\alpha^2\left(x + i\,y\right) + 2\omega_z\left(\dot y - i\,\dot x\right)
$$

注意 $\dot y - i\,\dot x = -i\left(\dot x + i\,\dot y\right) = -i\,\dot q$，移項後得到單一的二階常係數線性齊次常微分方程：

$$
\boxed{\ddot q + 2i\omega_z\,\dot q + \alpha^2 q = 0}
$$

### 4.3 特徵方程與數量級近似

[▶ 48:45](https://youtu.be/ObKQMLFXUPM?t=2925)

仿照理論力學（一）阻尼簡諧振子的解法，試代指數解 $q\left(t\right) = e^{\gamma t}$，得特徵方程：

$$
\gamma^2 + 2i\omega_z\,\gamma + \alpha^2 = 0
$$

用一元二次公式解出兩根：

$$
\gamma = \frac{-2i\omega_z \pm \sqrt{\left(2i\omega_z\right)^2 - 4\alpha^2}}{2} = -i\omega_z \pm \sqrt{-\omega_z^2 - \alpha^2} = -i\omega_z \pm i\sqrt{\alpha^2 + \omega_z^2}
$$

因此通解為

$$
q\left(t\right) = e^{-i\omega_z t}\left(A\,e^{+i\sqrt{\alpha^2 + \omega_z^2}\,t} + B\,e^{-i\sqrt{\alpha^2 + \omega_z^2}\,t}\right)
$$

**關鍵近似** [▶ 49:17](https://youtu.be/ObKQMLFXUPM?t=2957)：比較 $\alpha$ 與 $\omega_z$ 的大小——$\alpha = \sqrt{g/l}$ 是第零階（一般單擺約 $1\ \text{rad/s}$），而 $\omega_z = \omega\sin\lambda$ 是第一階（$\omega \approx 7.3\times 10^{-5}\ \text{rad/s}$），故 $\alpha \gg \omega_z$。根號裡的 $\omega_z^2$ 相較於 $\alpha^2$ 為二階小量，直接忽略：

$$
\sqrt{\alpha^2 + \omega_z^2} \approx \alpha
$$

得到最終近似解：

$$
\boxed{q\left(t\right) \approx e^{-i\omega_z t}\left(A\,e^{i\alpha t} + B\,e^{-i\alpha t}\right)}
$$

---

## 5. 幾何詮釋：擺動平面順時針進動與週期

[▶ 52:40](https://youtu.be/ObKQMLFXUPM?t=3160)

### 5.1 拆成「非慣性因子 $\times$ 慣性解」

如果地球沒有自轉（$\omega = 0 \implies \omega_z = 0$），地面參考系本身就是慣性系，此時解退化為

$$
q'\left(t\right) \equiv A\,e^{i\alpha t} + B\,e^{-i\alpha t}
$$

這就是擺在慣性系裡沿固定鉛直面往復擺動的**慣性解**。因此當地球有自轉（$\omega > 0$，北半球 $\omega_z = \omega\sin\lambda > 0$）時，真實解正好是：

$$
\boxed{q\left(t\right) = e^{-i\omega_z t}\,q'\left(t\right)}
$$

### 5.2 在複數 $q$ 平面（水平 $xy$ 平面）上看旋轉方向

把水平 $xy$ 平面視為複數 $q$ 平面，從正上方（$+z$ 軸方向）向下俯瞰：

- $+x$ 軸（向南）為實軸（向右），$+y$ 軸（向東）為虛軸（向上）。
- 在複數極座標中，任一複數可寫成模長乘上相位角（輻角）：

$$
q'\left(t\right) = r\left(t\right)\,e^{i\theta\left(t\right)}
$$

- 乘上非慣性因子 $e^{-i\omega_z t}$ 後，模長 $r\left(t\right)$ 不變，輻角隨時間線性減小：

$$
q\left(t\right) = r\left(t\right)\,e^{i\left[\theta\left(t\right) - \omega_z t\right]}
$$

- 在標準複數平面（實軸向右、虛軸向上）中，輻角增加代表逆時針，**輻角減少（$-\omega_z t$）代表順時針**！

因此，在北半球從上方俯瞰，傅科擺的擺動鉛直面會以角速率 $\omega_z = \omega\sin\lambda$ **順時針**緩慢旋轉（進動）[▶ 56:16](https://youtu.be/ObKQMLFXUPM?t=3376)。

### 5.3 進動週期與緯度相依性

[▶ 57:18](https://youtu.be/ObKQMLFXUPM?t=3438)

擺動平面轉完一整圈（$2\pi$ 弧度）所需的週期為：

$$
\boxed{T = \frac{2\pi}{\omega_z} = \frac{2\pi}{\omega\sin\lambda} = \frac{T_{\text{地球自轉}}}{\sin\lambda}}
$$

| 緯度位置 | 進動角速率 $\omega_z = \omega\sin\lambda$ | 轉一圈週期 $T$ | 現象說明 |
|---|---|---|---|
| 北極（$\lambda = 90^\circ$） | 最大，等於 $\omega$ | 最短，約 24 小時（1 恆星日） | 擺面在慣性系不動，地球在底下整圈轉完 |
| 中緯度（北半球） | $\omega\sin\lambda$ | $24\ \text{hr} / \sin\lambda$ | 越靠近北極轉越快、週期越短；越靠近赤道轉越慢、週期越長 |
| 赤道（$\lambda = 0^\circ$） | $0$ | $\infty$（不轉動） | $\vec\omega$ 完全水平，無鉛直分量 |

> 以下**不是逐字稿內容**，是依 $T = \frac{2\pi}{\omega\sin\lambda}$ 與 $q\left(t\right) = e^{-i\omega_z t}q'\left(t\right)$ 推論的：在北緯 $45^\circ$，擺面轉一圈約需 $24 / \sin 45^\circ \approx 33.9$ 小時；而在南半球（$\lambda < 0$），$\omega_z = \omega\sin\lambda < 0$，輻角改為隨時間增加，從上方俯瞰擺動平面改為**逆時針**旋轉。

---

## 6. 第 10 章勾選習題

[▶ 58:54](https://youtu.be/ObKQMLFXUPM?t=3534)

第 10 章課程在此結束，老師在黑板最右側勾選了 7 題課本習題（Thornton & Marion Ch. 10 Problems, pp. 408–410），請同學回去練習（包含已講完大半、只剩極值小尾巴的 10-12）：

- **10-2**、**10-3**、**10-8**、**10-9**、**10-10**、**10-12**、**10-15**

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 等效重力加速度 | $\vec g_{\text{eff}} = \left(\omega^2 R_E\cos\lambda\sin\lambda\right)\hat e_x - \left(g - \omega^2 R_E\cos^2\lambda\right)\hat e_z$ | 忽略 $\vec r$ 項離心力，僅留 $-\ddot{\vec R}_f$；視重略小且略向南偏 |
| 鉛垂線偏折角（10-12） | $\varepsilon \approx \frac{\omega^2 R_E\cos\lambda\sin\lambda}{g - \omega^2 R_E\cos^2\lambda}$ | $\tan\varepsilon = \left(\vec g_{\text{eff}}\right)_x / \lvert\left(\vec g_{\text{eff}}\right)_z\rvert$，因 $\varepsilon \ll 1$ 取小角近似 |
| 傅科擺水平耦合方程 | $\ddot x = -\frac{g}{l}x + 2\omega_z\dot y$，$\ddot y = -\frac{g}{l}y - 2\omega_z\dot x$ | 小擺幅 $\dot z \approx 0$、$\ddot z \approx 0$，第零階得 $T \approx mg$ |
| 複變數合併方程 | $\ddot q + 2i\omega_z\dot q + \alpha^2 q = 0$（$q \equiv x + iy$） | $\alpha = \sqrt{g/l}$，$\omega_z = \omega\sin\lambda$，避免直接微分去耦合失敗 |
| 傅科擺近似解 | $q\left(t\right) \approx e^{-i\omega_z t}\,q'\left(t\right)$ | 由 $\alpha \gg \omega_z$ 令 $\sqrt{\alpha^2 + \omega_z^2} \approx \alpha$；輻角減 $\omega_z t$ |
| 進動方向與週期 | 北半球俯視**順時針**，$T = \frac{2\pi}{\omega\sin\lambda}$ | 緯度越高進動越快；直接證明地球自轉 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 轉動參考系（第 10 章完結） | 第 80 集正式進入第 11 章「剛體動力學」：剛體的**體參考系（body frame）**本質上就是第 10 章的轉動參考系 |
| 位置與任意向量的微分轉換公式 | 第 81 集推導剛體內動能與轉動慣量張量時直接套用 |

---

## 附：本集一句話總結

> **在地面非慣性系裡，離心力讓等效重力略減並向南微偏，而柯氏力讓傅科擺的擺動平面在北半球以角速率 $\omega\sin\lambda$ 順時針進動，直接證明了地球正在自轉。**

---

*筆記依據林立教授「理論力學（二）」11-1 錄影逐字稿（whisper large-v3-turbo，59:39）、黑板影格與 `Thornton & Marion`（5th ed.）§10.4, Example 10.5 與 Problem 10-12 整理。*
