---
course: 理論力學（一）（中興大學物理系，林立）
episode: 39
lecture: 13-2（拉氏力學例題四五）
date: —
video: https://youtu.be/JsQ18dILUh8
notes: 課本 `Thornton & Marion` Ch. 7 §7.4 Example 7.6 (pp. 243–245)
---

# 第 39 集 · 13-2：拉氏力學例題四五（球面擺定性分析與加速車廂中的單擺） [▶ 影片](https://youtu.be/JsQ18dILUh8)

← 上一集：[38](38-lagrangian-examples-cone-and-spherical-pendulum.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[40](40-lagrangian-examples-rotating-support-and-parabolic-wire.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 39 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:50，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.4 Example 7.6, pp. 243–245
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「球面擺」聽成「求面板／球面板」、「單擺」聽成「單板／乾乾」、「守恆量」聽成「手本量／手逢量／手衡量／手同量／手環量」、「能量 $E$」聽成「大血的1／一」、「$U_{\text{eff}}$（U effective）」聽成「u effective／unifactive」、「$\dot\phi$」聽成「C dot／z dot／3 dot／V dot」、「重力加速度 $g$」聽成「7」、「等效重力加速度 $g_{\text{eff}}$」聽成「che effective」、「鉛直（面）」聽成「牽直／千直／牽扯面／牽平」、「水平」聽成「翡平」、「支點」聽成「G點」、「擺繩」聽成「百生／百層」、「拉氏量」聽成「拉適量／拉施量」、「Euler–Lagrange 方程」聽成「Oil de la Branche／Oil Lagrange／Oriola-Gun's／Polumne Lagrange」、「$\tilde L$」聽成「L-Trito」、「顯函數」聽成「顯反數」、「時間平移不變」聽成「時間平易不变」、「小振幅震盪」聽成「小政府陣仗」、「和差化積（實為和角公式）」聽成「核差化基／核差化計」、「$\arctan$」聽成「octangin／Arctangin」、「$\tan$」聽成「tangin／tension」、「張力」聽成「張立」、「簡諧震盪」聽成「解写震荡」等。12:40–14:40、17:00–18:35、22:50–24:35、29:05–30:20、39:35–42:40 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 前半段用兩個守恆量把[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md)的**球面擺**做完定性與定量分析；後半段進入例題五——**等加速車廂中的單擺**。這是我們第一次遇到**顯含時間的拉氏量** $L\left(\theta, \dot\theta; t\right)$，並藉由算出新的平衡角 $\theta_0 = -\arctan\left(a/g\right)$ 與小角度擺動週期 $T = 2\pi\sqrt{l/\sqrt{a^2+g^2}}$，帶出廣義相對論的出發點——**等效原則（equivalence principle）**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題四（續）：球面擺的定性與定量分析](#1-例題四續球面擺的定性與定量分析)
  - [1.1 有效位能曲線與極小值](#11-有效位能曲線與極小值)
  - [1.2 運動軌跡定性分析與定量積分步驟](#12-運動軌跡定性分析與定量積分步驟)
- [2. 例題五：等加速車廂中的單擺與等效原則](#2-例題五等加速車廂中的單擺與等效原則)
  - [2.1 在慣性系中寫坐標與顯含時間的拉氏量](#21-在慣性系中寫坐標與顯含時間的拉氏量)
  - [2.2 推導運動方程與特例檢驗](#22-推導運動方程與特例檢驗)
  - [2.3 求平衡位置與等效原則](#23-求平衡位置與等效原則)
  - [2.4 平衡位置附近的小角度震盪與週期](#24-平衡位置附近的小角度震盪與週期)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 例題四（續）：球面擺的 $U_{\text{eff}}\left(\theta\right)$ 畫圖、定性與定量分析 | [▶ 00:00](https://youtu.be/JsQ18dILUh8?t=0) | 【口頭】 |
| 例題五：等加速車廂中的單擺——慣性系坐標與 $L\left(\theta, \dot\theta; t\right)$ | [▶ 08:04](https://youtu.be/JsQ18dILUh8?t=484) | §7.4 Example 7.6, Fig. 7-4 (pp. 243–244) |
| 推導 EL 方程、求平衡角 $\theta_0$ 與等效原則 | [▶ 24:39](https://youtu.be/JsQ18dILUh8?t=1479) | §7.4 Example 7.6, Eqs. (7.36)–(7.38) (p. 244) ＋ 【口頭】等效原則 |
| 圍繞平衡角 $\theta_0$ 的小角度震盪與等效重力加速度 $g_{\text{eff}}$ | [▶ 37:46](https://youtu.be/JsQ18dILUh8?t=2266) | §7.4 Example 7.6, Eqs. (7.39)–(7.42) (pp. 244–245) |

> 符號對照：
> - 球面擺延續[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md)，擺長記為 $l$、角動量守恆量記為 $\ell_0$、夾角 $\theta$ 從**鉛直向下**量起。
> - 等加速車廂單擺：課本 Example 7.6（Fig. 7-4, pp. 243–245）與課堂一樣把擺繩**往右偏**定義為 $\theta > 0$（平衡角皆為 $\tan\theta_e = -a/g$，課本記平衡角為 $\theta_e$、微偏角為 $\eta$、擺長為 $\ell$）；差別在課本 $y$ 軸**鉛直向上**（$y = -\ell\cos\theta$），課堂 $y$ 軸**鉛直向下**（$y = +l\cos\theta$），兩者重力位能皆為 $U = -mgl\cos\theta$。

---

## 1. 例題四（續）：球面擺的定性與定量分析

### 1.1 有效位能曲線與極小值

[▶ 00:00](https://youtu.be/JsQ18dILUh8?t=0)

接續[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md)得到的兩個守恆量（擺長 $l$、$\theta$ 從鉛直向下量起，並假設 $\ell_0 \neq 0$）：

$$
\ell_0 = ml^2\sin^2\theta\,\dot\phi = \text{常數}, \qquad
\frac{1}{2}ml^2\dot\theta^2 + \underbrace{\frac{\ell_0^2}{2ml^2\sin^2\theta} - mgl\cos\theta}_{\equiv\,U_{\text{eff}}\left(\theta\right)} = E = \text{常數}
$$

把 $U_{\text{eff}}\left(\theta\right)$ 移到右邊，得：

$$
\frac{1}{2}ml^2\dot\theta^2 = E - U_{\text{eff}}\left(\theta\right) \ge 0
$$

因此，擺錘可活動的角度範圍必須滿足 $U_{\text{eff}}\left(\theta\right) \le E$。定性畫出 $U_{\text{eff}}\left(\theta\right)$ 在 $0 < \theta \le \dfrac{\pi}{2}$ 區間內的曲線 [▶ 01:10](https://youtu.be/JsQ18dILUh8?t=70)：
1. **第二項 $-mgl\cos\theta$**：在 $\theta = 0$ 處為 $-mgl$，隨 $\theta$ 增加單調上升至 $\theta = \dfrac{\pi}{2}$ 處等於 $0$。
2. **第一項 $\dfrac{\ell_0^2}{2ml^2\sin^2\theta}$**：當 $\theta \to 0^+$ 時分母趨近 $0^+$，該項發散到 $+\infty$；在 $\theta = \dfrac{\pi}{2}$ 處降為有限正值 $\dfrac{\ell_0^2}{2ml^2}$。
3. **兩項相加 $U_{\text{eff}}\left(\theta\right)$**：令一階導數為零檢查是否存在極小值：
   $$
   \frac{d}{d\theta}U_{\text{eff}}\left(\theta\right) = -\frac{\ell_0^2\cos\theta}{ml^2\sin^3\theta} + mgl\sin\theta = 0
   \quad\Longrightarrow\quad
   m^2gl^3\sin^4\theta = \ell_0^2\cos\theta
   $$
   （註：黑板上簡寫整理時漏寫了 $m$ 的平方，這裡依前一行量綱核對補回正確的 $m^2$。）

> 以下**不是逐字稿內容**，是依上式確認極小值必存在且唯一的理由：在區間 $\left(0, \dfrac{\pi}{2}\right)$ 上，左邊 $m^2gl^3\sin^4\theta$ 由 $0$ 嚴格遞增到 $m^2gl^3 > 0$，右邊 $\ell_0^2\cos\theta$ 由 $\ell_0^2 > 0$ 嚴格遞減到 $0$，因此必有**唯一交點** $\theta_* \in \left(0, \dfrac{\pi}{2}\right)$ 使 $U_{\text{eff}}'\left(\theta_*\right) = 0$，且為凹向上的極小值（對應等高圓錐擺運動）。

---

### 1.2 運動軌跡定性分析與定量積分步驟

[▶ 03:49](https://youtu.be/JsQ18dILUh8?t=229)

- **定性分析**：由初始條件決定的能量線 $E$ 與「碗狀」的 $U_{\text{eff}}\left(\theta\right)$ 交於 $\theta_{\min}$ 與 $\theta_{\max}$，所以擺錘的運動特徵如下：
  1. 夾角 $\theta$ 永遠在 $\theta_{\min} \le \theta \le \theta_{\max}$ 之間上下來回擺盪；
  2. 因 $\ell_0 = ml^2\sin^2\theta\,\dot\phi$ 守恆（設 $\ell_0 > 0$），$\dot\phi$ 恆正不變號，擺錘持續單向繞 $z$ 軸旋轉；
  3. **轉速隨夾角變化**：$\theta$ 較大時 $\sin^2\theta$ 較大，$\left|\dot\phi\right|$ 較小（繞得較慢）；$\theta$ 較小時 $\sin^2\theta$ 較小，$\left|\dot\phi\right|$ 較大（繞得較快）。
- **定量求解原則** [▶ 06:54](https://youtu.be/JsQ18dILUh8?t=414)：
  $$
  \frac{d\theta}{dt} = \pm\sqrt{\frac{2}{ml^2}\left[E - U_{\text{eff}}\left(\theta\right)\right]}
  \quad\Longrightarrow\quad
  dt = \pm\frac{d\theta}{\sqrt{\dfrac{2}{ml^2}\left[E - U_{\text{eff}}\left(\theta\right)\right]}}
  $$
  積分（雖不見得好做，但原則上可做）得 $t\left(\theta\right)$ $\to$ 反解得 $\theta\left(t\right)$ $\to$ 代入第一個守恆量得 $\dot\phi\left(t\right)$ $\to$ 再積分得 $\phi\left(t\right)$。若想知道擺繩張力，改走方法二即可。

---

## 2. 例題五：等加速車廂中的單擺與等效原則

### 2.1 在慣性系中寫坐標與顯含時間的拉氏量

[▶ 08:04](https://youtu.be/JsQ18dILUh8?t=484)

**題目**：一節車廂相對於地面沿水平 $+x$ 方向以等加速度 $a > 0$ 運動，車廂天花板懸掛一個擺長為 $l$、擺錘質量為 $m$ 的平面單擺（無摩擦、無空氣阻力、忽略擺繩質量）。本題重點在於引出**等效原則**，不求張力，因此走**方法一**（只有一個獨立廣義坐標 $\theta$，從鉛直向下往右偏為正）。

**關鍵第一步：必須相對於慣性系（地面）寫坐標！** [▶ 10:17](https://youtu.be/JsQ18dILUh8?t=617)
車廂本身有加速度，**不是**慣性系！在地面慣性系中（$x$ 軸水平向右、$y$ 軸**鉛直向下**）：
- 支點在 $x$ 方向做等加速度運動：$x_{\text{支}}\left(t\right) = x\left(0\right) + v_0 t + \dfrac{1}{2}at^2$；
- 擺錘相對於支點的位置為 $\left(+l\sin\theta,\, +l\cos\theta\right)$，因此擺錘在地面慣性系中的坐標為：
  $$
  \begin{cases}
  x\left(t\right) = \left(x\left(0\right) + v_0 t + \dfrac{1}{2}at^2\right) + l\sin\theta \\
  y\left(t\right) = +l\cos\theta
  \end{cases}
  $$
  （註：老師最初把 $y\left(t\right)$ 誤寫了負號，於 [▶ 14:42](https://youtu.be/JsQ18dILUh8?t=882) 自行檢查並更正為 $+l\cos\theta$。）

老師指出：**可以不失一般性地令 $x\left(0\right) = 0$、$v_0 = 0$**，並留給大家思考「何故？」。

> 以下**不是逐字稿內容**，是依慣性系選取的自由度推論的：
> 1. 令 $x\left(0\right) = 0$：只是把地面慣性系的原點選在 $t = 0$ 時支點所在位置（空間平移不變）。
> 2. 令 $v_0 = 0$：相對於地面以等速 $v_0$ 運動的參考系**仍然是慣性系**（見[第 36 集](36-lagrangian-examples-pendulum-and-hemisphere.md)第 1 節），只要改選這個在 $t = 0$ 時與車廂瞬間相對靜止的慣性系即可使 $v_0 = 0$。（即使保留 $v_0 \neq 0$，多出的 $m v_0 l\dot\theta\cos\theta = \dfrac{d}{dt}\left(m v_0 l\sin\theta\right)$ 屬全微分項，對 EL 方程毫無貢獻。）

取 $x\left(0\right) = 0, v_0 = 0$，對時間微分得速度分量 [▶ 15:12](https://youtu.be/JsQ18dILUh8?t=912)：

$$
\dot x = at + l\dot\theta\cos\theta, \qquad \dot y = -l\dot\theta\sin\theta
$$

計算動能 $KE$ 與重力位能 $U$（取支點高度為位能零點，向下 $y > 0$ 故 $U = -mgy$）[▶ 18:40](https://youtu.be/JsQ18dILUh8?t=1120)：

$$
\begin{aligned}
KE &= \frac{1}{2}m\left(\dot x^2 + \dot y^2\right)
    = \frac{1}{2}m\left[\left(at + l\dot\theta\cos\theta\right)^2 + l^2\dot\theta^2\sin^2\theta\right] \\
   &= \frac{1}{2}m\left(l^2\dot\theta^2 + a^2t^2 + 2al\dot\theta\,t\cos\theta\right)
\end{aligned}
$$

$$
U = -mgy = -mgl\cos\theta
$$

因此拉氏量 $L \equiv KE - U$ 為：

$$
\boxed{L\left(\theta, \dot\theta;\, t\right) = \frac{1}{2}m\left(l^2\dot\theta^2 + a^2t^2 + 2al\dot\theta\,t\cos\theta\right) + mgl\cos\theta}
$$

> **【口頭】第一次遇到「顯含時間 $t$」的拉氏量！** [▶ 19:11](https://youtu.be/JsQ18dILUh8?t=1151)
> - 這是我們做到第五個例題以來，**第一個 $L$ 顯含時間 $t$**（寫作 $L\left(\theta, \dot\theta; t\right)$）的物理系統——$a^2t^2$ 與 $2al\dot\theta\,t\cos\theta$ 裡直接出現了 $t$！
> - **物理意義**：單擺本身是**非保守系統，能量不守恆**！因為外界有某個引擎機制一直在推動車廂做等加速運動，源源不絕地把能量灌進這個系統。
> - 但是**全宇宙的總能量仍然守恆**：推動車廂的外部機制灌進多少能量，它自己就耗損多少能量；整個孤立宇宙滿足時間平移不變性，故全宇宙能量守恆。

---

### 2.2 推導運動方程與特例檢驗

[▶ 24:39](https://youtu.be/JsQ18dILUh8?t=1479)

只有一個自由度 $\theta$，套用 EL 方程 $\dfrac{d}{dt}\dfrac{\partial L}{\partial\dot\theta} - \dfrac{\partial L}{\partial\theta} = 0$：

1. 先算 $\dfrac{\partial L}{\partial\dot\theta}$ 與其時間全微分（注意 $a$ 是常數，且對 $t\cos\theta$ 微分要用乘法規則與連鎖律）：
   $$
   \frac{\partial L}{\partial\dot\theta} = ml^2\dot\theta + mal\,t\cos\theta
   $$
   $$
   \frac{d}{dt}\frac{\partial L}{\partial\dot\theta} = ml^2\ddot\theta + mal\cos\theta - mal\,t\sin\theta\,\dot\theta
   $$
2. 再算 $\dfrac{\partial L}{\partial\theta}$：
   $$
   \frac{\partial L}{\partial\theta} = -mal\dot\theta\,t\sin\theta - mgl\sin\theta
   $$
3. 兩式相減，討厭的含 $t$ 項 $-mal\dot\theta\,t\sin\theta$ **剛好完全消掉**！[▶ 27:13](https://youtu.be/JsQ18dILUh8?t=1633)
   $$
   ml^2\ddot\theta + mal\cos\theta + mgl\sin\theta = 0
   $$

兩邊除以 $ml^2$，得運動方程：

$$
\boxed{\ddot\theta = -\frac{g}{l}\sin\theta - \frac{a}{l}\cos\theta}
$$

（**特例檢驗** [▶ 28:14](https://youtu.be/JsQ18dILUh8?t=1694)：若車廂靜止或等速運動即 $a = 0$，方程立刻退化為 $\ddot\theta = -\dfrac{g}{l}\sin\theta$，完全回到[第 36 集](36-lagrangian-examples-pendulum-and-hemisphere.md)正常單擺的運動方程！）

---

### 2.3 求平衡位置與等效原則

[▶ 30:54](https://youtu.be/JsQ18dILUh8?t=1854)

**求平衡位置 $\theta_0$**：平衡位置即角加速度為零（$\ddot\theta = 0$）的角度 $\theta = \theta_0$：

$$
\frac{g}{l}\sin\theta_0 + \frac{a}{l}\cos\theta_0 = 0 \quad\Longrightarrow\quad \boxed{\tan\theta_0 = -\frac{a}{g} < 0}
$$

即 $\theta_0 = -\arctan\left(\dfrac{a}{g}\right)$。因為一開始規定往右偏為 $\theta > 0$，負號代表平衡位置**往左（往車廂加速的反方向）傾斜**，其絕對值滿足 $\tan\left|\theta_0\right| = \dfrac{a}{g}$。

**等效原則（Equivalence Principle）** [▶ 35:41](https://youtu.be/JsQ18dILUh8?t=2141) 【口頭】：
> **相對於任何慣性系的加速度 $\vec{a}$ 之效應，等價於一個方向與加速度相反、大小相同的均勻重力場 $-\vec{a}$ 之效應。**（這是愛因斯坦廣義相對論的出發點！）

因此，車廂內的單擺除了受到地球鉛直向下的真實重力場 $\vec{g}$ 之外，還等效受到一個水平向左（與 $\vec{a}$ 相反）的均勻重力場 $-\vec{a}$。兩者向量相加成為**等效重力加速度** $\vec{g}_{\text{eff}} = \vec{g} - \vec{a}$：
- 方向：往左下方傾斜，與鉛直線夾角正是 $\left|\theta_0\right| = \arctan\left(\dfrac{a}{g}\right)$——這就是單擺的新平衡方向！
- 大小：$g_{\text{eff}} = \sqrt{a^2 + g^2}$。

---

### 2.4 平衡位置附近的小角度震盪與週期

[▶ 37:46](https://youtu.be/JsQ18dILUh8?t=2266)

令擺錘在平衡位置 $\theta_0$ 附近做微小偏離：

$$
\theta\left(t\right) = \theta_0 + \delta\left(t\right), \qquad \left|\delta\left(t\right)\right| \ll 1
$$

因 $\theta_0$ 為常數，$\ddot\theta = \ddot\delta$。把 $\theta = \theta_0 + \delta$ 代入運動方程，用三角和角公式展開並對小角 $\delta$ 取至一階（$\cos\delta \approx 1$、$\sin\delta \approx \delta$）[▶ 43:16](https://youtu.be/JsQ18dILUh8?t=2596)：

$$
\begin{aligned}
\ddot\delta
&= -\frac{g}{l}\sin\left(\theta_0 + \delta\right) - \frac{a}{l}\cos\left(\theta_0 + \delta\right) \\
&= -\frac{g}{l}\left(\sin\theta_0\cos\delta + \cos\theta_0\sin\delta\right) - \frac{a}{l}\left(\cos\theta_0\cos\delta - \sin\theta_0\sin\delta\right) \\
&\approx \underbrace{\left(-\frac{g}{l}\sin\theta_0 - \frac{a}{l}\cos\theta_0\right)}_{=\,0\text{（平衡條件）}} - \frac{1}{l}\left(g\cos\theta_0 - a\sin\theta_0\right)\delta
\end{aligned}
$$

計算括號內的數值（小心 $\theta_0 < 0$ 的正負號！）[▶ 47:28](https://youtu.be/JsQ18dILUh8?t=2848)：
由 $\tan\left|\theta_0\right| = \dfrac{a}{g}$，畫出兩股為 $a, g$、斜邊為 $\sqrt{a^2 + g^2}$ 的直角三角形，並把 $\theta_0 < 0$ 的符號還原：

$$
\cos\theta_0 = +\frac{g}{\sqrt{a^2 + g^2}}, \qquad \sin\theta_0 = -\frac{a}{\sqrt{a^2 + g^2}}
$$

代入得：

$$
\ddot\delta = -\frac{1}{l}\left(\frac{g^2}{\sqrt{a^2 + g^2}} + \frac{a^2}{\sqrt{a^2 + g^2}}\right)\delta = -\frac{\sqrt{a^2 + g^2}}{l}\,\delta
$$

這是標準的簡諧震盪！因此小角度震盪的角頻率 $\omega$ 與週期 $T$ 為 [▶ 50:03](https://youtu.be/JsQ18dILUh8?t=3003)：

$$
\omega = \sqrt{\frac{\sqrt{a^2 + g^2}}{l}}, \qquad
\boxed{T = 2\pi\sqrt{\frac{l}{\sqrt{a^2 + g^2}}} = 2\pi\sqrt{\frac{l}{g_{\text{eff}}}}, \qquad g_{\text{eff}} \equiv \sqrt{a^2 + g^2}}
$$

與等效原則的預測**一模一樣**：只要把正常單擺週期公式 $T = 2\pi\sqrt{l/g}$ 中的 $g$ 換成等效重力加速度 $g_{\text{eff}} = \sqrt{a^2 + g^2}$ 即可！

> **【課本補充】**（`Thornton & Marion` §7.4 Example 7.6, Eqs. (7.36)–(7.42), pp. 243–245）：
> 課本以 $\theta = \theta_e + \eta$（$\tan\theta_e = -a/g$，Eq. (7.38)）做小角度展開，同樣推出 $\ddot\eta = -\dfrac{\sqrt{a^2+g^2}}{\ell}\eta$（Eq. (7.41)）與 $\omega^2 = \dfrac{\sqrt{a^2+g^2}}{\ell}$（Eq. (7.42)），並檢驗當 $a = 0$（車廂靜止）時 $\omega \to \sqrt{g/\ell}$。至於等效原則的物理詮釋，是老師本集的口頭補充。

---

## 3. 一頁速查表

| 例題 | 核心公式 / 結果 | 關鍵推導 / 物理意義 |
|---|---|---|
| **球面擺**（續） | $U_{\text{eff}}\left(\theta\right) = \dfrac{\ell_0^2}{2ml^2\sin^2\theta} - mgl\cos\theta$ | $\theta \in \left[\theta_{\min}, \theta_{\max}\right]$ 來回擺動；$\ell_0 = ml^2\sin^2\theta\,\dot\phi$ 使 $\dot\phi$ 不變號，且 $\theta$ 小時轉得快 |
| 球面擺有效位能極小值 | $m^2gl^3\sin^4\theta = \ell_0^2\cos\theta$ | 在 $\left(0, \pi/2\right)$ 有唯一解，對應等高圓錐擺 |
| **加速車廂單擺**：拉氏量 | $L\left(\theta, \dot\theta; t\right) = \frac{1}{2}m\left(l^2\dot\theta^2 + a^2t^2 + 2al\dot\theta\,t\cos\theta\right) + mgl\cos\theta$ | 須在**地面慣性系**列式；$L$ **顯含 $t$** $\Rightarrow$ 單擺能量不守恆（外力推車灌能量） |
| 加速車廂單擺：運動方程 | $\ddot\theta = -\dfrac{g}{l}\sin\theta - \dfrac{a}{l}\cos\theta$ | 含 $t$ 項 $-mal\dot\theta\,t\sin\theta$ 在 EL 方程中相減抵消；$a=0$ 退回單擺 |
| 平衡角與等效原則 | $\tan\theta_0 = -\dfrac{a}{g}$，$g_{\text{eff}} = \sqrt{a^2 + g^2}$ | 加速度 $\vec{a}$ 等效於反方向均勻重力場 $-\vec{a}$ |
| 小角度震盪週期 | $T = 2\pi\sqrt{\dfrac{l}{\sqrt{a^2 + g^2}}} = 2\pi\sqrt{\dfrac{l}{g_{\text{eff}}}}$ | 令 $\theta = \theta_0 + \delta$ 展至一階，注意 $\sin\theta_0 < 0$ 負負得正 |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 顯含時間的拉氏量 $L\left(q, \dot q; t\right)$ 與能量不守恆 | 第 42 集（哈密頓力學：$dH/dt = -\partial L/\partial t$）與第 46 集（時間平移不變性與能量守恆） |
| 在慣性系寫動能、處理移動／轉動約束的力學問題 | [第 40 集](40-lagrangian-examples-rotating-support-and-parabolic-wire.md)（圓周轉動支點單擺、旋轉拋物線導軌上的珠子）、第 41 集（例題八九）以及理論力學（二）第十章非慣性系 |

---

## 附：本集一句話總結

> **球面擺靠有效位能碗定性看出在 $\left[\theta_{\min}, \theta_{\max}\right]$ 間上下擺盪並單向旋轉；等加速車廂中的單擺則在地面慣性系寫出顯含時間的 $L\left(\theta, \dot\theta; t\right)$，精確推導出平衡傾角 $\tan\theta_0 = -a/g$ 與週期 $2\pi\sqrt{l/\sqrt{a^2+g^2}}$，生動印證等效原則。**

---

*筆記依據林立教授「理論力學（一）」13-2 錄影逐字稿（whisper large-v3-turbo，51:50）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§7.4 Example 7.6 整理。*
