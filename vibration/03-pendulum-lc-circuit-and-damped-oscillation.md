---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 3
lecture: 第 3 回講義
date: 2012-04-27
video: https://youtu.be/HPfbLinQP8c
notes: 無指定課本；章節依影片說明欄（§1.5 (2)(3)、§2、§2.1）
---

# 第 3 集 · 第 3 回：單擺、LC 電路與阻尼振動（三種情形） [▶ 影片](https://youtu.be/HPfbLinQP8c)

← 上一集：[02](02-solving-shm-complex-exponential-and-energy.md) ｜ [總目錄](README.md) ｜ 下一集：[04](04-damped-forced-oscillation-and-resonance.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 3 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:34:57，YouTube 日語自動字幕）
> **注意**：播放清單上這部排在第 4 位，但它是第 3 回（2012-04-27）。
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `【課堂討論】` 講者問、學生答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「振り子」聽成「振子／浮力／振りこ」、「質点」聽成「失点」、「$\theta$」聽成「シ／ス」、「近似」聽成「禁止／金時」、「張力」聽成「重力」（紐の張力）、「Kirchhoff」聽成「キル比ホフ」、「逆起電力」聽成「逆期電力」、「減衰」聽成「減水」、「過減衰」聽成「加減水」、「臨界減衰」聽成「臨界減水」、「重根」正確、「$\gamma$」聽成「ガ／ガマ／G」、「$\omega'$」聽成「オダシュ／オメガダッシュ」、「$\lambda$」聽成「ラダ／L」、「decay」聽成「ディケ」。以下正文依物理脈絡還原。

> 前半再看兩個單振動的例子：**單擺**嚴格來說不是單振動（方程式裡是 $\sin\theta$），只有在擺角很小時近似為 $\omega = \sqrt{g/L}$ 的單振動；**LC 電路**的電荷滿足和彈簧完全同形的方程式，$\omega = 1/\sqrt{LC}$，這也是電子時鐘的原理。後半進入第 2 章：在彈簧質點加上與速度成正比的阻力，得到 $\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = 0$。用 $z = Ae^{pt}$ 解出 $p = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2}$，依根號內的正負分成三種情形：**阻尼振動**（$\gamma < \omega_0$，振幅以 $e^{-\gamma t}$ 衰減、週期變長）、**過阻尼**（$\gamma > \omega_0$，不越過原點、慢慢回來）、**臨界阻尼**（$\gamma = \omega_0$，重根，解為 $\left(Ct + D\right)e^{-\gamma t}$）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §1.5 單振動的例 (2)：單擺](#1-15-單振動的例-2單擺)
- [2. §1.5 單振動的例 (3)：LC 電路](#2-15-單振動的例-3lc-電路)
  - [2.1 電路與現象](#21-電路與現象)
  - [2.2 先定義方向，再列方程式](#22-先定義方向再列方程式)
  - [2.3 電荷的單振動方程式](#23-電荷的單振動方程式)
  - [2.4 應用：時鐘；實際上會衰減](#24-應用時鐘實際上會衰減)
- [3. §2 阻尼振動與強制振動（導入）](#3-2-阻尼振動與強制振動導入)
- [4. §2.1 阻尼振動](#4-21-阻尼振動)
  - [4.1 與速度成正比的阻力：運動方程式](#41-與速度成正比的阻力運動方程式)
  - [4.2 用複數指數函數法求解，以及「哪裡錯了」](#42-用複數指數函數法求解以及哪裡錯了)
  - [4.3 (1) 阻力小：$\gamma < \omega_0$（狹義的阻尼振動）](#43-1-阻力小gamma--omega_0狹義的阻尼振動)
  - [4.4 衰減時間、衰減率與半衰期](#44-衰減時間衰減率與半衰期)
  - [4.5 (2) 阻力大：$\gamma > \omega_0$（過阻尼）](#45-2-阻力大gamma--omega_0過阻尼)
  - [4.6 (3) 臨界：$\gamma = \omega_0$（臨界阻尼）](#46-3-臨界gamma--omega_0臨界阻尼)
  - [4.7 三種情形的圖](#47-三種情形的圖)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 單擺：不是單振動，小振幅近似才是 | [▶ 00:00](https://youtu.be/HPfbLinQP8c?t=0) | §1.5 (2) |
| LC 電路的振動 | [▶ 10:53](https://youtu.be/HPfbLinQP8c?t=653) | §1.5 (3) |
| 第 2 章導入：衰減、外力 | [▶ 28:36](https://youtu.be/HPfbLinQP8c?t=1716) | §2 |
| 速度阻力的運動方程式與複數解 | [▶ 30:54](https://youtu.be/HPfbLinQP8c?t=1854) | §2.1 |
| 阻力小：阻尼振動、衰減時間 | [▶ 52:50](https://youtu.be/HPfbLinQP8c?t=3170) | §2.1 (1) |
| 阻力大：過阻尼 | [▶ 1:17:00](https://youtu.be/HPfbLinQP8c?t=4620) | §2.1 (2) |
| 臨界阻尼、三種情形的圖 | [▶ 1:27:53](https://youtu.be/HPfbLinQP8c?t=5273) | §2.1 (3) |

---

## 1. §1.5 單振動的例 (2)：單擺

[▶ 00:00](https://youtu.be/HPfbLinQP8c?t=0)

**問題**：單擺（振り子，pendulum）的運動是單振動嗎？

複習用語：**振動** = 在穩定點附近的往復運動（廣義）；**單振動** = 可以用 $\sin$、$\cos$ 表示的振動。

**設定**：

- 繩長 $L$，質點質量 $m$，以最低點（穩定點）為原點。
- 質點沿圓弧運動，沿**圓弧**量的位移為 $x$；繩與鉛直線的夾角 $\theta$（弧度）。
- 弧長與角度的關係：$x = L\theta$。

**受力**（[▶ 02:30](https://youtu.be/HPfbLinQP8c?t=150)）：重力 $mg$ 分解成**半徑方向**與**切線方向**。

- 半徑方向的分力和繩子的張力平衡，質點不沿半徑方向運動。
- 切線方向的分力沒有東西支撐，推動質點。由幾何關係，切線方向的分力和鉛直線的夾角也是 $\theta$，大小 $mg\sin\theta$，方向和位移相反。

**運動方程式**：

$$
m\frac{d^2x}{dt^2} = -mg\sin\theta
$$

用 $\theta = x/L$ 統一成一個函數：

$$
\frac{d^2x}{dt^2} = -g\sin\frac{x}{L}
\qquad \text{或} \qquad
\frac{d^2\theta}{dt^2} = -\frac{g}{L}\sin\theta
$$

**結論**（[▶ 07:00](https://youtu.be/HPfbLinQP8c?t=420)）：單振動方程式是「二階導數 = $-\omega^2 \times$ 函數本身」，這裡卻是 $\sin$ 函數，形式不同 → **單擺的運動不是單振動**。

**小振幅近似**（[▶ 07:30](https://youtu.be/HPfbLinQP8c?t=450)）：振幅小 ⇔ $\theta = x/L \ll 1$（位移比繩長小得多），可以近似 $\sin\theta \approx \theta$：

$$
\frac{d^2x}{dt^2} = -\frac{g}{L}x
$$

這就是單振動方程式，

$$
\omega = \sqrt{\frac{g}{L}}, \qquad x = A\cos\left(\sqrt{\frac{g}{L}}\,t + \alpha\right)
$$

含 $A$、$\alpha$ 兩個任意常數，是一般解。

> 單擺在振幅大時受 $\sin$ 的影響，**不是**用 $\sin$、$\cos$ 表示的振動；只有振幅非常小時，才**近似**為單振動。

---

## 2. §1.5 單振動的例 (3)：LC 電路

[▶ 10:53](https://youtu.be/HPfbLinQP8c?t=653)

振動不只出現在力學，這是電路的例子。

### 2.1 電路與現象

[▶ 11:30](https://youtu.be/HPfbLinQP8c?t=690)

**電路**：線圈（コイル，電感 $L$）、電容器（コンデンサー，電容 $C$）、電池，以及一個切換開關（A 接線圈、B 接電池）。

1. 開關先接 B，經過很長時間：線圈那一側斷開，等於只有電池和電容器。電容器充電，一側 $+Q$、另一側 $-Q$，達到穩定狀態。
2. $t = 0$ 時把開關切到 A：電池斷開，等於不存在，只剩線圈和電容器構成一個迴路。

- 線圈的特性用**電感（インダクタンス，inductance）$L$** 表示；電容器的特性用**電容（静電容量，capacitance）$C$** 表示。

**會發生什麼**（[▶ 14:00](https://youtu.be/HPfbLinQP8c?t=840)）：正負電荷互相吸引，正電荷沿導線流過去要和負電荷中和；但不會剛好停在 0，而是**衝過頭**，變成相反的符號（原本 $+Q$ 那一側變成 $-Q$），然後再流回來。電荷來回移動，電流方向也來回反轉 → 振動。這種電路叫 **LC 電路**。

### 2.2 先定義方向，再列方程式

[▶ 15:30](https://youtu.be/HPfbLinQP8c?t=930)

`【口頭】` 電路問題的基本是 **Kirchhoff 定律**。交流電的電流、電壓方向會變，所以**一開始就要把正方向定義好**；解出來若是負的，就表示實際方向相反。方向可以任意定義，但定了就要照它算到底。

本題的定義：

- **電流 $I$**：正電荷流動的方向（實際上是帶負電的電子反向流動，但電流的定義是正電荷流向）。從電容器 $+Q$ 那一側流出的方向為正。
- **電容器電壓 $V_C$**：$+Q$ 那一側電位高，依此定義方向。$Q = CV$，所以

$$
V_C = \frac{Q}{C}
$$

- **線圈電壓 $V_L$**（[▶ 18:30](https://youtu.be/HPfbLinQP8c?t=1110)）：線圈產生與**電流的時間變化成正比**的**逆電動勢（逆起電力，back EMF）**，比例係數就是電感 $L$。逆電動勢的方向和電流方向相反，但 $V_L$ 的定義方向和它相反，所以要加負號：

$$
V_L = -L\frac{dI}{dt}
$$

### 2.3 電荷的單振動方程式

[▶ 20:00](https://youtu.be/HPfbLinQP8c?t=1200)

**Kirchhoff 定律**：

- 電流：迴路只有一圈，不分流，處處都是 $I$。
- 電壓：從某點出發把電壓一路加起來，繞一圈回到原點，總和為 0：

$$
V_C + V_L = 0 \quad \Longrightarrow \quad \frac{Q}{C} - L\frac{dI}{dt} = 0
$$

**$Q$ 與 $I$ 的關係**（[▶ 21:30](https://youtu.be/HPfbLinQP8c?t=1290)）：電流 = 單位時間通過的電荷量。這裡要小心符號：$dQ/dt > 0$ 表示 $Q$ 增加；但我們定義的正電流是**電荷離開**電容器的方向，也就是 $Q$ 減少時電流為正，所以

$$
I = -\frac{dQ}{dt}
$$

`【口頭】` 這個負號來自一開始對 $+Q$ 和電流方向的定義。所以一定要先把方向定清楚再列式。

代入得

$$
L\frac{d^2Q}{dt^2} = -\frac{Q}{C}
\quad \Longrightarrow \quad
\frac{d^2Q}{dt^2} = -\frac{1}{LC}Q
$$

（老師板書時先寫成 $\sqrt{LC}$ 又當場更正為 $\dfrac{1}{LC}$。）

和 $\ddot{x} = -\omega^2 x$ **數學上完全同形**，所以

$$
\omega = \frac{1}{\sqrt{LC}}, \qquad Q = A\cos\left(\frac{t}{\sqrt{LC}} + \alpha\right)
$$

含兩個任意常數，是一般解。

- 電容器電壓 $V_C = Q/C$：除以常數 $C$ 仍是任意常數，所以也是 $\cos$ 形式的振動。
- 電流 $I = -dQ/dt$：$\cos$ 微分變 $\sin$，電流也做單振動，正負來回。

> LC 電路中，電荷、電壓、電流都做單振動，理想上**永遠持續**。

### 2.4 應用：時鐘；實際上會衰減

[▶ 27:00](https://youtu.be/HPfbLinQP8c?t=1620)

`【口頭】`

- **時鐘**：適當選線圈和電容器，讓週期 $T = 2\pi/\omega = 2\pi\sqrt{LC}$ 剛好 1 秒，電流就每秒來回一次。偵測電壓就得到每秒振一次的**振盪器（発振器）**，這是電子時鐘最基本的原理。電腦裡也有各種振盪電路產生固定時間間隔。
- **實際上會衰減**（[▶ 28:30](https://youtu.be/HPfbLinQP8c?t=1710)）：導線有微小電阻，產生 **Joule 熱**，電能變成熱能散出去，振動越來越小。單擺也一樣：支點的摩擦、空氣阻力等，現實中都會衰減。

---

## 3. §2 阻尼振動與強制振動（導入）

[▶ 28:36](https://youtu.be/HPfbLinQP8c?t=1716)

`【口頭】`

- 盪鞦韆時什麼都不做，振幅會慢慢變小 → **阻尼振動（減衰振動，damped oscillation）**。
- 小孩盪鞦韆時大人從後面推，就能讓振動持續。「推」是對鞦韆注入能量。對振動系統施加外力，物理上叫**強制振動（強制振動，forced oscillation）**。電路也可以從外部注入能量讓振動持續。
- 一般重要的是兩者的組合：**有阻力的強制振動**（下一回）。

---

## 4. §2.1 阻尼振動

[▶ 30:54](https://youtu.be/HPfbLinQP8c?t=1854)

### 4.1 與速度成正比的阻力：運動方程式

[▶ 31:40](https://youtu.be/HPfbLinQP8c?t=1900)

阻尼可以用各種模型考慮，這裡用最初的**水平彈簧**為例：質量 $m$、彈簧常數 $k$，從平衡點伸長 $x$，恢復力 $-kx$。

**阻力的來源**：和地面的摩擦、空氣阻力、彈簧伸縮時的內部摩擦……很多種。物理上先考慮**一階近似**：哪個效應是主要的？

- 以空氣阻力為例：拉到最遠的一瞬間速度為 0，沒有風阻；經過原點附近速度最快，阻力也最大。所以可以想像**阻力與速度成正比**。

**模型**：阻力

$$
R = -\Gamma\frac{dx}{dt}
$$

（$\Gamma > 0$；質點往正方向動時阻力往負方向，所以有負號。）

**為了數學方便的改寫**（[▶ 37:00](https://youtu.be/HPfbLinQP8c?t=2220)）：

- 令 $\Gamma = 2m\gamma$（純粹為了後面式子簡潔）。
- 沒有阻力時的角振動數 $\omega_0 = \sqrt{k/m}$，即 $k = m\omega_0^2$。

**運動方程式**：

$$
m\frac{d^2x}{dt^2} = -m\omega_0^2 x - 2m\gamma\frac{dx}{dt}
$$

全部除以 $m$ 並整理：

$$
\frac{d^2x}{dt^2} + 2\gamma\frac{dx}{dt} + \omega_0^2 x = 0
$$

- 這仍是**二階線性微分方程式**。
- 和單振動的差別只有多了 $2\gamma\,dx/dt$ 這一項（速度阻力）。$\gamma = 0$ 時就回到單振動。

### 4.2 用複數指數函數法求解，以及「哪裡錯了」

[▶ 43:37](https://youtu.be/HPfbLinQP8c?t=2617)

照上一回的方針：

1. 換成同形的複數方程式 $\ddot{z} + 2\gamma\dot{z} + \omega_0^2 z = 0$。
2. 假設 $z = Ae^{pt}$（$A$、$p$ 是複數）。
3. 解完取實部 $x = \mathrm{Re}\,z$；二階方程式的一般解要含 2 個任意常數。

**代入**：

$$
A\left(p^2 + 2\gamma p + \omega_0^2\right)e^{pt} = 0
$$

$A = 0$ 是無意義的解（質點靜止），$e^{pt} \ne 0$，所以

$$
p^2 + 2\gamma p + \omega_0^2 = 0
\quad \Longrightarrow \quad
p = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2}
$$

兩個解：

$$
z_1 = A_1 e^{-\gamma t}e^{-\sqrt{\gamma^2 - \omega_0^2}\,t}, \qquad z_2 = A_2 e^{-\gamma t}e^{+\sqrt{\gamma^2 - \omega_0^2}\,t}
$$

- 獨立嗎？指數上的正負號不同，乘常數無法互換 → 獨立。
- 線性 ⇒ 相加仍是解：$z = z_1 + z_2$，含兩個複數任意常數 $A_1$、$A_2$，是複數方程式的一般解。

接著「取實部」：令 $A_1$、$A_2$ 的實部為 $R_1$、$R_2$，

$$
x = e^{-\gamma t}\left(R_1 e^{-\sqrt{\gamma^2 - \omega_0^2}\,t} + R_2 e^{\sqrt{\gamma^2 - \omega_0^2}\,t}\right)
$$

看起來含兩個實數任意常數，解完了？

`【課堂討論】`（[▶ 49:30](https://youtu.be/HPfbLinQP8c?t=2970)）老師說這其實是**錯的**，問最後一步哪裡有問題。學生回答：**根號裡可能是負的**。

- 若 $\gamma^2 - \omega_0^2 < 0$，指數上是虛數，$e^{\pm i(\cdots)t}$ 本身是複數，不能只取 $A$ 的實部就當作 $z$ 的實部。
- 若 $\gamma^2 - \omega_0^2 = 0$，兩個指數都變成 $e^0 = 1$，$z = \left(A_1 + A_2\right)e^{-\gamma t}$，兩個常數相加只算**一個**任意常數 → 不是一般解，還要再找一個獨立解。

所以要分**三種情形**。這不只是數學上根號內正負的差別，物理現象也完全不同。

### 4.3 (1) 阻力小：$\gamma < \omega_0$（狹義的阻尼振動）

[▶ 52:50](https://youtu.be/HPfbLinQP8c?t=3170)

$\gamma$、$\omega_0$ 都是正的（阻力係數為正，$\omega_0 = \sqrt{k/m}$），所以 $\gamma^2 - \omega_0^2 < 0$ ⇔ $\gamma < \omega_0$，即**阻力小**的情形。

定義正的量

$$
\omega' = \sqrt{\omega_0^2 - \gamma^2} > 0
$$

則 $\sqrt{\gamma^2 - \omega_0^2} = \sqrt{-\omega'^2} = i\omega'$，複數一般解為

$$
z = e^{-\gamma t}\left(A_1 e^{i\omega' t} + A_2 e^{-i\omega' t}\right)
$$

**取實部**（[▶ 56:30](https://youtu.be/HPfbLinQP8c?t=3390)）：$A_1$、$A_2$ 和指數都是複數，要把乘積展開分出實部。令 $A_1 = R_1 + iI_1$、$A_2 = R_2 + iI_2$，用 $e^{\pm i\omega' t} = \cos\omega' t \pm i\sin\omega' t$：

$$
z = e^{-\gamma t}\left[\left(R_1 + iI_1\right)\left(\cos\omega' t + i\sin\omega' t\right) + \left(R_2 + iI_2\right)\left(\cos\omega' t - i\sin\omega' t\right)\right]
$$

展開整理：

- 實部：$e^{-\gamma t}\left[\left(R_1 + R_2\right)\cos\omega' t + \left(-I_1 + I_2\right)\sin\omega' t\right]$
- 虛部：$e^{-\gamma t}\left[\left(R_1 - R_2\right)\sin\omega' t + \left(I_1 + I_2\right)\cos\omega' t\right]$

$R_1 + R_2$、$-I_1 + I_2$ 都是任意實數，重新命名為 $B_1$、$B_2$：

$$
x = \mathrm{Re}\,z = e^{-\gamma t}\left(B_1\cos\omega' t + B_2\sin\omega' t\right)
$$

兩個任意常數、實函數 → 一般解。

**合成成一個三角函數**（[▶ 1:00:30](https://youtu.be/HPfbLinQP8c?t=3630)）：和上一回一樣，$(B_1, B_2)$ 是平面上的任意點，改用極座標 $B_1 = A\cos\alpha$、$B_2 = A\sin\alpha$（實際的值由初始條件決定），用加法定理：

$$
x = Ae^{-\gamma t}\left(\cos\alpha\cos\omega' t + \sin\alpha\sin\omega' t\right) = Ae^{-\gamma t}\cos\left(\omega' t - \alpha\right)
$$

也就是

$$
x = Ae^{-\gamma t}\cos\left(\sqrt{\omega_0^2 - \gamma^2}\,t - \alpha\right)
$$

**物理意義**（[▶ 1:04:31](https://youtu.be/HPfbLinQP8c?t=3871)）：

1. **角振動數變小、週期變長**：$\omega' = \sqrt{\omega_0^2 - \gamma^2} < \omega_0$，

$$
T' = \frac{2\pi}{\omega'} = \frac{2\pi}{\sqrt{\omega_0^2 - \gamma^2}} > T_0 = \frac{2\pi}{\omega_0}
$$

有阻力時振動變慢。

2. **振幅隨時間衰減**：三角函數前面的 $Ae^{-\gamma t}$ 可以看成振幅，$t = 0$ 時為 $A$，$t \to \infty$ 時趨近 0（指數衰減）。

### 4.4 衰減時間、衰減率與半衰期

[▶ 1:08:00](https://youtu.be/HPfbLinQP8c?t=4080)

自然界有很多以指數衰減的現象，因此定義：

- **衰減時間（減衰時間）$\tau_d$**：從任一時刻 $t_0$ 起，振幅變成 $1/e$ 倍所需的時間（$e = 2.718\ldots$）：

$$
Ae^{-\gamma\left(t_0 + \tau_d\right)} = e^{-1}\cdot Ae^{-\gamma t_0}
\quad \Longrightarrow \quad
e^{-\gamma\tau_d} = e^{-1}
\quad \Longrightarrow \quad
\tau_d = \frac{1}{\gamma}
$$

阻力參數 $\gamma$ 的倒數就是衰減時間。

- **衰減率（減衰率，decay rate）**：衰減時間的倒數，$= \gamma$。
- $t_0$ 在計算中消掉了：**從哪一刻開始算都一樣**。

**半衰期**（[▶ 1:11:00](https://youtu.be/HPfbLinQP8c?t=4260)）`【口頭】`：老師提到核電廠事故後大家常聽到的「半衰期」。原子核衰變是機率過程：數量達 Avogadro 數級的原子核中，某一個隨機地衰變、放出輻射；宏觀統計上，衰變按指數進行。數量變成 $\frac{1}{2}$ 的時間叫**半衰期**；物理上的衰減時間則是變成 $\frac{1}{e}$ 的時間，兩者只差一個常數倍。

以下**不是逐字稿內容**，是依上面定義推出的：令 $e^{-\gamma t_{1/2}} = \frac{1}{2}$，得 $t_{1/2} = \dfrac{\ln 2}{\gamma} = \left(\ln 2\right)\tau_d \approx 0.693\,\tau_d$。老師只說「計算一下就知道差幾倍」。

**圖**（[▶ 1:14:30](https://youtu.be/HPfbLinQP8c?t=4470)）：初始拉開 $x_0$、靜靜放手（初速 0）時，曲線在 $\pm Ae^{-\gamma t}$ 的包絡線內振動、越來越小，相鄰峰的間隔是 $T'$。老師畫了兩條：黃色是阻力小，紅色是阻力較大（週期較長、衰減較快）。這就是我們日常經驗中的衰減振動。

### 4.5 (2) 阻力大：$\gamma > \omega_0$（過阻尼）

[▶ 1:17:00](https://youtu.be/HPfbLinQP8c?t=4620)

根號內為正，$z$ 的指數都是實數，可以直接取實部。令 $a_1 = \mathrm{Re}\,A_1$、$a_2 = \mathrm{Re}\,A_2$：

$$
x = a_1 e^{-\left(\gamma - \sqrt{\gamma^2 - \omega_0^2}\right)t} + a_2 e^{-\left(\gamma + \sqrt{\gamma^2 - \omega_0^2}\right)t}
$$

令

$$
\lambda_1 = \gamma - \sqrt{\gamma^2 - \omega_0^2}, \qquad \lambda_2 = \gamma + \sqrt{\gamma^2 - \omega_0^2}
$$

（由 $\gamma$、$\omega_0$ 決定的**常數**，不是任意常數），則

$$
x = a_1 e^{-\lambda_1 t} + a_2 e^{-\lambda_2 t}
$$

- 兩項都是**指數衰減**。
- $0 < \lambda_1 < \lambda_2$：$\lambda_2$ 那一項衰減快，$\lambda_1$ 那一項衰減慢。（$\lambda_1 > 0$ 因為 $\sqrt{\gamma^2 - \omega_0^2} < \gamma$。）

**代入初始條件**（[▶ 1:22:08](https://youtu.be/HPfbLinQP8c?t=4928)）：這是本課第一次實際代初始條件。二階方程式有 2 個任意常數，所以需要 2 個條件：初位置與初速度。考慮拉開 $x_0$ 後靜靜放手：

$$
x\left(0\right) = x_0, \qquad \left.\frac{dx}{dt}\right|_{t=0} = 0
$$

代入：

$$
a_1 + a_2 = x_0, \qquad -\lambda_1 a_1 - \lambda_2 a_2 = 0
$$

解聯立方程式：

$$
a_1 = \frac{\lambda_2}{\lambda_2 - \lambda_1}x_0, \qquad a_2 = -\frac{\lambda_1}{\lambda_2 - \lambda_1}x_0
$$

$$
x = \frac{x_0}{\lambda_2 - \lambda_1}\left(\lambda_2 e^{-\lambda_1 t} - \lambda_1 e^{-\lambda_2 t}\right)
$$

這裡已經沒有任意常數，形狀完全由初始條件決定。

**形狀**：衰減慢、係數為正的 $\lambda_1$ 項，加上衰減快、係數為負的 $\lambda_2$ 項。結果是從 $x_0$ 出發（初速 0）、**不越過原點**、慢慢回到 0 的曲線。

`【口頭】` 想像阻尼振動的阻力越來越大，週期越來越長；最後阻力大到不越過原點，只能慢吞吞地回到 0。例如把彈簧和球泡在**油**裡。這叫**過阻尼（過減衰，overdamping）**。

### 4.6 (3) 臨界：$\gamma = \omega_0$（臨界阻尼）

[▶ 1:27:53](https://youtu.be/HPfbLinQP8c?t=5273)

(1) 和 (2) 的交界。特性方程式有**重根** $p = -\gamma$，$z = Ae^{-\gamma t}$，取實部後只有一個任意常數 → 不是一般解，需要另一個獨立解。

**假設**：$x = e^{-\gamma t}$ 確實是解。找一個「乘上某個函數」形式的解：

$$
x = u\left(t\right)e^{-\gamma t}
$$

微分：

$$
\dot{x} = \left(\dot{u} - \gamma u\right)e^{-\gamma t}, \qquad \ddot{x} = \left(\ddot{u} - 2\gamma\dot{u} + \gamma^2 u\right)e^{-\gamma t}
$$

代入 $\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = 0$，除以 $e^{-\gamma t}$：

$$
\ddot{u} - 2\gamma\dot{u} + \gamma^2 u + 2\gamma\dot{u} - 2\gamma^2 u + \omega_0^2 u = \ddot{u} + \left(\omega_0^2 - \gamma^2\right)u = 0
$$

而 $\omega_0^2 - \gamma^2 = 0$，所以

$$
\frac{d^2u}{dt^2} = 0 \quad \Longrightarrow \quad u = Ct + D
$$

（$C$、$D$ 是任意常數。）因此一般解

$$
x = \left(Ct + D\right)e^{-\gamma t}
$$

- 原本找到的 $De^{-\gamma t}$ 是其中一個解；乘上 $t$ 的 $Cte^{-\gamma t}$ 是另一個獨立解，兩者相加。

**初始條件** $x\left(0\right) = x_0$、$\dot{x}\left(0\right) = 0$（老師說「自己算」）：

$$
x = x_0\left(1 + \gamma t\right)e^{-\gamma t}
$$

（驗算：$D = x_0$；$\dot{x}\left(0\right) = C - \gamma D = 0 \Rightarrow C = \gamma x_0$。）

這叫**臨界阻尼（臨界減衰，critical damping）**。形狀和過阻尼很像（從 $x_0$ 出發、不越過原點），但函數形式完全不同。

### 4.7 三種情形的圖

[▶ 1:31:58](https://youtu.be/HPfbLinQP8c?t=5518)

老師把三種情形畫在同一張圖上（初始條件都是 $x\left(0\right) = x_0$、初速 0）：

- 阻力從小慢慢加大（黃 → 紅），阻尼振動的週期越來越長；到某個程度，只會稍微潛到原點下面一點。
- 剛好**不再越過原點的界限** = 臨界阻尼（橘色）。
- 阻力再大，回到 0 的速度反而**更慢** = 過阻尼（藍色）。

> 臨界阻尼是「不振動又回得最快」的分界：比它小會振動，比它大回得更慢。

---

## 5. 一頁速查表

**單擺**：$\ddot{\theta} = -\dfrac{g}{L}\sin\theta$（不是單振動）；小振幅 $\sin\theta \approx \theta$ ⇒ $\omega = \sqrt{g/L}$。

**LC 電路**

- $V_C = Q/C$，$V_L = -L\,dI/dt$，$I = -dQ/dt$（符號依方向定義）。
- Kirchhoff：$V_C + V_L = 0$ ⇒ $\ddot{Q} = -\dfrac{1}{LC}Q$，$\omega = \dfrac{1}{\sqrt{LC}}$。

**阻尼振動方程式**

$$
\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = 0, \qquad \Gamma = 2m\gamma,\ \omega_0 = \sqrt{k/m}
$$

特性方程式 $p^2 + 2\gamma p + \omega_0^2 = 0$ ⇒ $p = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2}$。

| 情形 | 條件 | 一般解 | 特徵 |
|---|---|---|---|
| 阻尼振動 | $\gamma < \omega_0$ | $Ae^{-\gamma t}\cos\left(\omega' t - \alpha\right)$，$\omega' = \sqrt{\omega_0^2 - \gamma^2}$ | 振動、振幅衰減、$T' > T_0$ |
| 過阻尼 | $\gamma > \omega_0$ | $a_1e^{-\lambda_1 t} + a_2e^{-\lambda_2 t}$，$\lambda_{1,2} = \gamma \mp \sqrt{\gamma^2 - \omega_0^2}$ | 不越過原點，慢慢回來 |
| 臨界阻尼 | $\gamma = \omega_0$ | $\left(Ct + D\right)e^{-\gamma t}$ | 不振動的分界 |

關鍵一步：

- 阻尼振動：$A_1$、$A_2$ 和 $e^{\pm i\omega' t}$ 都是複數 → 展開乘積再取實部，不能只取 $A$ 的實部。
- 臨界：令 $x = ue^{-\gamma t}$，代入得 $\ddot{u} + \left(\omega_0^2 - \gamma^2\right)u = 0 \Rightarrow \ddot{u} = 0$。

**衰減時間** $\tau_d = 1/\gamma$（振幅變為 $1/e$），衰減率 $= \gamma$。

**初始條件 $x(0) = x_0$、$\dot{x}(0) = 0$ 的解**

- 過阻尼：$x = \dfrac{x_0}{\lambda_2 - \lambda_1}\left(\lambda_2 e^{-\lambda_1 t} - \lambda_1 e^{-\lambda_2 t}\right)$
- 臨界：$x = x_0\left(1 + \gamma t\right)e^{-\gamma t}$

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 阻尼振動的齊次解 | 第 4 回強制振動：齊次方程式的一般解（暫態），長時間後衰減掉 |
| 先定義方向再列 Kirchhoff 方程式 | 第 5 回 LCR 電路加交流電動勢 |
| 鞦韆、外力注入能量 | 第 4 回強制振動；第 6 回外力做的功與吸收能量 |
| 單擺的小振幅近似 | 第 7 回位能極小點附近的 Taylor 展開（調和近似） |

---

## 附：本集一句話總結

> **單擺只在小振幅時是單振動，LC 電路則和彈簧完全同形（$\omega = 1/\sqrt{LC}$）；加上速度阻力後，特性方程式的判別式 $\gamma^2 - \omega_0^2$ 決定三種完全不同的運動：會振動並衰減的阻尼振動、不振動慢慢回來的過阻尼，以及兩者之間的臨界阻尼。**

---

*筆記依據前川覺「振動・波動論」第 3 回講義錄影逐字稿（YouTube 日語自動字幕，1:34:57）整理。板書影格因 YouTube 存取限制本次未核對。*
