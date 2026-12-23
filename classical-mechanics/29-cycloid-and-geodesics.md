---
course: 理論力學（一）（中興大學物理系，林立）
episode: 29
lecture: 10-1（擺線與測地線）
date: —
video: https://youtu.be/6KknK3Ukh_s
notes: 課本 `Thornton & Marion` Ch. 6 Example 6.2 (pp. 211–213), Example 6.3 (p. 215), Example 6.4 (p. 217)
---

# 第 29 集 · 10-1：擺線與測地線 [▶ 影片](https://youtu.be/6KknK3Ukh_s)

← 上一集：[28](28-euler-equation-applications.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[30](30-functional-of-several-functions.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 29 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:36，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）Examples 6.2–6.4, pp. 211–217
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生提問與講者回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「擺線」聽成「百線／板線」、「測地線」聽成「測定線／側地線」、「鉛直（面）」聽成「牽直／前置」、「重力位能／勢能」聽成「入力適能／重力適能」、「機械能守恆」聽成「機械能受動」、「不做功」聽成「不做工」、「自變數／應變數」聽成「質變數／次變數／字變數／硬變數」、「顯函數」聽成「顯悍數」、「Euler 方程」聽成「Oiler 方程／俄羅方程／歐二方程／偶爾的方程／Oiler function」、「雙曲函數」聽成「雙區形的函數」、「$\cosh$／$\sinh$」聽成「cos／Cauch／Sinch」、「$\phi$（phi）」聽成「C／P／F／非／翻／FEE／FAN」、「$\theta$」聽成「C塔」、「Ising 模型」聽成「一心模型 EASY／EISY」、「純滾動」聽成「純軌动」、「軌跡」聽成「彙擊」、「球坐標系」聽成「球座標系／單維曲線正交作標系」、「$dr$」聽成「第2」、「$\left|d\vec{r}\right|$」聽成「d r 的絕對比」、「通分」聽成「分不通分」等。12:20–14:55、18:45–20:55、33:15–37:30、43:35–45:30、48:00–50:05、52:30–54:30 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集接著做完課本第六章另外兩個最經典的變分法例題：第一是均勻重力場下的最短時間路徑——**最速降線（擺線問題）**，不只解出參數方程，還從車輪純滾動幾何解釋為什麼叫「擺線」；第二是球面上兩點的最短路徑——**測地線（大圓線）**，示範第一種 Euler 方程不好解時，如何漂亮地切換到第二種形式。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補完上集旋轉曲面例題的積分](#1-補完上集旋轉曲面例題的積分)
- [2. 例題二：最速降線（擺線問題）](#2-例題二最速降線擺線問題)
  - [2.1 問題設定與能量守恆](#21-問題設定與能量守恆)
  - [2.2 建立時間泛函與正名 Euler 方程](#22-建立時間泛函與正名-euler-方程)
  - [2.3 求解 Euler 方程與符號選取](#23-求解-euler-方程與符號選取)
  - [2.4 變數變換求積分](#24-變數變換求積分)
  - [2.5 為什麼這條曲線叫擺線](#25-為什麼這條曲線叫擺線)
- [3. 例題三：球面測地線（大圓線）](#3-例題三球面測地線大圓線)
  - [3.1 問題設定與球座標弧長泛函](#31-問題設定與球座標弧長泛函)
  - [3.2 選擇自變數與第一種形式的困境](#32-選擇自變數與第一種形式的困境)
  - [3.3 改用 Euler 方程第二種形式化簡](#33-改用-euler-方程第二種形式化簡)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 補完上集最小旋轉曲面（懸鏈線）的雙曲代換積分 | [▶ 00:00](https://youtu.be/6KknK3Ukh_s?t=0) | Example 6.3 (p. 215) |
| 最速降線問題：建立時間泛函、解 Euler 方程與正名 | [▶ 02:03](https://youtu.be/6KknK3Ukh_s?t=123) | Example 6.2, Eqs. (6.19)–(6.23) (pp. 211–212) |
| 變數變換求解與車輪純滾動的擺線幾何推導 | [▶ 17:00](https://youtu.be/6KknK3Ukh_s?t=1020) | Example 6.2, Eqs. (6.24)–(6.26), Fig. 6-4 (pp. 212–213) |
| 球面測地線：弧長泛函與改用 Euler 方程第二種形式 | [▶ 31:38](https://youtu.be/6KknK3Ukh_s?t=1898) | Example 6.4, Eqs. (6.41)–(6.45) (p. 217) |

> 符號對照：
> - **最速降線**：課堂把**鉛直向下設為 $y$ 軸、水平向右設為 $x$ 軸**，以 $y$ 為自變數、$x\left(y\right)$ 為應變數；課本 Example 6.2（Fig. 6-3, p. 212）則恰好相反，把鉛直向下設為 $x$ 軸、水平向右設為 $y$ 軸。
> - **球面測地線**：課堂球半徑寫作 $R$，弧長寫作 $l$；課本 Example 6.4（p. 217）球半徑寫作 $\rho$，弧長寫作 $s$。

---

## 1. 補完上集旋轉曲面例題的積分

[▶ 00:00](https://youtu.be/6KknK3Ukh_s?t=0)

[第 28 集](28-euler-equation-applications.md)結尾解最小旋轉曲面問題時，從 Euler 方程已推出：

$$
\frac{dy}{dx} = \frac{a}{\sqrt{x^2 - a^2}} \quad\Longrightarrow\quad y = \int \frac{a\,dx'}{\sqrt{x'^2 - a^2}} + b
$$

（這裡的 $x'$ 只當積分變數，那一撇**不代表微分**。）

因為根號內是 $x'^2 - a^2$（而不是 $a^2 - x'^2$），所以適合用雙曲函數做變數變換：

$$
x' = a\cosh\theta \quad\Longrightarrow\quad dx' = a\sinh\theta\,d\theta
$$

利用雙曲恆等式 $\cosh^2\theta - \sinh^2\theta = 1$（即 $\cosh^2\theta - 1 = \sinh^2\theta$）以及 $\dfrac{d}{d\theta}\cosh\theta = \sinh\theta$、$\dfrac{d}{d\theta}\sinh\theta = \cosh\theta$，代入積分得：

$$
y = \int \frac{a \cdot a\sinh\theta\,d\theta}{a\sinh\theta} + b = a\theta + b = a\cosh^{-1}\left(\frac{x}{a}\right) + b
$$

反解成 $x$ 對 $y$ 的函數：

$$
\boxed{x = a\cosh\left(\frac{y - b}{a}\right)}
$$

因此，使旋轉曲面面積最小的曲線**不是直線**，而是雙曲餘弦曲線（懸鏈線）。

---

## 2. 例題二：最速降線（擺線問題）

### 2.1 問題設定與能量守恆

[▶ 02:03](https://youtu.be/6KknK3Ukh_s?t=123)

**題目（Brachistochrone / 擺線問題）**：在鉛直的 $x$-$y$ 平面上，有一個質量為 $m$ 的質點處於均勻重力場（地表附近）中，並受到一個光滑軌道所提供的複雜限制力（constraint force）作用。質點從較高點 $\left(x_1, y_1\right)$ **靜止出發**，走到較低點 $\left(x_2, y_2\right)$。假設無摩擦、無耗散，問：**哪一條路徑所花的時間最短？**

建立座標系：
- 令 **$y$ 軸鉛直向下**（與重力方向同向），**$x$ 軸水平向右**；
- 把起點選在原點：$\left(x_1, y_1\right) = \left(0, 0\right)$，終點滿足 $0 = y_1 < y_2$。

**為什麼可以直接用機械能守恆？** [▶ 04:09](https://youtu.be/6KknK3Ukh_s?t=249)
- 若沒有軌道限制力，質點會自由落體；因為軌道限制力在每一瞬間都**垂直於質點的瞬時速度方向**，所以限制力在整個過程中**不做功**。
- 又假設沒有摩擦與耗散，作用力中只有保守力（重力）做功，因此質點的**機械能守恆**（動能 $+$ 重力位能 $=$ 常數）。

由於重力位能只有變化量有物理意義，取原點 $y = 0$ 為位能零點。因 $y$ 軸**向下**為正，高度下降 $y$ 時重力位能為 $-mgy$；又起點 $y = 0$ 處初速度 $v = 0$，故總機械能為 $0$ [▶ 05:13](https://youtu.be/6KknK3Ukh_s?t=313)：

$$
\frac{1}{2}mv^2 + \left(-mgy\right) = 0 \quad\Longrightarrow\quad v = \sqrt{2gy}
$$

（速率大小為 $\sqrt{2gy}$，方向沿路徑切線方向。）

---

### 2.2 建立時間泛函與正名 Euler 方程

[▶ 06:14](https://youtu.be/6KknK3Ukh_s?t=374)

走過一小段無窮短弧長 $ds = \sqrt{dx^2 + dy^2}$ 所需的時間為 $dt = \dfrac{ds}{v}$，因此總耗時 $T$ 為：

$$
T = \int dt = \int \frac{ds}{v} = \int \frac{\sqrt{dx^2 + dy^2}}{\sqrt{2gy}}
$$

這裡刻意選擇 **$y$ 為自變數、$x = x\left(y\right)$ 為應變數**（與先前 $y\left(x\right)$ 的角色對調！），把 $dy$ 從根號提出來，並把常數 $\dfrac{1}{\sqrt{2g}}$ 移到積分外：

$$
T\left[x\left(y\right)\right] = \frac{1}{\sqrt{2g}} \int_{y_1}^{y_2} dy\,\underbrace{\sqrt{\frac{1 + \left(\dfrac{dx}{dy}\right)^2}{y}}}_{f\left(x,\,\frac{dx}{dy};\,y\right)}
$$

其中常數 $\dfrac{1}{\sqrt{2g}}$ 不影響極值條件，因此取被積函數：

$$
f\left(x, \frac{dx}{dy};\, y\right) = \sqrt{\frac{1 + \left(\dfrac{dx}{dy}\right)^2}{y}}
$$

注意這是我們第一次在例題中需要寫「分號後面帶自變數」的記號 $f\left(x, \frac{dx}{dy};\, y\right)$，因為 $f$ 顯含自變數 $y$（但**不顯含應變數 $x$**！）。

> **【口頭】重要正名：「Euler 方程」vs.「Euler 公式」** [▶ 08:31](https://youtu.be/6KknK3Ukh_s?t=511)
> 老師特別更正自己上課（見[第 27 集](27-functional-extrema-and-variation.md)）曾口誤把變分方程稱為「Euler 公式」：
> - **Euler 公式**（Euler's formula）是專留給複指數恆等式 $e^{i\theta} = \cos\theta + i\sin\theta$ 的名稱；
> - 變分法推出的微分方程應稱為 **Euler 方程**（Euler's equation），兩者不要搞混！

---

### 2.3 求解 Euler 方程與符號選取

[▶ 09:01](https://youtu.be/6KknK3Ukh_s?t=541)

將 $x$ 與 $y$ 角色對調後寫出 Euler 方程：

$$
\frac{\partial f}{\partial x} - \frac{d}{dy}\left(\frac{\partial f}{\partial\left(\dfrac{dx}{dy}\right)}\right) = 0
$$

因為 $f$ 裡根本沒有出現應變數 $x$，所以 $\dfrac{\partial f}{\partial x} = 0$，Euler 方程立刻退化為：

$$
\frac{d}{dy}\left(\frac{\partial f}{\partial\left(\dfrac{dx}{dy}\right)}\right) = 0 \quad\Longrightarrow\quad \frac{\partial f}{\partial\left(\dfrac{dx}{dy}\right)} = \text{與 } y \text{ 無關的常數}
$$

計算對 $\dfrac{dx}{dy}$ 的偏導數（後見之明地把該常數寫成 $\dfrac{1}{\sqrt{2a}}$，其中 $a > 0$，使常數為正）：

$$
\frac{\partial f}{\partial\left(\dfrac{dx}{dy}\right)} = \frac{\dfrac{dx}{dy}}{\sqrt{y\left[1 + \left(\dfrac{dx}{dy}\right)^2\right]}} = \frac{1}{\sqrt{2a}} > 0
$$

兩邊平方並整理 [▶ 10:02](https://youtu.be/6KknK3Ukh_s?t=602)：

$$
\frac{\left(\dfrac{dx}{dy}\right)^2}{y\left[1 + \left(\dfrac{dx}{dy}\right)^2\right]} = \frac{1}{2a}
\quad\Longrightarrow\quad
2a\left(\frac{dx}{dy}\right)^2 = y + y\left(\frac{dx}{dy}\right)^2
\quad\Longrightarrow\quad
\left(\frac{dx}{dy}\right)^2 = \frac{y}{2a - y} = \frac{y^2}{2ay - y^2}
$$

開根號（因為起點 $y_1 = 0$ 且 $y$ 軸向下，整個運動過程 $y > 0$，故 $\sqrt{y^2} = y$）：

$$
\frac{dx}{dy} = \pm \frac{y}{\sqrt{2ay - y^2}}
$$

**正負號選取** [▶ 11:06](https://youtu.be/6KknK3Ukh_s?t=666)：由於問題對 $y$ 軸左右對稱，不妨選終點在右方，取 $\dfrac{dx}{dy} > 0$（正號），再從起點 $\left(0, 0\right)$ 積分到 $\left(x, y\right)$（以 $z$ 當積分啞變數）：

$$
x - 0 = \int_0^y dz\,\frac{z}{\sqrt{2az - z^2}}
$$

> **【Q&A】為什麼 $y > 0$、$\dfrac{dx}{dy} > 0$？路徑不會先下去再往上爬嗎？** [▶ 14:56](https://youtu.be/6KknK3Ukh_s?t=896)
> - **同學問**：為什麼可以保證 $y > 0$ 且一定要取正號？我的想像是這條路徑可能是先往下掉再往上爬，這樣中間斜率不是會變負的嗎？它不會再往上跑嗎？
> - **老師答**：這裡有兩件事。第一，我們先選定鉛直向下為正 $y$ 軸，質點從 $y = 0$ 靜止釋放，能量守恆（$v = \sqrt{2gy} \ge 0$）就決定了質點不可能爬到 $y < 0$，所以整個過程 $y > 0$ 是問題性質決定的。第二，取 $\dfrac{dx}{dy} > 0$ 是利用左右對稱選質點向右走；至於中途會不會先掉得比終點低再往上爬，我們先把積分做完再來看。
>
> 以下**不是逐字稿內容**，是依課本 `Thornton & Marion` Fig. 6-4 (p. 213) 與下節參數方程推論的：這位同學的直覺**完全正確**！由下節求出的擺線參數方程 $x = a\left(\theta - \sin\theta\right)$、$y = a\left(1 - \cos\theta\right)$ 可算得：
> $$\frac{dx}{d\theta} = a\left(1 - \cos\theta\right) \ge 0, \qquad \frac{dy}{d\theta} = a\sin\theta$$
> 當終點水平距離夠遠時，參數 $\theta$ 會超過 $\pi$（在 $\theta = \pi$ 處達到最低點 $y = 2a$，此時軌道切線水平）；在 $\pi < \theta < 2\pi$ 這一段，質點確實**先降到比終點更低再往上爬**，此時 $\dfrac{dy}{d\theta} < 0$，故 $\dfrac{dx}{dy}$ 確實變為負號。而若把變數變換 $z = a\left(1 - \cos\theta'\right)$ 延拓到 $\theta' \in \left(\pi, 2\pi\right)$，因 $\sin\theta' < 0$，開根號 $\sqrt{1 - \cos^2\theta'} = \left|\sin\theta'\right| = -\sin\theta'$ 產生的負號正好與上坡段 $\dfrac{dx}{dy} = -\dfrac{y}{\sqrt{2ay - y^2}}$ 的負號抵消，因此同一個參數方程對整個 $0 \le \theta \le 2\pi$ 都光滑成立！

---

### 2.4 變數變換求積分

[▶ 17:00](https://youtu.be/6KknK3Ukh_s?t=1020)

做變數變換（需要一點微積分經驗）：

$$
z = a\left(1 - \cos\theta'\right) \quad\Longrightarrow\quad dz = a\sin\theta'\,d\theta'
$$

（老師強調：$\theta'$ 的那一撇**不代表微分**，只是為了把積分啞變數 $\theta'$ 和上限 $\theta$ 區分開來。）

對應的積分上下限：
- $z = 0 \implies \theta' = 0$；
- $z = y \implies y = a\left(1 - \cos\theta\right)$。

先化簡根號裡的分母：

$$
\begin{aligned}
2az - z^2
&= 2a^2\left(1 - \cos\theta'\right) - a^2\left(1 - 2\cos\theta' + \cos^2\theta'\right) \\
&= a^2\left(1 - \cos^2\theta'\right) = a^2\sin^2\theta'
\end{aligned}
$$

取開根號（$0 \le \theta' \le \pi$ 時 $\sin\theta' \ge 0$）得 $\sqrt{2az - z^2} = a\sin\theta'$，與分子的 $dz = a\sin\theta'\,d\theta'$ 漂亮消掉 [▶ 20:23](https://youtu.be/6KknK3Ukh_s?t=1223)：

$$
x = \int_0^\theta d\theta'\,\frac{a\sin\theta' \cdot a\left(1 - \cos\theta'\right)}{a\sin\theta'}
= a\int_0^\theta d\theta'\left(1 - \cos\theta'\right)
= a\left(\theta - \sin\theta\right)
$$

於是得到最短時間路徑的參數方程：

$$
\boxed{\begin{cases}
x = a\left(\theta - \sin\theta\right) \\
y = a\left(1 - \cos\theta\right)
\end{cases}}
$$

其中常數 $a$ 由曲線通過終點 $\left(x_2, y_2\right)$ 決定。

> **【課本補充】**（`Thornton & Marion` Example 6.2, p. 211 腳註 † 與 p. 213）：
> 最速降線問題（brachistochrone problem）最早由 **Johann Bernoulli（1667–1748）於 1696 年**提出並解出。課本也提醒：變分法找出的只是駐值（extremum），最速降線確實是時間的**極小值**（實際上在力學裡大多數情況我們找的也是極小值）。

---

### 2.5 為什麼這條曲線叫擺線

[▶ 21:30](https://youtu.be/6KknK3Ukh_s?t=1290)

老師現場用幾何畫圖推導**擺線（cycloid）**的定義：想像一個半徑為 $a$ 的車輪，在水平面上沿 $+x$ 方向做**純滾動（rolling without slipping）**。一開始在車輪與地面接觸的最底端（原點 $\left(0, 0\right)$）點上一個紅點，跟著車輪純滾動觀察這個紅點的軌跡，就叫擺線。

（注意：在這個車輪示意圖裡，黑板畫的是**$y$ 軸鉛直向上**、$x$ 軸水平向右。）

當車輪順時針轉過角度 $\theta$ 時，**純滾動**的意思是「車輪轉過的圓弧長 $=$ 輪心水平平移的距離 $= a\theta$」。因此：

1. **輪心座標**：
   $$x_c = a\theta, \qquad y_c = a$$
2. **紅點相對於輪心的座標** [▶ 25:13](https://youtu.be/6KknK3Ukh_s?t=1513)：
   紅點從正下方順時針轉了角度 $\theta$，相對於輪心往左偏了 $a\sin\theta$、往下偏了 $a\cos\theta$：
   $$x_{\text{rel}} = -a\sin\theta, \qquad y_{\text{rel}} = -a\cos\theta$$
3. **紅點相對於地面的座標**（兩者相加）[▶ 26:13](https://youtu.be/6KknK3Ukh_s?t=1573)：
   $$\begin{cases} x = a\theta - a\sin\theta = a\left(\theta - \sin\theta\right) \\ y = a - a\cos\theta = a\left(1 - \cos\theta\right) \end{cases}$$

這與第 2.4 節解出來的最速降線方程**長得一模一樣**！因為在最速降線裡 $y$ 軸是指向**下方**的，所以重力場中最短時間的路徑就是一條**倒過來的擺線**（相當於輪子沿著天花板 $y = 0$ 下緣滾動時紅點畫出的軌跡，參見課本 Fig. 6-4, p. 213）。

> **【Q&A】車輪滾過一圈後，$\theta$ 要不要歸零？** [▶ 28:50](https://youtu.be/6KknK3Ukh_s?t=1730)
> - **同學問**：關於輪心座標與 $\theta$ 的範圍。
> - **老師答**：輪心高度永遠固定是 $y_c = a$，水平座標 $x_c = a\theta$ 會一直隨滾動不斷往右增加。因此轉完第一圈 $\theta$ 從 $0$ 增加到 $2\pi$ 後，轉第二圈時 $\theta$ 必須**繼續從 $2\pi$ 往上加到 $4\pi$，絕對不能歸零**！

---

## 3. 例題三：球面測地線（大圓線）

### 3.1 問題設定與球座標弧長泛函

[▶ 31:38](https://youtu.be/6KknK3Ukh_s?t=1898)

**題目（測地線 / 大圓線問題，Geodesics）**：一個半徑為 $R$ 的正圓球表面上（例如把地球近似為正圓球），連接表面上任意兩點之間**最短長度的曲線**方程式是什麼？這種最短路徑稱為**測地線**（geodesic），在球面上就是**大圓線**（例如長途飛機為了省油，飛的就是大圓航線）。

> **【口頭】小插曲：$\phi$ 怎麼唸？** [▶ 37:32](https://youtu.be/6KknK3Ukh_s?t=2252)
> 有同學提醒老師在黑板上漏寫了球座標 $d\vec{r}$ 裡的 $d\phi$，老師笑讚專心，並順道聊了一段發音趣聞：希臘字母 $\phi$ 本應唸成「fee」（像德文／歐陸短音），但美國人習慣把字裡的 $i$ 唸成「ai」，不只把 $\phi$ 唸成「fai」，還把 Iran、Iraq、統計力學有名的 Ising 模型、semi-final、semiconductor 裡的 $i$ 都唸成「ai」。

**建立弧長泛函** [▶ 40:08](https://youtu.be/6KknK3Ukh_s?t=2408)：

選用三維球座標系 $\left(r, \theta, \phi\right)$，原點設在球心。由三維正交曲線座標（見[第 5 集](05-general-orthogonal-coordinates.md)），線段元向量為：

$$
d\vec{r} = dr\,\vec{e}_r + r\,d\theta\,\vec{e}_\theta + r\sin\theta\,d\phi\,\vec{e}_\phi
$$

因 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 兩兩正交，一小段曲線的長度 $ds = \left|d\vec{r}\right| = \sqrt{d\vec{r} \cdot d\vec{r}}$ 為：

$$
ds = \sqrt{dr^2 + r^2\,d\theta^2 + r^2\sin^2\theta\,d\phi^2}
$$

因為曲線被限制在半徑為 $R$ 的球面上，處處滿足 $r = R$（常數），故 $dr = 0$，簡化為：

$$
ds = R\sqrt{d\theta^2 + \sin^2\theta\,d\phi^2}
$$

因此兩點間曲線的總長度泛函為：

$$
l = \int ds = R\int \sqrt{d\theta^2 + \sin^2\theta\,d\phi^2}
$$

（此處極值顯然是極小值；常數 $R$ 不影響極值條件，可先擺一邊。）

---

### 3.2 選擇自變數與第一種形式的困境

[▶ 42:15](https://youtu.be/6KknK3Ukh_s?t=2535)

要寫成標準泛函並套用 Euler 方程，必須先決定把 $\theta$ 和 $\phi$ 哪一個當**自變數**、另一個當**應變數**（即求 $\theta\left(\phi\right)$ 或 $\phi\left(\theta\right)$）。原則很實際：**誰讓 Euler 方程比較好解就選誰**；事前不知道就嘗試錯誤。

老師先嘗試**選 $\phi$ 為自變數、$\theta\left(\phi\right)$ 為應變數** [▶ 45:35](https://youtu.be/6KknK3Ukh_s?t=2735)，把 $d\phi$ 提出根號：

$$
l = R\int d\phi\,\underbrace{\sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta}}_{f\left(\theta,\,\frac{d\theta}{d\phi}\right)}
$$

角色對照：這裡的 $\phi$ 相當於原本的 $x$（自變數），$\theta$ 相當於原本的 $y$（應變數）。注意 $f$ 裡**沒有顯含自變數 $\phi$**，也就是 $\dfrac{\partial f}{\partial \phi} = 0$！

**先試試第一種形式** [▶ 50:10](https://youtu.be/6KknK3Ukh_s?t=3010)：

$$
\frac{\partial f}{\partial \theta} - \frac{d}{d\phi}\left(\frac{\partial f}{\partial\left(\dfrac{d\theta}{d\phi}\right)}\right) = 0
\quad\Longrightarrow\quad
\frac{\sin\theta\cos\theta}{\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}} - \frac{d}{d\phi}\left(\frac{\dfrac{d\theta}{d\phi}}{\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}}\right) = 0
$$

這條二階微分方程顯然很不好直接解（外層還有整個對 $\phi$ 的全微分），所以老師說「不要撞牆」，立刻改用第二種形式！

---

### 3.3 改用 Euler 方程第二種形式化簡

[▶ 51:41](https://youtu.be/6KknK3Ukh_s?t=3101)

因為 $\dfrac{\partial f}{\partial \phi} = 0$（$f$ 不是自變數 $\phi$ 的顯函數），符合[第 28 集](28-euler-equation-applications.md)推導的 **Euler 方程第二種形式**的使用前提：

$$
f - \frac{d\theta}{d\phi}\,\frac{\partial f}{\partial\left(\dfrac{d\theta}{d\phi}\right)} = \text{常數} \equiv a
$$

代入 $f = \sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$ 與 $\dfrac{\partial f}{\partial\left(d\theta/d\phi\right)} = \dfrac{d\theta/d\phi}{\sqrt{\left(d\theta/d\phi\right)^2 + \sin^2\theta}}$ [▶ 54:32](https://youtu.be/6KknK3Ukh_s?t=3272)：

$$
\sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta} - \frac{d\theta}{d\phi}\cdot\frac{\dfrac{d\theta}{d\phi}}{\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}} = a
$$

兩邊同乘分母 $\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$（即通分），分子中的 $\left(\dfrac{d\theta}{d\phi}\right)^2$ 剛好正負抵消！

$$
\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta - \left(\frac{d\theta}{d\phi}\right)^2 = a\sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta}
$$

化簡成非常乾淨的一階微分方程：

$$
\boxed{\sin^2\theta = a\sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta}}
$$

（對應課本 `Thornton & Marion` Eq. (6.45), p. 217。）到這裡剛好到下課休息時間，後續分離變數積分並證明它代表球面大圓的步驟，留待[第 30 集](30-functional-of-several-functions.md)（10-2）繼續完成。

---

## 4. 一頁速查表

| 經典變分問題 | 泛函與被積函數 $f$ | 選用的 Euler 方程技巧 | 結果（或化簡後的一階方程） |
|---|---|---|---|
| **最小旋轉曲面**（補完上集） | $f\left(y'; x\right) = x\sqrt{1 + y'^2}$ | $\dfrac{\partial f}{\partial y} = 0 \implies \dfrac{\partial f}{\partial y'} = a$；變數變換 $x' = a\cosh\theta$ | 懸鏈線 $x = a\cosh\left(\dfrac{y - b}{a}\right)$ |
| **最速降線（擺線）** | $y$ 向下為自變數，$f\left(\frac{dx}{dy}; y\right) = \sqrt{\dfrac{1 + \left(dx/dy\right)^2}{y}}$ | $\dfrac{\partial f}{\partial x} = 0 \implies \dfrac{\partial f}{\partial\left(dx/dy\right)} = \dfrac{1}{\sqrt{2a}}$；代換 $z = a\left(1-\cos\theta'\right)$ | 倒置擺線 $x = a\left(\theta - \sin\theta\right)$、$y = a\left(1 - \cos\theta\right)$ |
| **球面測地線（大圓線）** | $\phi$ 為自變數，$f\left(\theta, \frac{d\theta}{d\phi}\right) = \sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$ | $\dfrac{\partial f}{\partial \phi} = 0 \implies$ 改用**第二種形式** $f - \theta'\dfrac{\partial f}{\partial \theta'} = a$ | $\sin^2\theta = a\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$（下集解完） |

### 本集實戰心法

1. **自變數可以互換**：遇到 $f$ 不含 $x$ 但含 $y$ 時（如最速降線），改以 $y$ 當自變數、$x\left(y\right)$ 當應變數，就能直接用 $\dfrac{\partial f}{\partial x} = 0 \implies \dfrac{\partial f}{\partial\left(dx/dy\right)} = \text{常數}$，一步降成一階 ODE。
2. **第一種形式難算就看有沒有缺自變數**：球面測地線以 $\phi$ 為自變數時 $\dfrac{\partial f}{\partial\phi} = 0$，改套第二種形式立刻消掉 $\left(d\theta/d\phi\right)^2$，省去解複雜二階 ODE 的痛苦。
3. **名詞區分**：**Euler 方程**（變分法極值條件）$\ne$ **Euler 公式**（$e^{i\theta} = \cos\theta + i\sin\theta$）。

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 球面測地線化簡後的一階方程 $\sin^2\theta = a\sqrt{\left(d\theta/d\phi\right)^2 + \sin^2\theta}$ | 第 30 集（10-2）開頭接著積分完畢，證明球面上最短路徑就是通過球心的平面與球面所截出的**大圓** |
| 選用適當座標與自由變換自變數／應變數 | 第 30 集（10-2）推廣到多應變數泛函（多個函數 $y_1\left(x\right), \dots, y_n\left(x\right)$），以及第 34 集起分析力學選取廣義座標 $q_j\left(t\right)$ |
| 無摩擦理想限制力與瞬時速度垂直、不做功 | 第 31–33 集（限制條件與 Lagrange 不定乘子）與第七章分析力學（虛功原理、D'Alembert 原理、拉氏方程） |

---

## 附：本集一句話總結

> **變分法解題的關鍵是善用對稱性與「缺少的變數」：最速降線把 $y$ 當自變數使 $\partial f/\partial x = 0$ 而解出倒置擺線，球面測地線利用 $\partial f/\partial\phi = 0$ 改套 Euler 方程第二種形式，一口氣化簡為一階方程。**

---

*筆記依據林立教授「理論力學（一）」10-1 錄影逐字稿（whisper large-v3-turbo，55:36）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）Examples 6.2–6.4 整理。*
