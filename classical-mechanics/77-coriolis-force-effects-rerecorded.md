---
course: 理論力學（二）（中興大學物理系，林立）
episode: 77
lecture: 10-2.5（柯氏力效應（新錄製））
date: —
video: https://youtu.be/3ceFYFua3zQ
notes: 課本 `Thornton & Marion` Ch. 10 §10.4 (pp. 396–401)
---

# 第 77 集 · 10-2.5：柯氏力效應（新錄製） [▶ 影片](https://youtu.be/3ceFYFua3zQ)

← 上一集：[76](76-coriolis-force-effects.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[78](78-coriolis-force-effects-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 77 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（40:50，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§10.4, pp. 396–401
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「柯氏力項」聽成「科試力／科式力／科室力／可視率」、「假想力」聽成「加小力」、「離心力項」聽成「離性立項」、「數量級」聽成「數量極」、「無量綱小參數」聽成「無量鋼小參數／小三數」、「微擾展開」聽成「圍繞展開」、「迭代近似」聽成「迭代禁思／迭代進士」、「鉛直」聽成「牽直／遷直／牽制」、「子午線」聽成「子五線」、「經度」聽成「金度」、「$V_r$」聽成「V2」、「$-g$」聽成「負極／腹肌」、「$g$」聽成「7」、「第零階」聽成「地靈階／臨接上／領弦項」、「$x^{(0)}$」聽成「x0」、「向東」聽成「上東」、「向南」聽成「上南」等。以下正文依黑板影格還原，不再逐處標註。

> 因原[第 76 集（10-2）](76-coriolis-force-effects.md)自第 4 分鐘起音訊損壞，老師重新錄製本集（10-2.5）完整講授**柯氏力效應**。本集不只完整重講各項數量級比較、北半球地表分量式與自由落體偏東，更特別**改用「泰勒展開」的視角重新詮釋迭代近似（iteration）**——把位置、速度、加速度明確展開成 $x^{\left(0\right)} + \Delta x^{\left(1\right)} + \Delta x^{\left(2\right)} + \cdots$ 並逐階對齊 $\omega$ 的冪次，徹底揭開迭代近似「不是變魔術」的數學本質！

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 重錄緣起、各項量級估計與無量綱小參數](#1-重錄緣起各項量級估計與無量綱小參數)
- [2. 地表參考系中只保留柯氏力的分量方程](#2-地表參考系中只保留柯氏力的分量方程)
- [3. 以泰勒展開視角徹底講懂迭代近似](#3-以泰勒展開視角徹底講懂迭代近似)
  - [3.1 展開設定與等號右側的階數歸類](#31-展開設定與等號右側的階數歸類)
  - [3.2 逐階方程組與初始條件的歸屬](#32-逐階方程組與初始條件的歸屬)
  - [3.3 為何稱為迭代與取至第一階的運動方程](#33-為何稱為迭代與取至第一階的運動方程)
- [4. 應用一：自由落體的向東偏移](#4-應用一自由落體的向東偏移)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 重錄說明與量級估計 | [▶ 00:00](https://youtu.be/3ceFYFua3zQ?t=0) | 說明 10-2 音訊損壞；複習四項大小與前提；抽出無量綱小參數 $\frac{\omega V_r}{g} \approx 2\times 10^{-3}$ | §10.4 (pp. 396–397) |
| 北半球分量方程 | [▶ 10:21](https://youtu.be/3ceFYFua3zQ?t=621) | 台中市北緯 $\lambda \approx 24^\circ$ 南、東、上右手系；展開 $\vec a_r \approx \vec g - 2\,\vec\omega\times\vec V_r$ | §10.4 Eq. (10.34), Example 10.3 (pp. 397, 400) |
| 泰勒展開＝迭代近似 | [▶ 18:37](https://youtu.be/3ceFYFua3zQ?t=1117) | 展開至第 $0, 1, 2$ 階；乘上 $\omega$ 自動升一階；初始條件全歸第 0 階；逐階代入求解 | 課本直接取近似 (p. 400) |
| 應用一：自由落體 | [▶ 38:42](https://youtu.be/3ceFYFua3zQ?t=2322) | 鉛直初速為零，積出向東偏移 $y\left(t\right) = y\left(0\right) + \frac{1}{3}\omega g\cos\lambda\,t^3$ | §10.4 Example 10.3 (pp. 399–401) |

> **符號沿用[第 76 集](76-coriolis-force-effects.md)**：下標 `rot` 簡寫為 **`r`**（$\vec a_r, \vec V_r$），導數一點與兩點皆表示相對於轉動參考系的微分 $\cdot \equiv \left(\frac{d}{dt}\right)_r$；座標軸 $x$ 向南、$y$ 向東、$z$ 鉛直向上；北緯緯度 $\lambda$。

---

## 1. 重錄緣起、各項量級估計與無量綱小參數

[▶ 00:00](https://youtu.be/3ceFYFua3zQ?t=0)

原教學影片 10-2（[第 76 集](76-coriolis-force-effects.md)）自第 4 分鐘起音訊損壞，老師保留原片供學生看黑板，同時重新錄製本集並改進迭代近似的講法。

回顧[第 74 集](74-equation-of-motion-near-earth-surface-continued.md)地表運動方程（已近似 $\dot{\vec\omega} = \vec 0$）：

$$
\vec a_r = \vec a_f - \ddot{\vec R}_f - \vec\omega\times\left(\vec\omega\times\vec r\right) - 2\,\vec\omega\times\vec V_r
$$

在「地表附近距離 $r \sim 1\ \text{m}\text{–}10\ \text{km}$、相對速率 $V_r \sim 300\ \text{m/s}$」的前提下，四項數量級為：
1. 重力 $g \approx 9.8\ \text{m/s}^2$；
2. 原點加速度 $\omega^2 R_E \approx 3\times 10^{-2}\ \text{m/s}^2$；
3. 離心力項 $\lvert\vec\omega\times\left(\vec\omega\times\vec r\right)\rvert$ 極小（與 $r$ 範圍有關）；
4. 柯氏力項 $\lvert\vec\omega\times\vec V_r\rvert \approx 2\times 10^{-2}\ \text{m/s}^2$（與 $V_r$ 範圍有關；若範圍不同須重估）。

為單獨凸顯地球自轉的**柯氏力非慣性效應**，保留重力與柯氏力項：

$$
\boxed{\vec a_r \simeq \vec g - 2\,\vec\omega\times\vec V_r}
$$

**為何能做微擾／迭代展開？**[▶ 07:11](https://youtu.be/3ceFYFua3zQ?t=431) 雖然方程只剩兩項，精確解析解仍不易寫出；但柯氏力與重力的量級比值正好構成一個**無量綱小參數（dimensionless small parameter）**——其數值與單位制選取無關：

$$
\boxed{\frac{\omega V_r}{g} \approx 2\times 10^{-3} \ll 1}
$$

這就是接下來進行**泰勒展開（微擾展開）**的展開小參數。

---

## 2. 地表參考系中只保留柯氏力的分量方程

[▶ 10:21](https://youtu.be/3ceFYFua3zQ?t=621)

在北半球地表（例如台中市，北緯 $\lambda \approx 24^\circ$）建立右手直角座標系：$x$ 向南（切於子午線）、$y$ 向東（切於緯線）、$z$ 鉛直向上（垂直當地水平面）。由[第 73 集](73-equation-of-motion-near-earth-surface.md)得地球自轉角速度分量為 $\vec\omega = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$，代入外積行列式：

$$
\vec a_r \simeq -g\,\hat e_z - 2\begin{vmatrix} \hat e_x & \hat e_y & \hat e_z \\ -\omega\cos\lambda & 0 & \omega\sin\lambda \\ \dot x & \dot y & \dot z \end{vmatrix}
$$

寫出三個分量方程（其中每一點皆代表 $\left(\frac{d}{dt}\right)_r$）[▶ 17:37](https://youtu.be/3ceFYFua3zQ?t=1057)：

$$
\boxed{\begin{aligned}
\ddot x &= 2\omega\dot y\sin\lambda \\
\ddot y &= -2\omega\left(\dot x\sin\lambda + \dot z\cos\lambda\right) \\
\ddot z &= -g + 2\omega\dot y\cos\lambda
\end{aligned}}
$$

---

## 3. 以泰勒展開視角徹底講懂迭代近似

### 3.1 展開設定與等號右側的階數歸類

[▶ 18:37](https://youtu.be/3ceFYFua3zQ?t=1117)

> 【口頭】老師說明：原影片 10-2 直接把零階速度代回右邊的做法，學生聽起來容易覺得像在「變魔術」。事實上，**迭代近似的數學本質就是以無量綱小參數 $\dfrac{\omega V_r}{g}$ 展開的泰勒展開式（微擾展開）**！

將待求的位置、速度、加速度各分量明確展開為「第 0 階 $+$ 第 1 階修正 $+$ 第 2 階修正 $+\cdots$」：

$$
\begin{cases}
x = x^{\left(0\right)} + \Delta x^{\left(1\right)} + \Delta x^{\left(2\right)} + \cdots \\
\dot x = \dot x^{\left(0\right)} + \Delta\dot x^{\left(1\right)} + \Delta\dot x^{\left(2\right)} + \cdots \\
\ddot x = \ddot x^{\left(0\right)} + \Delta\ddot x^{\left(1\right)} + \Delta\ddot x^{\left(2\right)} + \cdots
\end{cases}
$$

（$y$ 與 $z$ 分量寫法完全相同。）代入三個運動方程：

$$
\begin{aligned}
\ddot x^{\left(0\right)} + \Delta\ddot x^{\left(1\right)} + \Delta\ddot x^{\left(2\right)} + \cdots &= 2\omega\left(\dot y^{\left(0\right)} + \Delta\dot y^{\left(1\right)} + \Delta\dot y^{\left(2\right)} + \cdots\right)\sin\lambda \\
\ddot y^{\left(0\right)} + \Delta\ddot y^{\left(1\right)} + \Delta\ddot y^{\left(2\right)} + \cdots &= -2\omega\left[\left(\dot x^{\left(0\right)} + \Delta\dot x^{\left(1\right)} + \cdots\right)\sin\lambda + \left(\dot z^{\left(0\right)} + \Delta\dot z^{\left(1\right)} + \cdots\right)\cos\lambda\right] \\
\ddot z^{\left(0\right)} + \Delta\ddot z^{\left(1\right)} + \Delta\ddot z^{\left(2\right)} + \cdots &= -g + 2\omega\left(\dot y^{\left(0\right)} + \Delta\dot y^{\left(1\right)} + \Delta\dot y^{\left(2\right)} + \cdots\right)\cos\lambda
\end{aligned}
$$

**最關鍵的階數計算規則**[▶ 24:49](https://youtu.be/3ceFYFua3zQ?t=1489)：
等號右側的括號前面**已經乘了一個小參數因子 $\omega$（本身屬第 1 階）**！因此乘開後每一項的階數會**自動加一階**：
- $\omega \times \text{（第 }0\text{ 階速度）} \longrightarrow$ **第 1 階**（$1 + 0 = 1$）；
- $\omega \times \text{（第 }1\text{ 階速度）} \longrightarrow$ **第 2 階**（$1 + 1 = 2$）；
- $\omega \times \text{（第 }2\text{ 階速度）} \longrightarrow$ **第 3 階**（$1 + 2 = 3$）。

於是 $x$、$y$ 兩式的等號右側**沒有第 0 階項**（即第 0 階項為 $0$），而 $z$ 式的第 0 階項則是 $-g$！

---

### 3.2 逐階方程組與初始條件的歸屬

[▶ 27:21](https://youtu.be/3ceFYFua3zQ?t=1641)

令每個方程等號左右兩側的**同階項各自相等**，立即拆出一連串層層相扣的簡單微分方程：

**第 0 階（無柯氏力）**：

$$
\begin{cases}
\ddot x^{\left(0\right)} = 0 \\
\ddot y^{\left(0\right)} = 0 \\
\ddot z^{\left(0\right)} = -g
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\dot x^{\left(0\right)}\left(t\right) = \dot x\left(0\right) \\
\dot y^{\left(0\right)}\left(t\right) = \dot y\left(0\right) \\
\dot z^{\left(0\right)}\left(t\right) = \dot z\left(0\right) - gt
\end{cases}
$$

> **初始條件歸屬原則**[▶ 30:56](https://youtu.be/3ceFYFua3zQ?t=1856)：給定的初始速度 $\dot x\left(0\right), \dot y\left(0\right), \dot z\left(0\right)$ 與初始位置**完完全全歸入 $t = 0$ 時的第 0 階項**！物理原因是我們想觀察同一個已知初態在重力（第 0 階）與柯氏力（第 1 階起）作用下如何隨時間演化，因此所有高階修正的初值皆為零：
> $$\Delta\dot x^{\left(k\right)}\left(0\right) = \Delta\dot y^{\left(k\right)}\left(0\right) = \Delta\dot z^{\left(k\right)}\left(0\right) = 0 \qquad \left(k \ge 1\right)$$

**第 1 階修正**：將剛解出的第 0 階速度代入等號右側，立刻成為只含時間 $t$ 的已知函數，直接積分！

$$
\begin{cases}
\Delta\ddot x^{\left(1\right)} = 2\omega\,\dot y^{\left(0\right)}\sin\lambda = 2\omega\,\dot y\left(0\right)\sin\lambda \\
\Delta\ddot y^{\left(1\right)} = -2\omega\left(\dot x^{\left(0\right)}\sin\lambda + \dot z^{\left(0\right)}\cos\lambda\right) = -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right] \\
\Delta\ddot z^{\left(1\right)} = 2\omega\,\dot y^{\left(0\right)}\cos\lambda = 2\omega\,\dot y\left(0\right)\cos\lambda
\end{cases}
$$

**第 2 階修正**（將第 1 階積分出的速度修正 $\Delta\dot x^{\left(1\right)}, \Delta\dot y^{\left(1\right)}, \Delta\dot z^{\left(1\right)}$ 代入右側，可繼續解出第 2 階，依此類推）：

$$
\begin{cases}
\Delta\ddot x^{\left(2\right)} = 2\omega\,\Delta\dot y^{\left(1\right)}\sin\lambda \\
\Delta\ddot y^{\left(2\right)} = -2\omega\left(\Delta\dot x^{\left(1\right)}\sin\lambda + \Delta\dot z^{\left(1\right)}\cos\lambda\right) \\
\Delta\ddot z^{\left(2\right)} = 2\omega\,\Delta\dot y^{\left(1\right)}\cos\lambda
\end{cases}
$$

---

### 3.3 為何稱為迭代與取至第一階的運動方程

[▶ 34:01](https://youtu.be/3ceFYFua3zQ?t=2041)

從求解流程一目了然：必須先解第 0 階 $\to$ 代入第 1 階方程解出第 1 階 $\to$ 代入第 2 階方程解出第 2 階 $\to$ 代入第 3 階……這正是**迭代（iteration）**的由來，而它背後的數學意義就是**泰勒微擾展開**。

就一般精度而言，取到**第一階**已足夠（忽略第 2 階起），亦即 $\ddot x \simeq \ddot x^{\left(0\right)} + \Delta\ddot x^{\left(1\right)}$（$y, z$ 亦然），合併得（[▶ 36:36](https://youtu.be/3ceFYFua3zQ?t=2196)）：

$$
\boxed{\begin{aligned}
\ddot x &\simeq 2\omega\,\dot y\left(0\right)\sin\lambda \\
\ddot y &\simeq -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right] \\
\ddot z &\simeq -g + 2\omega\,\dot y\left(0\right)\cos\lambda
\end{aligned}}
$$

> **黑板筆誤更正**：
> 1. 影片 37:36 處老師寫 $\ddot z$ 時一度口誤帶入速度 $\dot z^{\left(0\right)}$，當場發現並改回 $\ddot z^{\left(0\right)} = -g$。
> 2. 影片 39:00 黑板紅框最底一行寫成 $\ddot z = -g + 2\omega\dot y\left(0\right)\cos\lambda\,t$，末尾多寫了一個 $t$；由第 1 階方程 $\Delta\ddot z^{\left(1\right)} = 2\omega\dot y\left(0\right)\cos\lambda$ 可知該項不含 $t$（與[第 76 集](76-coriolis-force-effects.md)及[第 78 集](78-coriolis-force-effects-continued.md)一致）。

---

## 4. 應用一：自由落體的向東偏移

[▶ 38:42](https://youtu.be/3ceFYFua3zQ?t=2322)

考慮地表附近的質點沿鉛直方向運動（$\dot x\left(0\right) = \dot y\left(0\right) = 0$），且取**自由落體**（$\dot z\left(0\right) = 0$）。代入取至第一階的運動方程並連續積分兩次：

| 方向 | 第一階加速度 | 速度 | 位移 |
|---|---|---|---|
| 南 $x$ | $\ddot x \simeq 0$ | $\dot x \simeq 0$ | $x\left(t\right) \simeq x\left(0\right)$ |
| 東 $y$ | $\ddot y \simeq 2\omega g\cos\lambda\,t$ | $\dot y \simeq \omega g\cos\lambda\,t^2$ | $y\left(t\right) \simeq y\left(0\right) + \dfrac{1}{3}\omega g\cos\lambda\,t^3$ |
| 上 $z$ | $\ddot z \simeq -g$ | $\dot z \simeq -gt$ | $z\left(t\right) \simeq z\left(0\right) - \dfrac{1}{2}gt^2$ |

$$
\boxed{y\left(t\right) - y\left(0\right) \simeq \frac{1}{3}\omega g\cos\lambda\,t^3 > 0\quad\text{（向東偏移）}}
$$

- 在一階近似下，自由落體出現**向東偏移**（$y$ 方向），**沒有南北偏移**（$x$ 方向）。
- 【口頭】[▶ 40:25](https://youtu.be/3ceFYFua3zQ?t=2425) 老師預告：若有興趣把迭代繼續算到**第二階**（把一階東向速度 $\Delta\dot y^{\left(1\right)} = \omega g\cos\lambda\,t^2$ 代入 $\Delta\ddot x^{\left(2\right)} = 2\omega\Delta\dot y^{\left(1\right)}\sin\lambda$），就會發現自由落體還會有極微小的**向南偏移**！

---

## 5. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 無量綱小參數 | $\dfrac{\omega V_r}{g} \approx 2\times 10^{-3} \ll 1$ | 柯氏力與重力量級比值；不隨單位制改變 |
| 泰勒微擾展開 | $x = x^{\left(0\right)} + \Delta x^{\left(1\right)} + \Delta x^{\left(2\right)} + \cdots$（$y, z$ 同） | 等號右側乘上 $\omega$ 使每項自動升一階 |
| 初始條件歸屬 | 初位置與初速度全歸 $t = 0$ 第 0 階 | 高階修正初值全為 $0$（$\Delta\dot x^{\left(k\right)}\left(0\right) = 0$） |
| 取至第一階方程 | $\ddot x \simeq 2\omega\dot y\left(0\right)\sin\lambda$，$\ddot y \simeq -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right]$，$\ddot z \simeq -g + 2\omega\dot y\left(0\right)\cos\lambda$ | 迭代一次即等於泰勒展開取至一階 |
| 自由落體一階解 | $y\left(t\right) - y\left(0\right) \simeq \dfrac{1}{3}\omega g\cos\lambda\,t^3 > 0$ | 向東偏；二階修正才會出現向南偏 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 取至第一階的運動方程與自由落體解 | [第 78 集（10-3）](78-coriolis-force-effects-continued.md)：自由落體高度 $h$ 偏移量、鉛直上拋偏西、向正東斜拋偏南與南半球變號規則 |
| 地面參考系柯氏力分量 | 第 79 集（11-1）：傅科擺與證明地球自轉 |

---

## 附：本集一句話總結

> **迭代近似不是變魔術，本質上是以無量綱小參數 $\frac{\omega V_r}{g}$ 展開的泰勒微擾級數——把初始條件全歸第 0 階、逐階代入求解，一階近似立即給出自由落體的向東偏移 $\frac{1}{3}\omega g\cos\lambda\,t^3$。**

---

*筆記依據林立教授「理論力學（二）」10-2.5 重錄影逐字稿（whisper large-v3-turbo，40:50）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§10.4 整理。*
