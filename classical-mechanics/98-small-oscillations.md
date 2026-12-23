---
course: 理論力學（二）（中興大學物理系，林立）
episode: 98
lecture: 16-3（小振幅振盪）
date: —
video: https://youtu.be/k1PUwTBgxys
notes: 課本 `Thornton & Marion` Ch. 12 §12.2 (pp. 469–472)、§12.4 (pp. 475–481)
---

# 第 98 集 · 16-3：小振幅振盪 [▶ 影片](https://youtu.be/k1PUwTBgxys)

← 上一集：[97](97-symmetric-top-with-external-torque-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：無（本課程最後一集）

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 98 集（學期最後一堂）
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（39:52，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§12.2、§12.4
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「小振幅振盪」聽成「小正伏震盪／小政府震盪」、「固態物理」聽成「固材物理」、「比熱」聽成「抵熱」、「質點」聽成「尺點／值點／指點／局點」、「虎克定律」聽成「呼克／乎乎克定律」、「$\kappa$」聽成「Capa／kappa」、「耦合」聽成「偶合／我和」、「本徵值」聽成「本正值／試證四」、「歸一化」聽成「歸1化」、「轉置」聽成「轉制／轉質／轉據」、「複數」聽成「負數」、「猜解」聽成「拆解」、「非零解」聽成「非0解」、「有心力」聽成「連心力」等。老師寫黑板、不說話的時段，字幕是雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 學期最後一堂，簡介課本第 12 章。很多質點用彈簧連在一起，方程式會**耦合**（互相牽扯）。辦法是換一組新變數，把矩陣**對角化**，每個新變數就各自做簡單的振盪。先做兩個質點的例子，再推廣到三維固體。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 兩個質點、三個彈簧](#1-兩個質點三個彈簧)
- [2. 把矩陣對角化](#2-把矩陣對角化)
- [3. 換新變數，解除耦合](#3-換新變數解除耦合)
- [4. 三維固體的小振幅振盪](#4-三維固體的小振幅振盪)
- [5. 解運動方程](#5-解運動方程)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與其他集數的連結](#7-與其他集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 兩個質點、三個彈簧 | [▶ 00:00](https://youtu.be/k1PUwTBgxys?t=0) | §12.2、Fig. 12-1 (pp. 469–470) |
| 把矩陣對角化 | [▶ 05:11](https://youtu.be/k1PUwTBgxys?t=311) | — |
| 換新變數 | [▶ 09:56](https://youtu.be/k1PUwTBgxys?t=596) | Eqs. (12.11)–(12.15) (pp. 471–472) |
| 三維固體 | [▶ 20:37](https://youtu.be/k1PUwTBgxys?t=1237) | §12.4 (pp. 475–477) |
| 解運動方程 | [▶ 27:15](https://youtu.be/k1PUwTBgxys?t=1635) | Eqs. (12.38)–(12.44) (pp. 478–479) |

> **用在哪裡**：固態物理的固體比熱，以及一些統計物理的問題。

---

## 1. 兩個質點、三個彈簧

[▶ 00:00](https://youtu.be/k1PUwTBgxys?t=0)

一維，忽略重力。牆－彈簧 $\kappa$－質點 $M$－彈簧 $\kappa_{12}$－質點 $M$－彈簧 $\kappa$－牆。彈簧都滿足虎克定律。$x_1$、$x_2$ 各自從**平衡位置**量起，向右為正。

由 $F = ma$：

$$
\begin{aligned}
M\ddot x_1 &= -\kappa x_1 - \kappa_{12}\left(x_1 - x_2\right) = -\left(\kappa + \kappa_{12}\right)x_1 + \kappa_{12}x_2 \\
M\ddot x_2 &= -\kappa_{12}\left(x_2 - x_1\right) - \kappa x_2 = \kappa_{12}x_1 - \left(\kappa + \kappa_{12}\right)x_2
\end{aligned}
$$

> **黑板筆誤**：黑板上第二式的中間寫成 $+\kappa x_2$，應該是 $-\kappa x_2$。黑板的下一行是對的，和課本 Eq. (12.1) (p. 470) 一致。

寫成矩陣：

$$
\frac{d^2}{dt^2}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}
= \begin{pmatrix} -\frac{\kappa + \kappa_{12}}{M} & \frac{\kappa_{12}}{M} \\ \frac{\kappa_{12}}{M} & -\frac{\kappa + \kappa_{12}}{M} \end{pmatrix}
\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}
$$

$\ddot x_1$ 牽涉到 $x_2$，$\ddot x_2$ 牽涉到 $x_1$，這就是**耦合**。解除耦合，在數學上就是把這個方陣**對角化**。

---

## 2. 把矩陣對角化

[▶ 05:11](https://youtu.be/k1PUwTBgxys?t=311)

把上面的方陣叫做 $K$。它是**實對稱**方陣，是厄密特方陣的特例，所以：

- 一定能對角化。
- 本徵值 $\lambda_1, \lambda_2$ 一定是實數。
- 不同本徵值的本徵向量一定**正交**。

設 $K\vec u_1 = \lambda_1\vec u_1$，$K\vec u_2 = \lambda_2\vec u_2$，並且歸一化：

$$
\vec u_1^{\,T}\vec u_1 = 1, \qquad \vec u_2^{\,T}\vec u_2 = 1, \qquad \vec u_1^{\,T}\vec u_2 = 0
$$

把兩個本徵向量排成兩行，得到方陣 $S = \begin{pmatrix} \vec u_1 & \vec u_2 \end{pmatrix}$。它是正交方陣，$S^{-1} = S^T$，而且

$$
\boxed{S^T K S = \begin{pmatrix} \lambda_1 & 0 \\ 0 & \lambda_2 \end{pmatrix}}
$$

（$K$、$\vec u$、$S$ 是筆記取的名稱，黑板上用空的括號和 ①、② 表示。）

---

## 3. 換新變數，解除耦合

[▶ 07:50](https://youtu.be/k1PUwTBgxys?t=470)

原式兩邊從左乘上 $S^T$，中間插入 $SS^T = 1$。$S$ 和時間無關，可以拿進微分裡：

$$
\frac{d^2}{dt^2}\left[S^T\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}\right] = \left(S^T K S\right)\left[S^T\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}\right]
$$

定義**新變數** [▶ 09:56](https://youtu.be/k1PUwTBgxys?t=596)：

$$
\begin{pmatrix} \eta_1 \\ \eta_2 \end{pmatrix} \equiv S^T\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}
$$

$\eta_1$、$\eta_2$ 是 $x_1$、$x_2$ 的線性組合。方程式變成

$$
\boxed{\ddot\eta_1 = \lambda_1\eta_1, \qquad \ddot\eta_2 = \lambda_2\eta_2}
$$

沒有耦合了，可以分開解：

| $\lambda$ | 解 |
|---|---|
| 正 | $e^{\sqrt{\lambda}t}$ 和 $e^{-\sqrt{\lambda}t}$ |
| 負 | $\cos\sqrt{\lvert\lambda\rvert}\,t$ 和 $\sin\sqrt{\lvert\lambda\rvert}\,t$ |

彈簧系統應該是振盪，不會暴漲，所以老師說 $\lambda_1$、$\lambda_2$ 應該都是**負**的。（黑板上寫 $\cos\sqrt{\lambda_2}t$，負的 $\lambda$ 要加絕對值。）

最後換回原來的變數：

$$
\begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = S\begin{pmatrix} \eta_1 \\ \eta_2 \end{pmatrix}
$$

> 以下**不是逐字稿內容**，是把 §1 的方陣直接算完得到的，結果和課本 Eqs. (12.8)、(12.11) (p. 471) 一致。老師沒有算出具體數值：
>
> | 本徵值 | 歸一化本徵向量 | 角頻率 | 怎麼動 |
> |---|---|---|---|
> | $\lambda_1 = -\frac{\kappa + 2\kappa_{12}}{M}$ | $\frac{1}{\sqrt 2}\left(1, -1\right)$ | $\omega_1 = \sqrt{\frac{\kappa + 2\kappa_{12}}{M}}$ | 兩個質點反向 |
> | $\lambda_2 = -\frac{\kappa}{M}$ | $\frac{1}{\sqrt 2}\left(1, 1\right)$ | $\omega_2 = \sqrt{\frac{\kappa}{M}}$ | 兩個質點同向，中間的彈簧不伸縮 |
>
> 兩個都是負的，所以真的都是振盪。

> 【課本補充】$\eta_1$、$\eta_2$ 叫做**簡正座標**（normal coordinates），每一個只用一個頻率振盪 (p. 468)。

**留給大家做** [▶ 15:35](https://youtu.be/k1PUwTBgxys?t=935)：兩個質量是 $m_1, m_2$，彈簧是 $\kappa_1, \kappa_{12}, \kappa_2$，全都不相等，要怎麼對角化？

> 以下**不是逐字稿內容**，是依 §1 的步驟推論的提示：這時除以質量後，方陣的兩個非對角元素是 $\frac{\kappa_{12}}{m_1}$ 和 $\frac{\kappa_{12}}{m_2}$，不相等，**不再對稱**。可以改用 §5 的方法，或先令 $y_i = \sqrt{m_i}\,x_i$，方陣就又變回對稱。

> 【口頭】老師說這個主題在觀念和數學上都不難，所以把時間多留給比較難的剛體運動，這章只講綱要，其餘自己看課本。

---

## 4. 三維固體的小振幅振盪

[▶ 20:37](https://youtu.be/k1PUwTBgxys?t=1237)

固體由很多原子組成，相鄰原子之間有化學鍵。用**彈簧**來模擬化學鍵，彈性係數是可調的參數。假設整塊固體的質心不動。

**位能**：對平衡位置做 Taylor 展開，取到二階。

- 平衡點的**一階項是零**。
- 平衡是**穩定**的，所以二階項的方陣是**正定**的。

**拉氏量**（$q_i$ 是廣義座標）：

$$
\boxed{L \approx \frac{1}{2}\sum_{i,j} m_{ij}\,\dot q_i\dot q_j - \frac{1}{2}\sum_{i,j} A_{ij}\,q_iq_j}
$$

$$
m_{ij} = m_{ji}, \qquad A_{ij} = A_{ji}, \qquad \text{兩個都是實對稱、正定}
$$

如果用直角座標，動能就是 $\frac{1}{2}\sum_\alpha m_\alpha\lvert\dot{\vec r}_\alpha\rvert^2$，沒有交叉項。用一般的廣義座標，才會有交叉項。

> 【課本補充】$A_{jk} = \left.\frac{\partial^2 U}{\partial q_j\partial q_k}\right|_0$，在平衡點取值，Eq. (12.33) (p. 476)。

---

## 5. 解運動方程

[▶ 27:15](https://youtu.be/k1PUwTBgxys?t=1635)

由 $\frac{d}{dt}\frac{\partial L}{\partial\dot q_i} - \frac{\partial L}{\partial q_i} = 0$：

$$
\sum_j\left(A_{ij}q_j + m_{ij}\ddot q_j\right) = 0, \qquad i = 1, 2, 3, \dots
$$

**猜解** [▶ 31:53](https://youtu.be/k1PUwTBgxys?t=1913)：因為是小振幅振盪，期待振盪型的解：

$$
q_j\left(t\right) = a_j\cos\left(\omega t - \delta_j\right) = \mathrm{Re}\left(a_j\,e^{i\omega t}\right)
$$

最後一式的 $a_j$ 是**複數**，相位角已經併進去了。

**代入**：$\ddot q_j = -\omega^2 q_j$，得到

$$
\sum_j\left(A_{ij} - \omega^2 m_{ij}\right)q_j = 0
$$

**要有非零解，行列式必須是零** [▶ 35:57](https://youtu.be/k1PUwTBgxys?t=2157)：

$$
\boxed{\det\left(A_{ij} - \omega^2 m_{ij}\right) = 0}
$$

展開後是 $\omega^2$ 的 $N$ 次方程式，解出 $N$ 個 $\omega^2$，就是 $N$ 個本徵值。

**最後**，把每一個 $\omega_r^2$ 代回去，解出對應的本徵向量，得到第 $r$ 個解 $q_j^{\left(r\right)}\left(t\right) = \mathrm{Re}\left(a_j^{\left(r\right)}e^{i\omega_r t}\right)$。

> 【課本補充】一般的解是把這 $N$ 個解全部加起來，Eq. (12.44) (p. 479)。

> 【口頭】宏觀的固體，$N$ 可以大到 $10^{23}$。但是原理就是這樣，和兩個質點的例子一樣，觀念上沒有新的東西。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 耦合 | $\ddot x_1$ 牽涉到 $x_2$ | 矩陣有非對角元素 |
| 對角化 | $S^T K S$ 是對角方陣 | $K$ 實對稱，本徵向量正交歸一 |
| 新變數 | $\eta = S^T x$，$\ddot\eta_i = \lambda_i\eta_i$ | 乘上 $S^T$，中間插入 $SS^T = 1$ |
| 兩個質點的頻率 | $\omega_1^2 = \frac{\kappa + 2\kappa_{12}}{M}$，$\omega_2^2 = \frac{\kappa}{M}$ | 反向較快，同向較慢 |
| 一般的拉氏量 | $\frac{1}{2}\sum m_{ij}\dot q_i\dot q_j - \frac{1}{2}\sum A_{ij}q_iq_j$ | 位能展開到二階，一階項是零 |
| 一般的頻率 | $\det\left(A_{ij} - \omega^2 m_{ij}\right) = 0$ | 猜 $e^{i\omega t}$，要有非零解 |

---

## 7. 與其他集數的連結

| 本集觀念 | 前面在哪裡出現過 |
|---|---|
| 實對稱方陣對角化、本徵值與本徵向量 | [第 86 集](86-rigid-body-review-and-principal-axes-intro.md)、[第 88 集](88-principal-moments-and-principal-axes-continued.md)：剛體的主軸與主值 |
| 用複數寫振盪的解 | [第 19 集](19-complex-method-fourier-driving-and-average-power.md)：複數法 |

這是本課程的最後一集。

---

## 附：本集一句話總結

> **一堆彈簧互相牽扯時，換一組對的變數，就變成一個一個各自振盪的簡單問題。**

---

*筆記依據林立教授「理論力學（二）」16-3 錄影逐字稿（whisper large-v3-turbo，39:52）、黑板影格與 `Thornton & Marion`（5th ed.）§12.2、§12.4 整理。*
