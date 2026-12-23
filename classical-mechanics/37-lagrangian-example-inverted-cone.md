---
course: 理論力學（一）（中興大學物理系，林立）
episode: 37
lecture: 12-3（拉氏力學例題三）
date: —
video: https://youtu.be/zDSdi3LGUhk
notes: 課本 `Thornton & Marion` Ch. 7 §7.4 Example 7.4 (pp. 240–242)
---

# 第 37 集 · 12-3：拉氏力學例題三（倒置圓錐面上的質點） [▶ 影片](https://youtu.be/zDSdi3LGUhk)

← 上一集：[36](36-lagrangian-examples-pendulum-and-hemisphere.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[38](38-lagrangian-examples-cone-and-spherical-pendulum.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 37 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:56，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.4 Example 7.4, pp. 240–242
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者提問或學生當場指正
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「倒置的圓錐面」聽成「導致的圓錐面」、「鉛直」聽成「牽直／千匹」、「對稱軸」聽成「配勝軸」、「圓柱坐標系」聽成「人柱坐標系／圓路坐標系」、「$\phi$」聽成「F／Feel／V／C／P」、「$\theta$」聽成「Singh」、「$\tan\alpha$」聽成「Tgα／tangent」、「$\cot\alpha$」聽成「whole tension alpha／cotangin」、「動能項」聽成「重能像」、「$\tilde L$（L tilde）」聽成「L 推特／L 推頭／L-Trito」、「不定乘子」聽成「固定層子／不定層次／附近層子」、「守恆量」聽成「手衡量／手動量／受騰量」、「角動量」聽成「小動量」、「離心力項」聽成「靈心立向」、「$U_{\text{eff}}$（U effective）」聽成「u 以法定／new effective」、「能量 $E$」聽成「1／大寫的音」、「量綱」聽成「量剛」、「$0^+$」聽成「0正」、「定性分析」聽成「音信分析」等。07:50–09:20、11:30–14:00、16:00–18:20、19:25–20:50、22:15–25:30、28:05–30:05、35:25–38:25 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集示範拉氏力學第三個經典例題：**質點在無摩擦的倒置圓錐內面上運動**。我們先刻意走「方法二（引入不定乘子 $\lambda\left(t\right)$）」解出完整的運動方程與圓錐面的正向力資訊，再運用**兩個守恆量**（角動量 $l_0$ 與能量量綱守恆量 $E$）搭配 $U_{\text{eff}}\left(s\right)$ 曲線，不必真正積分就把質點在圓錐面上「上下振盪兼繞軸旋轉」的軌跡與正向力變化分析得清清楚楚。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 問題設定與方法二列式](#1-問題設定與方法二列式)
  - [1.1 圓柱坐標與限制條件](#11-圓柱坐標與限制條件)
  - [1.2 寫下輔助拉氏量與四條方程式](#12-寫下輔助拉氏量與四條方程式)
- [2. 辨認正向力、消去不定乘子與找出兩個守恆量](#2-辨認正向力消去不定乘子與找出兩個守恆量)
  - [2.1 正向力資訊與第一個守恆量（角動量）](#21-正向力資訊與第一個守恆量角動量)
  - [2.2 聯立解出不定乘子的表達式](#22-聯立解出不定乘子的表達式)
  - [2.3 導出徑向方程與第二個守恆量](#23-導出徑向方程與第二個守恆量)
- [3. 用兩個守恆量定性分析運動軌跡](#3-用兩個守恆量定性分析運動軌跡)
  - [3.1 為什麼這個守恆量不是真正的總能量](#31-為什麼這個守恆量不是真正的總能量)
  - [3.2 畫出有效位能曲線與運動範圍](#32-畫出有效位能曲線與運動範圍)
  - [3.3 完整軌跡與正向力的物理解釋](#33-完整軌跡與正向力的物理解釋)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 問題設定：倒置圓錐、圓柱坐標、限制條件與四條方程 | [▶ 00:00](https://youtu.be/zDSdi3LGUhk?t=0) | §7.4 Example 7.4, Fig. 7-2, Eq. (7.26) (pp. 240–241) |
| 從 $z$ 方程辨認正向力、從 $\phi$ 方程抓住角動量守恆 $l_0$ | [▶ 14:06](https://youtu.be/zDSdi3LGUhk?t=846) | §7.4 Example 7.4, Eq. (7.29) (p. 241) |
| 解出 $\lambda\left(t\right)$ 並推導徑向方程與第二個守恆量 $E$ | [▶ 20:51](https://youtu.be/zDSdi3LGUhk?t=1251) | §7.4 Example 7.4, Eq. (7.31) (p. 242) ＋ 【口頭】 |
| 用 $U_{\text{eff}}\left(s\right)$ 與 $l_0$ 定性分析質點軌跡與正向力 | [▶ 38:29](https://youtu.be/zDSdi3LGUhk?t=2309) | 【口頭】（預告 Ch. 8 §8.10） |

> 符號對照：課堂沿用先前三維圓柱坐標記號 $\left(s, \phi, z\right)$（$s$ 為質點到 $z$ 軸的水平距離）；課本 Example 7.4（pp. 240–242）則用 $\left(r, \theta, z\right)$，且直接以方法一（消去 $z$）求解，沒有求正向力。本集先示範方法二，方法一留待第 38 集對比。

---

## 1. 問題設定與方法二列式

### 1.1 圓柱坐標與限制條件

[▶ 00:00](https://youtu.be/zDSdi3LGUhk?t=0)

照[第 36 集第 1 節](36-lagrangian-examples-pendulum-and-hemisphere.md#1-解題的五個步驟)的五個步驟出發：

- **題目**：質量為 $m$ 的質點在無摩擦的**倒置圓錐面**上運動（頂點朝下、對稱軸為鉛直向上的 $z$ 軸，受均勻重力 $mg$ 向下）。圓錐的半頂角 $\alpha$ 事先給定已知（$0 < \alpha < \dfrac{\pi}{2}$）。
- **① 慣性系**：取地面參考系。
- **② 坐標系**：系統具有**圓柱對稱**，原點取在圓錐頂點，選用三維圓柱坐標系 $\left(s, \phi, z\right)$。
- **②½ 限制條件與方法選擇**：質點停留在圓錐面上，對**所有時刻 $t$** 滿足 $\dfrac{s}{z} = \tan\alpha$，改寫成：
  $$
  g\left(s, z\right) = s - z\tan\alpha = 0, \qquad \forall\,t
  $$
  因對所有 $t$ 成立，這是**一組**限制條件（[第 33 集](33-how-many-constraints.md)），本集先刻意走**方法二**，配對一組不定乘子 $\lambda\left(t\right)$ 以取得正向力的資訊。

---

### 1.2 寫下輔助拉氏量與四條方程式

[▶ 03:42](https://youtu.be/zDSdi3LGUhk?t=222)

- **③ 動能與位能**：
  $$
  KE = \frac{1}{2}m\left(\dot x^2 + \dot y^2 + \dot z^2\right) = \frac{1}{2}m\left(\dot s^2 + s^2\dot\phi^2 + \dot z^2\right), \qquad U = mgz
  $$
  （圓柱坐標的 $z$ 就是直角坐標的 $z$，非常方便。）
- **③½ 輔助拉氏量 $\tilde L$**：
  $$
  \tilde L \equiv L + \lambda\left(t\right)g\left(s, z\right) = \frac{1}{2}m\left(\dot s^2 + s^2\dot\phi^2 + \dot z^2\right) - mgz + \lambda\left(t\right)\left(s - z\tan\alpha\right)
  $$
- **④ 四條方程式**（三個坐標 $s, \phi, z$ 的 EL 方程加上限制條件）[▶ 05:27](https://youtu.be/zDSdi3LGUhk?t=327)：
  注意到 $g\left(s, z\right)$ 不含 $\phi$，所以對 $\phi$ 的方程中 $\tilde L$ 與 $L$ 毫無差別（不會出現 $\lambda$）；更進一步，$\tilde L$ 裡**完全沒有出現 $\phi$ 本身**！

算出三個偏導數與全微分，得到四條聯立方程（解四個未知函數 $s\left(t\right), \phi\left(t\right), z\left(t\right), \lambda\left(t\right)$）[▶ 09:32](https://youtu.be/zDSdi3LGUhk?t=572)：

$$
\begin{cases}
ms\dot\phi^2 - m\ddot s + \lambda = 0 & \left(1\right) \\[4pt]
\dfrac{d}{dt}\left(ms^2\dot\phi\right) = 0 & \left(2\right) \\[6pt]
m\ddot z + mg + \lambda\tan\alpha = 0 & \left(3\right) \\[4pt]
s = z\tan\alpha & \left(4\right)
\end{cases}
$$

---

## 2. 辨認正向力、消去不定乘子與找出兩個守恆量

### 2.1 正向力資訊與第一個守恆量（角動量）

[▶ 14:06](https://youtu.be/zDSdi3LGUhk?t=846)

1. **確認 $\lambda$ 與圓錐面正向力有關**：看第 (3) 式（鉛直 $z$ 方向的運動方程）：
   $$
   m\ddot z = \left(m\vec{a}\right)_z = -mg - \lambda\tan\alpha
   $$
   等號右邊 $-mg$ 是鉛直向下的重力，多出來的 $-\lambda\tan\alpha$ 就是圓錐面作用在質點上的**正向力在 $z$ 方向的分量**！因為前面有負號又乘了 $\tan\alpha$，老師謹慎地說：$\lambda$ 不是直接等於正向力大小（還差負號與三角比例常數），但確定**與圓錐面的正向力直接相關**。

   > 以下**不是逐字稿內容**，是依圓錐面幾何與第 (1)、(3) 式推論的：圓錐壁與鉛直 $z$ 軸夾角為 $\alpha$，因此圓錐內壁對質點的**正向力 $\vec{N}$** 指向內上方（與水平方向夾角為 $\alpha$），其在圓柱坐標的分量為 $N_s = -N\cos\alpha$、$N_z = +N\sin\alpha$。對照第 (1) 式 $m\ddot s - ms\dot\phi^2 = \lambda$（徑向力分量）與第 (3) 式 $m\ddot z + mg = -\lambda\tan\alpha$（鉛直力分量），立即精確得出：
   > $$\lambda = -N\cos\alpha \qquad \left(\text{驗證：}-\lambda\tan\alpha = N\cos\alpha\cdot\frac{\sin\alpha}{\cos\alpha} = +N\sin\alpha = N_z\right)$$
   > 這正好驗證了老師「$\lambda$ 帶有負號且與 $N$ 差一個常數因子」的判斷！

2. **第一個守恆量** [▶ 18:25](https://youtu.be/zDSdi3LGUhk?t=1105)：由第 (2) 式 $\dfrac{d}{dt}\left(ms^2\dot\phi\right) = 0$，立刻得到一個隨時間不變的守恆量（即質點繞 $z$ 軸的**角動量 $z$ 分量**）：
   $$
   \boxed{ms^2\dot\phi = \text{常數} \equiv l_0 = m\left[s\left(0\right)\right]^2\dot\phi\left(0\right)}
   $$
   把 $\dot\phi = \dfrac{l_0}{ms^2}$ 代回第 (1) 式，消去 $\dot\phi$：
   $$
   m\ddot s - \frac{l_0^2}{ms^3} - \lambda = 0 \quad\Longrightarrow\quad m\ddot s = \frac{l_0^2}{ms^3} + \lambda
   $$

---

### 2.2 聯立解出不定乘子的表達式

[▶ 20:51](https://youtu.be/zDSdi3LGUhk?t=1251)

為了把 $\lambda$ 從 $s$ 的方程中解出來，把第 (4) 式改寫為 $z = s\cot\alpha$。因 $\alpha$ 是常數，對時間微分兩次得 $\ddot z = \ddot s\cot\alpha$，代入第 (3) 式：

$$
\lambda\tan\alpha + mg = -m\ddot z = -m\ddot s\cot\alpha
$$

再把剛剛的 $m\ddot s = \dfrac{l_0^2}{ms^3} + \lambda$ 代入右邊 [▶ 25:34](https://youtu.be/zDSdi3LGUhk?t=1534)：

$$
\lambda\tan\alpha + mg = -\left(\lambda + \frac{l_0^2}{ms^3}\right)\cot\alpha = -\lambda\cot\alpha - \frac{l_0^2}{ms^3}\cot\alpha
$$

把含 $\lambda$ 的項移到左邊、其餘移到右邊，解出 $\lambda$：

$$
\lambda\left(\tan\alpha + \cot\alpha\right) = -\left(mg + \frac{l_0^2}{ms^3}\cot\alpha\right)
\quad\Longrightarrow\quad
\lambda = -\frac{mg + \dfrac{l_0^2}{ms^3}\cot\alpha}{\tan\alpha + \cot\alpha}
$$

利用三角恆等式 $\tan\alpha + \cot\alpha = \dfrac{\sin\alpha}{\cos\alpha} + \dfrac{\cos\alpha}{\sin\alpha} = \dfrac{\sin^2\alpha + \cos^2\alpha}{\sin\alpha\cos\alpha} = \dfrac{1}{\sin\alpha\cos\alpha}$，分子乘上 $\sin\alpha\cos\alpha$ 化簡得：

$$
\boxed{\lambda = -mg\sin\alpha\cos\alpha - \frac{l_0^2}{ms^3}\cos^2\alpha}
$$

> 以下**不是逐字稿內容**，是依上節 $\lambda = -N\cos\alpha$ 推論的：兩邊同除以 $-\cos\alpha$（$0 < \alpha < \pi/2$ 時 $\cos\alpha > 0$），立刻得到正向力的精確大小：
> $$N = mg\sin\alpha + \frac{l_0^2}{ms^3}\cos\alpha > 0$$
> 恆為正值，表示質點永遠不會脫離圓錐內壁，而且高度越低（$s$ 越小）正向力越大，與第 3.3 節老師的物理解釋完全吻合！

---

### 2.3 導出徑向方程與第二個守恆量

[▶ 30:15](https://youtu.be/zDSdi3LGUhk?t=1815)

把剛解出來的 $\lambda$ 代回第 (1) 式 $m\ddot s - \dfrac{l_0^2}{ms^3} - \lambda = 0$：

$$
m\ddot s - \frac{l_0^2}{ms^3} + mg\sin\alpha\cos\alpha + \frac{l_0^2}{ms^3}\cos^2\alpha = 0
$$

合併兩項含 $\dfrac{l_0^2}{ms^3}$ 的項（$-1 + \cos^2\alpha = -\sin^2\alpha$），得到 $s\left(t\right)$ 的運動方程：

$$
\boxed{m\ddot s - \frac{l_0^2}{ms^3}\sin^2\alpha + mg\sin\alpha\cos\alpha = 0}
$$

（`【課堂討論】`[▶ 30:45](https://youtu.be/zDSdi3LGUhk?t=1845)：老師剛寫完這一步時漏寫了 $\sin\alpha$ 的平方，有同學立刻舉手指出第二項少了平方，老師讚許專心聽講並當場補上。）

接著兩邊同乘 $\dot s$，把每一項都湊成時間全微分 $\dfrac{d}{dt}\left(\cdots\right)$ [▶ 31:17](https://youtu.be/zDSdi3LGUhk?t=1877)：

$$
m\dot s\ddot s - \frac{l_0^2}{ms^3}\dot s\sin^2\alpha + mg\dot s\sin\alpha\cos\alpha = 0
$$

逐項還原全微分：
- $m\dot s\ddot s = \dfrac{d}{dt}\left(\dfrac{1}{2}m\dot s^2\right)$；
- $-\dfrac{l_0^2}{ms^3}\dot s\sin^2\alpha = \dfrac{d}{dt}\left(+\dfrac{l_0^2}{2ms^2}\sin^2\alpha\right)$（驗證：對 $s^{-2}$ 微分得 $-2s^{-3}\dot s$）；
- $mg\dot s\sin\alpha\cos\alpha = \dfrac{d}{dt}\left(mgs\sin\alpha\cos\alpha\right)$。

三項合併得 $\dfrac{d}{dt}\left(\cdots\right) = 0$，於是抓住**第二個守恆量**（因具能量量綱，記為常數 $E$）[▶ 33:23](https://youtu.be/zDSdi3LGUhk?t=2003)：

$$
\boxed{\frac{1}{2}m\dot s^2 + \frac{l_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha = E = \text{常數}}
$$

（【口頭】老師感嘆：走方法二找第二個守恆量過程比較冗長，是因為中間要處理 $\lambda$；若不想知道正向力，走方法一會輕鬆許多，下集再示範方法一。）

> **【課本補充】**（`Thornton & Marion` Example 7.4, Eq. (7.31), p. 242）：
> 課本用方法一直接得到 $\ddot r - r\dot\theta^2\sin^2\alpha + g\sin\alpha\cos\alpha = 0$，將上式兩邊除以 $m$ 並代回 $l_0 = ms^2\dot\phi$，兩者**完全一致**！

---

## 3. 用兩個守恆量定性分析運動軌跡

### 3.1 為什麼這個守恆量不是真正的總能量

[▶ 38:29](https://youtu.be/zDSdi3LGUhk?t=2309) 【口頭】

老師特別提醒：**千萬不要誤以為這個常數 $E$ 就是質點的總機械能！** 雖然它具有能量的量綱，但逐項比對開頭的 $KE$ 與 $U$ 就會發現：
- 第一項 $\dfrac{1}{2}m\dot s^2$ 只是動能的一部分（少了 $\dfrac{1}{2}m\dot z^2$）；
- 第三項 $mgs\sin\alpha\cos\alpha$ 也不是重力位能 $mgz = mgs\cot\alpha$（三角因子不對）；
- 第二項 $\dfrac{l_0^2}{2ms^2}\sin^2\alpha$ 雖帶有一點離心位能的味道，但多乘了一個 $\sin^2\alpha$。

因此，老師把後兩項加起來姑且命名為 $U_{\text{eff}}\left(s\right)$，並強調這裡是借用**數學結構**（而非物理上真正的位能）來做定性分析：

$$
U_{\text{eff}}\left(s\right) \equiv \frac{l_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha
\quad\Longrightarrow\quad
\frac{1}{2}m\dot s^2 = E - U_{\text{eff}}\left(s\right) \ge 0
$$

> 以下**不是逐字稿內容**，是依真實總機械能 $E_{\text{tot}} = KE + U$ 與限制條件 $z = s\cot\alpha$ 推論的：
> 寫出真正的總機械能：
> $$E_{\text{tot}} = \frac{1}{2}m\left(\dot s^2 + \dot z^2 + s^2\dot\phi^2\right) + mgz = \frac{1}{2}m\left[\dot s^2\left(1 + \cot^2\alpha\right) + \frac{l_0^2}{m^2 s^2}\right] + mgs\cot\alpha = \frac{1}{2}m\dot s^2\csc^2\alpha + \frac{l_0^2}{2ms^2} + mgs\cot\alpha$$
> 兩邊同乘常數 $\sin^2\alpha$（因為 $\csc^2\alpha\sin^2\alpha = 1$、$\cot\alpha\sin^2\alpha = \sin\alpha\cos\alpha$）：
> $$E_{\text{tot}}\sin^2\alpha = \frac{1}{2}m\dot s^2 + \frac{l_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha = E$$
> 原來 $E$ 恰好是**真實總機械能乘上常數 $\sin^2\alpha$**！這既解釋了為什麼它守恆且量綱是能量，也解釋了為什麼它不是 $E_{\text{tot}}$ 本身。

---

### 3.2 畫出有效位能曲線與運動範圍

[▶ 42:05](https://youtu.be/zDSdi3LGUhk?t=2525)

由於 $\dfrac{1}{2}m\dot s^2 \ge 0$，質點的水平半徑 $s$ 只能落在 $E \ge U_{\text{eff}}\left(s\right)$ 的區間內。定性畫出 $U_{\text{eff}}\left(s\right)$ 對 $s$ 的圖形（假設 $l_0 \neq 0$）：
1. $mgs\sin\alpha\cos\alpha$：過原點、正斜率的斜直線；
2. $\dfrac{l_0^2\sin^2\alpha}{2ms^2}$：$s \to 0^+$ 時發散到 $+\infty$，$s \to +\infty$ 時趨近於 $0$；
3. 兩者相加得到一條**單谷凹向上**的曲線（有一個極小值，對應等高圓周運動）。

由初始條件算出常數 $E$ 後，在圖上畫一條高度為 $E$ 的水平線，與 $U_{\text{eff}}\left(s\right)$ 曲線相交於兩點 $s_{\min}$ 與 $s_{\max}$：

$$
s_{\min} \le s\left(t\right) \le s_{\max}
$$

這代表質點到 $z$ 軸的垂直距離 $s$ 永遠被夾在 $s_{\min}$ 與 $s_{\max}$ 之間（也因 $z = s\cot\alpha$，高度 $z$ 同時被夾在兩個水平圓環之間上下來回振盪）！

---

### 3.3 完整軌跡與正向力的物理解釋

[▶ 45:44](https://youtu.be/zDSdi3LGUhk?t=2744)

結合第一個守恆量 $l_0 = ms^2\dot\phi$，就能把整個三維軌跡畫出來：
- **旋轉方向永遠不反轉**：因為 $m > 0$、$s^2 > 0$，所以 $\dot\phi$ 的正負號永遠和常數 $l_0$ 一致：
  - 若 $l_0 > 0 \implies \dot\phi > 0$ 恆成立（由上往下看永遠逆時針繞 $z$ 軸轉）；
  - 若 $l_0 < 0 \implies \dot\phi < 0$ 恆成立（永遠順時針轉）。
- **低處轉得快、高處轉得慢**：由 $\dot\phi = \dfrac{l_0}{ms^2}$：
  - 質點在較低處（$s$ 較小，靠近 $s_{\min}$）時，$\left|\dot\phi\right|$ 較大，繞軸轉得較快；
  - 質點在較高處（$s$ 較大，靠近 $s_{\max}$）時，$\left|\dot\phi\right|$ 較小，繞軸轉得較慢。
- **為什麼質點在重力向下拉的情況下還能往上爬？** [▶ 49:56](https://youtu.be/zDSdi3LGUhk?t=2996)：
  - 圓錐面給質點的正向力 $\vec{N}$ 垂直於錐面，有兩個分量：**水平向心分量**（提供繞 $z$ 軸打圈圈的向心力）與**鉛直向上分量**（對抗重力）。
  - 在**低處**（$s$ 較小），質點繞得很快，需要較大的向心力，因此**正向力 $N$ 較大**；正向力夠大時，它的鉛直向上分量會**蓋過重力 $mg$**，把質點往上推！
  - 到了**高處**（$s$ 較大），繞得變慢，正向力變小，其鉛直分量小於重力，重力又把質點拉回下方。一切物理直覺完全自洽！

（下課時間已到，方法二收尾與方法一對比、以及第四個例題留待第 38 集繼續。）

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 輔助拉氏量（方法二） | $\tilde L = \frac{1}{2}m\left(\dot s^2 + s^2\dot\phi^2 + \dot z^2\right) - mgz + \lambda\left(t\right)\left(s - z\tan\alpha\right)$ | 圓柱對稱用 $\left(s, \phi, z\right)$；約束對所有 $t$ 成立故配 $\lambda\left(t\right)$ |
| 第一個守恆量 | $l_0 = ms^2\dot\phi =$ 常數 | $\tilde L$ 不含 $\phi$ $\implies$ 繞 $z$ 軸角動量守恆，$\dot\phi$ 永不變號 |
| 不定乘子 $\lambda$ | $\lambda = -mg\sin\alpha\cos\alpha - \dfrac{l_0^2}{ms^3}\cos^2\alpha$ | 聯立 $s, z$ 方程與 $\ddot z = \ddot s\cot\alpha$（對應正向力 $\lambda = -N\cos\alpha$） |
| 徑向運動方程 | $m\ddot s - \dfrac{l_0^2}{ms^3}\sin^2\alpha + mg\sin\alpha\cos\alpha = 0$ | 代回 $\lambda$ 並合併 $-1 + \cos^2\alpha = -\sin^2\alpha$ |
| 第二個守恆量 | $\frac{1}{2}m\dot s^2 + \underbrace{\frac{l_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha}_{U_{\text{eff}}\left(s\right)} = E$ | 徑向方程乘 $\dot s$ 湊全微分（實為 $E = E_{\text{tot}}\sin^2\alpha$） |
| 定性軌跡 | 夾在 $s_{\min} \le s \le s_{\max}$ 兩水平圓環間上下振盪並單向繞軸旋轉 | 低處 $s$ 小 $\Rightarrow \lvert\dot\phi\rvert$ 大、$N$ 大、向上分量大於 $mg$ 推回上方 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 倒置圓錐例題的方法二收尾與方法一對比 | 第 38 集（13-1）接著完成例題三的方法一（直接消去 $z$），並進入第四個例題 |
| 有效位能 $U_{\text{eff}}\left(s\right)$ 畫圖做定性軌道分析 | 理論力學（二）第 47 集起（Ch. 8 聯心力問題，含 §8.10 重返本題細論軌道穩定性） |
| 拉氏量不含某坐標 $\phi \implies$ 對應廣義動量 $ms^2\dot\phi$ 守恆 | 第 42 集（循環坐標）與第 46 集（對稱性與守恆律） |

---

## 附：本集一句話總結

> **倒置圓錐面上的質點藉方法二求得正向力資訊 $\lambda = -mg\sin\alpha\cos\alpha - \frac{l_0^2}{ms^3}\cos^2\alpha$，再配合角動量守恆 $l_0 = ms^2\dot\phi$ 與守恆量 $E = \frac{1}{2}m\dot s^2 + U_{\text{eff}}\left(s\right)$，直接看出質點在兩水平圓環之間上下振盪、單向繞軸旋轉的完整動態。**

---

*筆記依據林立教授「理論力學（一）」12-3 錄影逐字稿（whisper large-v3-turbo，51:56）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§7.4 Example 7.4 整理。*
