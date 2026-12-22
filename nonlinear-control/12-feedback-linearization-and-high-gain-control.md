---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 12
lecture: Lec12（第七週）
date: Week 7
video: https://youtu.be/33rIVhx1W4k
notes: 課本 `Khalil` 3rd ed. §13.1（pp. 505–507）、§4.8（pp. 168–169）
---

# 第 12 集 · 第七週：回授線性化與高增益控制器 [▶ 影片](https://youtu.be/33rIVhx1W4k)

← 上一集：[11](11-uub-and-barbalat-lemma.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[13](13-high-frequency-and-adaptive-control.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 12 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（32:11，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §13.1、§4.8
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「feedback linearization」聽成「feedback in generalization／feedback linear relation／feedback in the relation／big fat linearization／free band」，「open-loop」聽成「open-door／open-root／open-tooth／open-new」，「closed-loop」聽成「cross-loop／cross-flow／cross-through」，「known constant」聽成「non-constant／non-positive constant」，「phase portrait」聽成「face portrait」，「pole placement」聽成「poor placement」，「Lyapunov function」聽成「above function／variable function／battery」，「mass」聽成「math」，「UUB」聽成「UB／Uub」，「asymptotically stable」聽成「oscillatory stable」。以下正文均已依投影片與黑板還原。

> 從這一集開始進入**控制器設計**。第一種方法是**回授線性化**：系統模型完全已知，就用控制輸入把非線性項消掉，讓閉迴路變成線性系統；缺點是需要精確模型，還可能把**對穩定有幫助的項**也消掉。第二種是**高增益控制器**：參數未知、但知道上界時，用較大的增益壓住不確定性；代價是狀態只能進到原點附近的小範圍（**UUB**），不保證收斂到零。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回授線性化（Feedback Linearization）](#1-回授線性化feedback-linearization)
  - [1.1 例 1：消掉非線性項](#11-例-1消掉非線性項)
  - [1.2 穩定性與收斂速度](#12-穩定性與收斂速度)
  - [1.3 限制：控制器裡的每一項都要已知](#13-限制控制器裡的每一項都要已知)
- [2. 不要消掉好的項](#2-不要消掉好的項)
  - [2.1 例 2：全部消掉的做法](#21-例-2全部消掉的做法)
  - [2.2 改良：保留 $-x^3$](#22-改良保留--x3)
  - [2.3 控制量的比較](#23-控制量的比較)
- [3. 回授線性化的一般架構](#3-回授線性化的一般架構)
- [4. 高增益控制器（High Gain Controller）](#4-高增益控制器high-gain-controller)
  - [4.1 參數未知時的兩條路](#41-參數未知時的兩條路)
  - [4.2 控制器設計與推導](#42-控制器設計與推導)
  - [4.3 為什麼要取最壞情況？](#43-為什麼要取最壞情況)
  - [4.4 結論是 UUB，不是漸近穩定](#44-結論是-uub不是漸近穩定)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 回授線性化：例 1 $\dot{x} = ax^2 + u$ | [▶ 00:30](https://youtu.be/33rIVhx1W4k?t=30) | `Khalil` §13.1（pp. 505–507） |
| 閉迴路的穩定性與收斂速度 | [▶ 08:32](https://youtu.be/33rIVhx1W4k?t=512) | — |
| 例 2：保留「好的項」 | [▶ 10:07](https://youtu.be/33rIVhx1W4k?t=607) | — |
| 回授線性化的一般架構 | [▶ 17:36](https://youtu.be/33rIVhx1W4k?t=1056) | `Khalil` (13.1)–(13.4)（pp. 506–507） |
| 高增益控制器與 UUB | [▶ 18:50](https://youtu.be/33rIVhx1W4k?t=1130) | `Khalil` §4.8（pp. 168–169） |

---

## 1. 回授線性化（Feedback Linearization）

### 1.1 例 1：消掉非線性項

[▶ 00:30](https://youtu.be/33rIVhx1W4k?t=30) 考慮純量系統

$$
\dot{x} = ax^2 + u,\qquad a > 0 \text{ 為已知常數}
$$

**不加控制（$u = 0$）**：$\dot{x} = ax^2 \ge 0$。相圖上的箭頭全部朝右，從 $x > 0$ 出發會一直遠離原點，所以原點**不穩定**。

> 以下**不是逐字稿內容**，是補算的：分離變數可得 $x\left(t\right) = \dfrac{x_0}{1 - ax_0 t}$。$x_0 > 0$ 時，在有限時間 $t = \dfrac{1}{ax_0}$ 就跑到無窮大；$x_0 < 0$ 時反而會慢慢趨近 $0$。原點只有單邊吸引，所以仍是不穩定。

**目標**：設計 $u$，讓閉迴路變成想要的樣子 $\dot{x} = -x$，兩邊的箭頭都指向原點。

**設計**（[▶ 04:21](https://youtu.be/33rIVhx1W4k?t=261)）：

$$
u = \underbrace{-ax^2}_{\text{消掉非線性項}}\ \underbrace{-\,x}_{\text{加入想要的動態}}
$$

代回去：

$$
\dot{x} = ax^2 + \left(-ax^2 - x\right) = -x
$$

原本非線性的系統，加了回授後變成線性，所以叫**回授線性化**。

### 1.2 穩定性與收斂速度

[▶ 08:32](https://youtu.be/33rIVhx1W4k?t=512) 取 $V = \dfrac{1}{2}x^2$：

$$
\dot{V} = x\dot{x} = x\left(-x\right) = -x^2
$$

$V$ 為 PD 且徑向無界，$\dot{V}$ 為 ND，所以原點**全域漸近穩定**。

還能進一步算收斂速度。因為 $x^2 = 2V$：

$$
\dot{V} = -x^2 = -2V \implies V\left(t\right) = V\left(t_0\right)e^{-2\left(t - t_0\right)}
$$

$V$ 指數衰減，$\left|x\right| = \sqrt{2V}$ 也跟著指數衰減，所以是**全域指數穩定（Globally Exponentially Stable, GES）**。

> 投影片寫 $V = V\left(t_0\right)e^{-2t}$，這是 $t_0 = 0$ 的情形；一般應為 $e^{-2\left(t - t_0\right)}$。

> ⚠️ 逐字稿缺字：[▶ 08:40](https://youtu.be/33rIVhx1W4k?t=520) 字幕寫「the result is nsd」，依投影片的 $\dot{V} = -x^2$，應為 **ND**（負定）。

### 1.3 限制：控制器裡的每一項都要已知

[▶ 07:28](https://youtu.be/33rIVhx1W4k?t=448) 控制器要能實作，$u$ 右邊的每個東西都必須知道：

- **狀態** $x$ 要量得到；
- **系統參數** $a$ 要已知。

【口頭】（[▶ 04:54](https://youtu.be/33rIVhx1W4k?t=294)）實際上參數常常不知道。以汽車來說，不去量就不知道質量，而且質量可能隨時間變，還有慣量等其他參數。所以看到有人用回授線性化，第一個該問的是：「你怎麼知道你的參數？」

**優點**：閉迴路是線性的，解得出來，可以知道收斂多快。

---

## 2. 不要消掉好的項

### 2.1 例 2：全部消掉的做法

[▶ 10:07](https://youtu.be/33rIVhx1W4k?t=607) 系統多了一項：

$$
\dot{x} = ax^2 - x^3 + u
$$

照例 1 的方法，把非線性項全部消掉：

$$
u_1 = -ax^2 + x^3 - x \implies \dot{x} = -x,\quad \dot{V} = -x^2
$$

一樣是全域指數穩定。但是 $-x^3$ 其實是**好的項**，不該消掉。

**為什麼好？**（[▶ 11:43](https://youtu.be/33rIVhx1W4k?t=703)）把開迴路動態代進 $\dot{V}$：

$$
\dot{V} = x\left(ax^2 - x^3 + u\right) = ax^3 - x^4 + xu
$$

$-x^3$ 貢獻的是 $-x^4$，**不管 $x$ 是正是負都不會是正的**，會幫 $V$ 降得更快。

> 黑板與口頭（[▶ 11:55](https://youtu.be/33rIVhx1W4k?t=715)）把最後一項寫成 $-xu$，應為 $+xu$（$x$ 乘上 $+u$）。不影響後面的結論。

### 2.2 改良：保留 $-x^3$

[▶ 13:19](https://youtu.be/33rIVhx1W4k?t=799) 只消掉 $ax^2$：

$$
u_2 = -ax^2 - x
$$

$$
\dot{x} = ax^2 - x^3 + \left(-ax^2 - x\right) = -x^3 - x
$$

$$
\dot{V} = x\left(-x^3 - x\right) = -x^4 - x^2 \le -x^2
$$

$\dot{V}$ 仍為負定，而且比原本的 $-x^2$ 更負，**收斂更快**。

### 2.3 控制量的比較

[▶ 15:27](https://youtu.be/33rIVhx1W4k?t=927) 老師接著比較兩個控制器在同一個狀態下的輸出大小。先試 $x = 1$，看不出差別，改試 $x = -2$（取 $a = 1$）。黑板結果是 $-14$ 對 $-2$，結論是 $u_1$ 需要的控制量大得多。以機械手臂來說，就是馬達需要更大的電壓。

> 以下**不是逐字稿內容**，是驗算的結果（$a = 1$）：
>
> | 狀態 | $u_1 = -x^2 + x^3 - x$ | $u_2 = -x^2 - x$ |
> |---|---|---|
> | $x = -2$ | $-4 - 8 + 2 = -10$ | $-4 + 2 = -2$ |
> | $x = 2$ | $-4 + 8 - 2 = 2$ | $-4 - 2 = -6$ |
>
> - 黑板的 $-14$ 是最後一項正負號算錯（$-x = +2$），正確是 $-10$。在 $x = -2$ 時結論不變：$u_1$ 比較大。
> - 但在 $x = 2$ 時反過來，$u_2$ 比較大。所以「保留好的項**一定**比較省力」並不成立，要看狀態與 $a$。**確定成立的是 $\dot{V}$ 更負、收斂更快。**

**結論**：回授線性化的第二個缺點，是照公式做會把好的項也消掉。設計前先看每一項對 $\dot{V}$ 的貢獻，有幫助的就留著。

---

## 3. 回授線性化的一般架構

[▶ 17:36](https://youtu.be/33rIVhx1W4k?t=1056)（投影片，對應 `Khalil` (13.1)–(13.3)，pp. 506–507）

| 步驟 | 式子 |
|---|---|
| 系統結構 | $\dot{x} = Ax + B\gamma\left(x\right)\left[u - \alpha\left(x\right)\right]$ |
| 控制器 | $u = \alpha\left(x\right) + \gamma\left(x\right)^{-1}v$ |
| 閉迴路 | $\dot{x} = Ax + Bv$ |
| 設計 $v$ | 用線性方法，例如極點配置（pole placement） |

代入驗證：

$$
B\gamma\left(x\right)\left[\alpha\left(x\right) + \gamma\left(x\right)^{-1}v - \alpha\left(x\right)\right] = B\gamma\left(x\right)\gamma\left(x\right)^{-1}v = Bv
$$

- $\alpha\left(x\right)$ 負責**消掉**非線性項；$\gamma\left(x\right)^{-1}$ 負責**抵銷**輸入前面的非線性增益。
- $\alpha$ 和 $\gamma$ 都必須已知。

> 【課本補充】`Khalil` §13.1（pp. 506–507）另外要求 $\left(A, B\right)$ **可控**，而且 $\gamma\left(x\right)$ 在工作範圍內**可逆**。之後取 $v = -Kx$，使 $A - BK$ 為 Hurwitz（所有特徵值實部為負），完整控制律為 $u = \alpha\left(x\right) - \gamma\left(x\right)^{-1}Kx$。若系統不是這個形式，有時可以先做變數變換 $z = T\left(x\right)$ 再線性化。

> 以下**不是逐字稿內容**，是對照例 1：$\dot{x} = ax^2 + u$ 相當於 $A = 0$、$B = 1$、$\gamma = 1$、$\alpha\left(x\right) = -ax^2$、$v = -x$。

---

## 4. 高增益控制器（High Gain Controller）

### 4.1 參數未知時的兩條路

[▶ 18:50](https://youtu.be/33rIVhx1W4k?t=1130) 如果參數不知道，回授線性化就不能用。有兩個選擇：

1. **高增益控制**，也稱**強健控制（robust control）**：只需要知道不確定性的**上界**。這一集講這個。
2. **適應控制（adaptive control）**：在控制器裡放未知參數的**估計值**，可以做到漸近穩定。之後再講。

### 4.2 控制器設計與推導

[▶ 19:45](https://youtu.be/33rIVhx1W4k?t=1185) 考慮

$$
\dot{x} = \theta\sin^2\left(t\right) + u,\qquad \left|\theta\right| < c
$$

$\theta$ 是**未知常數**，可正可負，只知道大小不超過 $c$。控制器結構：

$$
u = -kx + v_R
$$

$-kx$ 是線性回授，$v_R$ 是強健項。【口頭】$v_R$ 不是先猜好的，而是從穩定性分析倒推出來的。

**Step 1**：取 $V = \dfrac{1}{2}x^2$，代入動態與控制器：

$$
\dot{V} = x\left(\theta\sin^2\left(t\right) - kx + v_R\right)
$$

**Step 2**：令 $v_R = -k_2 x$：

$$
\dot{V} = -kx^2 - k_2 x^2 + \theta\sin^2\left(t\right)x
$$

**Step 3**：把不確定項換成上界：

$$
\begin{aligned}
\dot{V} &\le -kx^2 - k_2 x^2 + \left|\theta\right|\left|\sin^2\left(t\right)\right|\left|x\right| \\
&\le -kx^2 - k_2 x^2 + c\left|x\right| \qquad \left(\left|\theta\right| < c,\ \sin^2 t \le 1\right) \\
&= -kx^2 - \left(k_2\left|x\right| - c\right)\left|x\right|
\end{aligned}
$$

**Step 4**：只要括號內不是負的，就可以把整項丟掉：

$$
\boxed{\dot{V} \le -kx^2 \qquad \text{當 } k_2\left|x\right| - c > 0,\ \text{即 } \left|x\right| > \frac{c}{k_2}}
$$

### 4.3 為什麼要取最壞情況？

[▶ 22:12](https://youtu.be/33rIVhx1W4k?t=1332) 我們要 $\dot{V} < 0$，但 $\theta\sin^2\left(t\right)x$ 的正負不知道：$\theta$ 未知，$x$ 的解也不知道。所以取它**可能的最大值**來算。對任意實數 $a, b$：

$$
ab \le \left|ab\right| = \left|a\right|\left|b\right|
$$

**最壞情況下 $\dot{V}$ 都是負的，實際情況就一定是負的。** 這也是等號變成不等號的原因。

### 4.4 結論是 UUB，不是漸近穩定

[▶ 25:55](https://youtu.be/33rIVhx1W4k?t=1555) $\dot{V} \le -kx^2$ **只有在 $\left|x\right| > c/k_2$ 時才保證**。當 $x$ 越來越小，條件就不再成立：

- 狀態離原點遠時，$V$ 一直下降；
- 狀態進到原點附近後，就不能再保證 $V$ 下降。

所以狀態最後會待在原點附近的一個小範圍內，不保證到零。這叫**全域一致最終有界（Globally Uniformly Ultimately Bounded, GUUB）**。

> ⚠️ 逐字稿缺字：[▶ 25:55](https://youtu.be/33rIVhx1W4k?t=1555) 字幕寫「it's globally uniformly stable」，依投影片應為 **GUUB**。

**更緊的界**（[▶ 29:48](https://youtu.be/33rIVhx1W4k?t=1788)）：把兩個負的二次項合併，黑板寫

$$
\dot{V} \le -\left(k + k_2\right)x^2 + c\left|x\right|
$$

右邊等於零的位置是

$$
\left|x\right| = \frac{c}{k + k_2} \ne 0
$$

只要 $c \ne 0$，這個值就不是零。$c$ 來自不確定性；如果沒有不確定性（$c = 0$），就能收斂到原點。

> 【課本補充】`Khalil` §4.8（pp. 168–169）用 $\dot{x} = -x + \delta\sin t$ 說明同一件事：$\dot{V} \le -x^2 + \delta\left|x\right|$ 在 $\left|x\right| > \delta$ 時為負，所以解最終會進入並留在原點附近。Definition 4.6 定義 UUB：存在最終界 $b$，使得從 $\left\|x\left(t_0\right)\right\| \le a$ 出發的解，經過一段**與 $t_0$ 無關**的時間 $T\left(a, b\right)$ 之後，都滿足 $\left\|x\left(t\right)\right\| \le b$。

> 以下**不是逐字稿內容**，是推論的：
> 1. **增益的作用**：這個例子可以直接解出來。令 $K = k + k_2$，則
>    $$
>    \left|x\left(t\right)\right| \le \left|x\left(t_0\right)\right|e^{-K\left(t - t_0\right)} + \frac{c}{K}\left(1 - e^{-K\left(t - t_0\right)}\right)
>    $$
>    所以增益越大，最後的範圍 $c/K$ 越小、收斂也越快，但**有限的增益不會讓範圍變成零**。代價是控制量變大，也會放大量測雜訊。這就是「高增益」名稱的由來。
> 2. 老師說 $x$ 很小時「$\dot{V}$ 是正的」（[▶ 28:12](https://youtu.be/33rIVhx1W4k?t=1692)）。嚴格說，變正的是 $\dot{V}$ 的**上界**，$\dot{V}$ 本身可正可負；正確說法是「不能保證 $\dot{V}$ 為負」。
> 3. 為什麼到不了零？因為 $x = 0$、$u = 0$ 時 $\dot{x} = \theta\sin^2\left(t\right)$ 通常不是零，$x = 0$ 根本**不是閉迴路的平衡點**，擾動會一直把狀態推開。

---

## 5. 一頁速查表

### 兩種控制器比較

| | 回授線性化 | 高增益控制 |
|---|---|---|
| 需要知道 | 完整模型（$\alpha$、$\gamma$、參數） | 不確定性的上界 $c$ |
| 做法 | 消掉非線性項 | 取最壞情況，用大增益壓住 |
| 例子 | $\dot{x} = ax^2 + u$，$u = -ax^2 - x$ | $\dot{x} = \theta\sin^2 t + u$，$u = -\left(k + k_2\right)x$ |
| 結果 | GES | GUUB，最終範圍約 $\dfrac{c}{k + k_2}$ |
| 缺點 | 模型要精確；可能消掉好的項 | 不保證到零；控制量大 |

### 關鍵步驟

| 目的 | 式子 | 關鍵一步 |
|---|---|---|
| 證明 GES | $\dot{V} = -x^2 = -2V$ | 把 $x^2$ 換成 $2V$，得 $V = V\left(t_0\right)e^{-2\left(t - t_0\right)}$ |
| 判斷好的項 | $x \cdot \left(-x^3\right) = -x^4 \le 0$ | 乘上 $x$ 看它對 $\dot{V}$ 的貢獻 |
| 一般架構 | $u = \alpha\left(x\right) + \gamma\left(x\right)^{-1}v$ | $\gamma$ 必須可逆 |
| 處理未知項 | $\theta\sin^2\left(t\right)x \le c\lvert x \rvert$ | $ab \le \lvert a \rvert\lvert b \rvert$ |
| 得到 UUB | $\dot{V} \le -kx^2$，當 $\lvert x \rvert > c/k_2$ | 提出 $\lvert x \rvert$：$-\left(k_2\lvert x \rvert - c\right)\lvert x \rvert$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 不確定性的上界、強健項 $v_R$ | 第 13 集起的強健控制 |
| 用估計值取代未知參數 | 之後的適應控制（老師在 [▶ 19:21](https://youtu.be/33rIVhx1W4k?t=1161) 預告） |
| 從 $\dot{V}$ 倒推控制器 | 之後所有以 Lyapunov 為基礎的設計 |

---

## 附：本集一句話總結

> **模型已知，就用控制把非線性項消掉（回授線性化），但好的項要留著；參數未知、只知道上界，就用高增益壓住最壞情況，代價是狀態只能進到原點附近的小範圍（UUB）。**

---

*筆記依據程登湖教授「非線性控制系統」Lec12 第七週錄影逐字稿（whisper large-v3-turbo，32:11）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §13.1、§4.8 整理。*
