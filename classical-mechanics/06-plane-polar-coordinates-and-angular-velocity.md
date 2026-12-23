---
course: 理論力學（一）（中興大學物理系，林立）
episode: 6
lecture: 2-2（數學工具：平面極座標）
date: —
video: https://youtu.be/PIm3K5DwKCg
notes: 課本 `Thornton & Marion` Ch. 1 §§1.14–1.15 (pp. 30–36)；Jacobian 轉換因子為課堂補充
---

# 第 6 集 · 2-2：Jacobian、平面極座標與質點的瞬時轉動 [▶ 影片](https://youtu.be/PIm3K5DwKCg)

← 上一集：[05 一般正交座標系](05-general-orthogonal-coordinates.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-levi-civita-symbol-and-determinants.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 6 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（54:27，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§1.14–1.15, pp. 30–36
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Jacobian」聽成「亞扣變／亞扣比爾」、「體積元」聽成「體積圓／體積源」、「極座標」聽成「齊坐標／器坐標／席坐標」、「質點」聽成「指點／值點／取點」、「微分」聽成「為分／成為分／權為分」、「徑向」聽成「近向／鏡像」、「$\vec{e}_\phi$」聽成「以V／以費／以C」、「$\dot\phi$」聽成「V dot／C dot／F dot」、「連鎖律」聽成「連鎖率」、「自洽檢驗」誤為「自洽性檢驗」等。08:26–11:31、14:03–15:24、21:08–22:59、29:20–31:39、36:55–41:13、44:21–47:10 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集有三段。先補充體積元換座標時的 **Jacobian 行列式**從哪裡來。主菜是**平面極座標** $\left(s, \phi\right)$：推出位置、速度、加速度，並用圓周運動檢查。最後回到三維，說明只要質點到原點的距離在某一瞬間不變，那一瞬間的運動就能看成**轉動**，並且 $\vec{v} = \vec{\omega}\times\vec{r}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 體積元與 Jacobian](#1-體積元與-jacobian)
- [2. 平面極座標](#2-平面極座標)
  - [2.1 定義與單位向量](#21-定義與單位向量)
  - [2.2 速度](#22-速度)
  - [2.3 加速度](#23-加速度)
- [3. 特例：圓周運動](#3-特例圓周運動)
  - [3.1 一般的圓周運動](#31-一般的圓周運動)
  - [3.2 等速率圓周運動](#32-等速率圓周運動)
- [4. 質點的瞬時轉動](#4-質點的瞬時轉動)
  - [4.1 要說明的事](#41-要說明的事)
  - [4.2 用圖說明](#42-用圖說明)
  - [4.3 自洽檢驗](#43-自洽檢驗)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 體積元與 Jacobian | [▶ 01:01](https://youtu.be/PIm3K5DwKCg?t=61) | 【口頭】 |
| 平面極座標、速度、加速度 | [▶ 07:20](https://youtu.be/PIm3K5DwKCg?t=440) | §1.14 (pp. 30–32) |
| 圓周運動 | [▶ 31:39](https://youtu.be/PIm3K5DwKCg?t=1899) | 【口頭】由 §1.14 的結果代入 |
| 質點的瞬時轉動 | [▶ 41:43](https://youtu.be/PIm3K5DwKCg?t=2503) | §1.15 (pp. 34–36) |

【口頭】黑板右側列出第一章習題：1.15、1.20、1.21、1.22、1.26、1.29。三維圓柱座標的線段元、體積元、面積元也留給學生自己練習。

---

## 1. 體積元與 Jacobian

[▶ 01:01](https://youtu.be/PIm3K5DwKCg?t=61)

上一集得到：同一個小體積，用直角座標寫是 $dx\,dy\,dz$，用球座標寫是 $r^2\sin\theta\,dr\,d\theta\,d\phi$。中間那個因子 $r^2\sin\theta$ 就是 **Jacobian 轉換因子**。它是這樣來的。

體積元是三個小邊的三重積（[第 04 集](04-triple-product-and-general-coordinates.md) 第 2 節）：

$$
dx\,dy\,dz = d\text{vol} = \left(\frac{\partial\vec{r}}{\partial r}\times\frac{\partial\vec{r}}{\partial\theta}\cdot\frac{\partial\vec{r}}{\partial\phi}\right)dr\,d\theta\,d\phi
$$

$\left(r, \theta, \phi\right)$ 滿足右手性，三重積必為正，所以不用加絕對值。

三重積可以寫成行列式，只要知道每個向量的直角分量。以第一個為例，$\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z$，對 $r$ 偏微分本來有六項：

$$
\frac{\partial\vec{r}}{\partial r} = \frac{\partial x}{\partial r}\vec{e}_x + \frac{\partial y}{\partial r}\vec{e}_y + \frac{\partial z}{\partial r}\vec{e}_z + x\frac{\partial\vec{e}_x}{\partial r} + y\frac{\partial\vec{e}_y}{\partial r} + z\frac{\partial\vec{e}_z}{\partial r}
$$

直角座標的單位向量是**固定不變的**，後三項為零。所以 $\frac{\partial\vec{r}}{\partial r}$ 的三個直角分量就是 $\frac{\partial x}{\partial r}, \frac{\partial y}{\partial r}, \frac{\partial z}{\partial r}$。另外兩個向量同理：

$$
dx\,dy\,dz = \begin{vmatrix}
\frac{\partial x}{\partial r} & \frac{\partial y}{\partial r} & \frac{\partial z}{\partial r} \\
\frac{\partial x}{\partial\theta} & \frac{\partial y}{\partial\theta} & \frac{\partial z}{\partial\theta} \\
\frac{\partial x}{\partial\phi} & \frac{\partial y}{\partial\phi} & \frac{\partial z}{\partial\phi}
\end{vmatrix}dr\,d\theta\,d\phi
$$

這個行列式就是 Jacobian。老師請學生回去算，確認它等於 $r^2\sin\theta$。

> 以下驗算**不是逐字稿內容**，是把 $x = r\sin\theta\cos\phi$、$y = r\sin\theta\sin\phi$、$z = r\cos\theta$ 代入算出來的：
> $$
> \begin{vmatrix}
> \sin\theta\cos\phi & \sin\theta\sin\phi & \cos\theta \\
> r\cos\theta\cos\phi & r\cos\theta\sin\phi & -r\sin\theta \\
> -r\sin\theta\sin\phi & r\sin\theta\cos\phi & 0
> \end{vmatrix}
> $$
> 沿第三行展開：
> - $\cos\theta$ 的貢獻：$\cos\theta\cdot r^2\sin\theta\cos\theta\left(\cos^2\phi + \sin^2\phi\right) = r^2\sin\theta\cos^2\theta$
> - $-r\sin\theta$ 的貢獻：$r\sin\theta\cdot r\sin^2\theta\left(\cos^2\phi + \sin^2\phi\right) = r^2\sin\theta\sin^2\theta$
>
> 相加得 $r^2\sin\theta$，正確。

---

## 2. 平面極座標

[▶ 07:20](https://youtu.be/PIm3K5DwKCg?t=440)

【口頭】為什麼學它：質點在平面上做圓周運動時，用極座標描述比較方便。

### 2.1 定義與單位向量

$$
\begin{cases} s = \sqrt{x^2 + y^2} \\ \phi = \tan^{-1}\left(\dfrac{y}{x}\right) \end{cases}
\qquad\Longleftrightarrow\qquad
\begin{cases} x = s\cos\phi \\ y = s\sin\phi \end{cases}
$$

（課本用 $\left(r, \theta\right)$，老師用 $\left(s, \phi\right)$。）

由 $\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y = s\cos\phi\,\vec{e}_x + s\sin\phi\,\vec{e}_y$ 做偏微分，再拆成「度規 × 單位向量」：

$$
\frac{\partial\vec{r}}{\partial s} = h_s\,\vec{e}_s = 1\cdot\left(\cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y\right)
$$

$$
\frac{\partial\vec{r}}{\partial\phi} = h_\phi\,\vec{e}_\phi = s\cdot\left(-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y\right)
$$

所以 $h_s = 1$、$h_\phi = s$，而且

$$
\vec{e}_s = \cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y, \qquad \vec{e}_\phi = -\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y
$$

- $\vec{e}_s$ 是**徑向**：從原點往外。
- $\vec{e}_\phi$ 是**切線方向**：和以原點為圓心的圓相切。
- 兩者內積為零，是正交座標系。

### 2.2 速度

[▶ 15:24](https://youtu.be/PIm3K5DwKCg?t=924)

位置向量在極座標中很簡單：

$$
\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y = s\,\vec{e}_s
$$

用一點代表 $\frac{d}{dt}$。微分時有兩項：

$$
\vec{v} = \dot{\vec{r}} = \frac{d}{dt}\left(s\,\vec{e}_s\right) = \dot{s}\,\vec{e}_s + s\,\dot{\vec{e}}_s
$$

**注意 $\dot{\vec{e}}_s$ 不是零**：質點移動時，徑向的方向也跟著變。把 $\vec{e}_s$ 的直角表達式微分。$\vec{e}_x$、$\vec{e}_y$ 固定不變，四項只剩兩項，再用連鎖律：

$$
\dot{\vec{e}}_s = -\sin\phi\,\dot\phi\,\vec{e}_x + \cos\phi\,\dot\phi\,\vec{e}_y = \dot\phi\left(-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y\right) = \dot\phi\,\vec{e}_\phi
$$

代回去：

$$
\boxed{\vec{v} = \dot{s}\,\vec{e}_s + s\,\dot\phi\,\vec{e}_\phi}
$$

對照直角座標：$\vec{v} = \dot{x}\,\vec{e}_x + \dot{y}\,\vec{e}_y$，清爽很多。

### 2.3 加速度

[▶ 22:59](https://youtu.be/PIm3K5DwKCg?t=1379)

【口頭】加速度等於力除以質量，所以一定要會算。把速度再微分一次，共五項：

$$
\vec{a} = \dot{\vec{v}} = \ddot{s}\,\vec{e}_s + \dot{s}\,\dot{\vec{e}}_s + \dot{s}\,\dot\phi\,\vec{e}_\phi + s\,\ddot\phi\,\vec{e}_\phi + s\,\dot\phi\,\dot{\vec{e}}_\phi
$$

**第二項**：$\dot{s}\,\dot{\vec{e}}_s = \dot{s}\,\dot\phi\,\vec{e}_\phi$，和第三項相同，合併成 $2\dot{s}\,\dot\phi\,\vec{e}_\phi$。

**第五項**需要 $\dot{\vec{e}}_\phi$。一樣從直角表達式微分：

$$
\dot{\vec{e}}_\phi = -\cos\phi\,\dot\phi\,\vec{e}_x - \sin\phi\,\dot\phi\,\vec{e}_y = -\dot\phi\left(\cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y\right) = -\dot\phi\,\vec{e}_s
$$

負號表示指向原點，**向心加速度就是從這裡來的**。

全部代入：

$$
\boxed{\vec{a} = \left(\ddot{s} - s\,\dot\phi^2\right)\vec{e}_s + \left(2\dot{s}\,\dot\phi + s\,\ddot\phi\right)\vec{e}_\phi}
$$

對照直角座標：$\vec{a} = \ddot{x}\,\vec{e}_x + \ddot{y}\,\vec{e}_y$。

（課本 §1.14 Eq. (1.92)–(1.98), pp. 31–32 得到相同結果，但用幾何圖 Figure 1-16 找單位向量的變化，課堂用純代數。）

---

## 3. 特例：圓周運動

[▶ 31:39](https://youtu.be/PIm3K5DwKCg?t=1899)

到目前為止只假設質點在 $xy$ 平面上，怎麼動都可以。現在加一個條件。

### 3.1 一般的圓周運動

質點以原點為圓心、$R$ 為半徑做圓周運動，則 $s = R$ 是常數，$\dot{s} = \ddot{s} = 0$：

$$
\vec{a} = R\,\ddot\phi\,\vec{e}_\phi - R\,\dot\phi^2\,\vec{e}_s
$$

- $-R\,\dot\phi^2\,\vec{e}_s$：**向心**方向。
- $R\,\ddot\phi\,\vec{e}_\phi$：**切線**方向。

【課堂討論】[▶ 33:45](https://youtu.be/PIm3K5DwKCg?t=2025) 老師問負號那一項指向哪裡，學生答向心。

【口頭】為什麼圓周運動會有切線加速度？因為沒有說它是等速率。變速率圓周運動的角速度在變，$\ddot\phi \ne 0$，就有切線分量。速度的式子老師留給學生練習；直接代入 2.2 的結果得 $\vec{v} = R\,\dot\phi\,\vec{e}_\phi$（這一式不是逐字稿內容）。

### 3.2 等速率圓周運動

[▶ 34:47](https://youtu.be/PIm3K5DwKCg?t=2087)

【口頭】圓周運動不可能等**速度**（方向一直變），但可以等**速率**。這時 $\dot\phi = \omega$ 是常數，$\ddot\phi = 0$，只剩向心項：

$$
\left|\vec{a}\right| = R\,\omega^2 = \frac{\left(R\,\omega\right)^2}{R} = \frac{v^2}{R}
$$

和高中、大一普物學到的公式一致。

---

## 4. 質點的瞬時轉動

[▶ 41:43](https://youtu.be/PIm3K5DwKCg?t=2503)

### 4.1 要說明的事

回到三維空間。質點的位置向量是 $\vec{r}\left(t\right)$。黑板上的敘述是：

> 當一質點做運動時，凡是在
> $$
> \frac{d}{dt}\left|\vec{r}\left(t\right)\right| = 0
> $$
> 之瞬間，它的運動均可解釋為、表示成（在該瞬間）以某一方向為轉軸之**轉動運動**，且有（在該時刻）
> $$
> \vec{v} = \frac{d\vec{r}}{dt} = \vec{\omega}\times\vec{r}
> $$
> 其中 $\vec{\omega}$ 為轉動角速度，方向即為轉軸方向。

白話：只要到原點的**距離**在那一瞬間沒有變，那一瞬間就只有方向在變，看起來就是在轉。

### 4.2 用圖說明

[▶ 47:10](https://youtu.be/PIm3K5DwKCg?t=2830)

設 $\vec{r}$ 和轉軸（$\vec{\omega}$ 的方向）的夾角是 $\alpha$。經過 $\Delta t$，質點從 $\vec{r}\left(t\right)$ 移到 $\vec{r}\left(t + \Delta t\right)$，距離不變。

從轉軸上方往下看，質點走在一個圓上，轉過的角度是 $\Delta\phi$，圓的半徑是 $\left|\vec{r}\right|\sin\alpha$（注意是 $\sin$，不是 $\cos$）。

**大小**：$\left|\Delta\vec{r}\right|$ 是弦長，比弧長略短；$\Delta t \to 0$ 時兩者相等：

$$
\left|\Delta\vec{r}\right| \;\overset{\Delta t\to 0}{=}\; \text{弧長} = \text{半徑}\cdot\Delta\phi = \left|\vec{r}\left(t\right)\right|\sin\alpha\,\Delta\phi
$$

兩邊除以 $\Delta t$，並用 $\frac{\Delta\phi}{\Delta t} \to \left|\vec{\omega}\right|$：

$$
\left|\vec{v}\right| = \left|\vec{\omega}\right|\left|\vec{r}\right|\sin\alpha = \left|\vec{\omega}\times\vec{r}\right|
$$

**方向**：老師直接說明方向是對的。從圖上看，$\Delta\vec{r}$ 的極限方向同時垂直於轉軸與 $\vec{r}$，和 $\vec{\omega}\times\vec{r}$（右手定則）一致。所以

$$
\boxed{\vec{v} = \vec{\omega}\times\vec{r}}
$$

（課本 §1.15 Eq. (1.104)–(1.105), pp. 34–35，用 Figure 1-18 得到相同結果。）

> 【課本補充】§1.15 (pp. 35–36) 還討論了：**無限小轉動**可以用向量表示，**有限轉動**不行，因為有限轉動的先後順序不能對調。本集沒講。

### 4.3 自洽檢驗

[▶ 51:47](https://youtu.be/PIm3K5DwKCg?t=3107)

反過來檢查：如果 $\vec{v} = \vec{\omega}\times\vec{r}$ 成立，距離真的不變嗎？兩邊和 $\vec{r}$ 做內積：

$$
\vec{r}\cdot\frac{d\vec{r}}{dt} = \vec{r}\cdot\vec{\omega}\times\vec{r} = 0
$$

右邊是三重積，其中兩個向量相同，所以是零。左邊則是

$$
\vec{r}\cdot\frac{d\vec{r}}{dt} = \frac{d}{dt}\left(\frac{1}{2}\left|\vec{r}\right|^2\right)
$$

所以 $\left|\vec{r}\right|^2$ 在那一瞬間不變，也就是距離不變。前提和結論一致。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| Jacobian | $dx\,dy\,dz = J\,dr\,d\theta\,d\phi$，$J = r^2\sin\theta$ | 體積元是三重積，三重積是行列式 |
| 極座標單位向量 | $\vec{e}_s = \cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y$；$\vec{e}_\phi = -\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y$ | $\frac{\partial\vec{r}}{\partial q}$ 拆成度規乘單位向量；$h_s = 1$、$h_\phi = s$ |
| 單位向量的變化 | $\dot{\vec{e}}_s = \dot\phi\,\vec{e}_\phi$；$\dot{\vec{e}}_\phi = -\dot\phi\,\vec{e}_s$ | $\vec{e}_x$、$\vec{e}_y$ 固定，用連鎖律 |
| 速度 | $\vec{v} = \dot{s}\,\vec{e}_s + s\dot\phi\,\vec{e}_\phi$ | 微分 $\vec{r} = s\,\vec{e}_s$ |
| 加速度 | $\vec{a} = \left(\ddot{s} - s\dot\phi^2\right)\vec{e}_s + \left(2\dot{s}\dot\phi + s\ddot\phi\right)\vec{e}_\phi$ | 五項，其中兩項相同，合併出係數 2 |
| 圓周運動 | $\vec{a} = R\ddot\phi\,\vec{e}_\phi - R\dot\phi^2\,\vec{e}_s$ | $\dot{s} = \ddot{s} = 0$；變速率才有切線項 |
| 等速率圓周運動 | $\lvert\vec{a}\rvert = R\omega^2 = \frac{v^2}{R}$，向心 | $\ddot\phi = 0$ |
| 瞬時轉動 | 若 $\frac{d}{dt}\lvert\vec{r}\rvert = 0$，則 $\vec{v} = \vec{\omega}\times\vec{r}$ | 弧長 $= \lvert\vec{r}\rvert\sin\alpha\,\Delta\phi$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三重積與行列式 | 第 07 集（2-3）：$\varepsilon_{ijk}$ 符號 |
| 極座標的速度、加速度 | 第 47–59 集（理論力學(二)）：聯心力與行星運動 |
| $\vec{v} = \vec{\omega}\times\vec{r}$ | 第 71–79 集：轉動參考系與柯氏力；第 80–97 集：剛體運動 |

---

## 附：本集一句話總結

> **極座標的單位向量會跟著質點轉，所以微分時多出 $\dot{\vec{e}}_s = \dot\phi\,\vec{e}_\phi$ 與 $\dot{\vec{e}}_\phi = -\dot\phi\,\vec{e}_s$，向心加速度就藏在後者；而只要距離在某瞬間不變，那一瞬間的運動就是 $\vec{v} = \vec{\omega}\times\vec{r}$ 的轉動。**

---

*筆記依據林立教授「理論力學（一）」2-2 錄影逐字稿（whisper large-v3-turbo，54:27）、黑板影格與 `Thornton & Marion`（5th ed.）§§1.14–1.15 整理。*
