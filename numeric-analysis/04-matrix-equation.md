---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 4
lecture: CH4 Matrix Equation
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/VCdMLSRxzLA
notes: 講義 `4_講義_CH4 Matrix Equation.pdf` pp. 1–31
---

# 第 4 集 · CH4：Matrix Equation（線性聯立方程組的數值解） [▶ 影片](https://youtu.be/VCdMLSRxzLA)

← 上一集：[03](03-interpolation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-differentiation-and-integration.md) →

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 4 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（3:16:15，whisper large-v3-turbo）＋ 講義 `4_講義_CH4 Matrix Equation.pdf` pp. 1–31
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 把「norm」聽成「none／No／known」，「未知數」聽成「位置數」，「聯立」聽成「連力／聯力」，「矩陣」聽成「舉證／矩正」，「行列式值」聽成「行列市值」，「non-singular」聽成「Singulate」，「實數」聽成「時數／十數」，「倍」聽成「貝」，「共軛複數」聽成「共二負數」，「positive definite」聽成「positive definet／positive defining／positive diviner」，「ill-posed」聽成「ear post／year post」，「$\tilde b$／$\tilde x$」聽成「BTUTA／Btutor／XTU」，「高斯消去法」聽成「高師銷區法／高式消去法／高時效去法／高絲銷去把」等，「Jacobi」聽成「Jacobbe／Jocobie／Jocopy／Jokubi」，「Gauss-Seidel」聽成「Gauss-Sidal／高斯塞斗／高斯塞多」，「Doolittle」聽成「Dolito」，「spectral radius」聽成「spatial radius／Special Radius」，「eigenvalue」聽成「IgonValue」，「gradient」聽成「軌點／軌連」，「$\phi$ 函數」聽成「費函數／V 函數／F 函數」，「conjugate」聽成「conjugated」，「preconditioner」聽成「Prepondition／preconditional」，「residual」正確，「收斂」聽成「修煉／收鏈」，「初猜值」聽成「出差值／拆」，「第 $k$ 次」聽成「DK次」，「照抄」聽成「造超／造鈔」，「倒數」聽成「導數」，「積分」寫成「為積分」，「誤差向量 $e$」聽成「1 向量」，「row interchange」聽成「roll interchange」。以下正文一律依講義還原，不再逐處標註。

> 這一集處理工程數值計算最常碰到的問題：解 $A\mathbf x=\mathbf b$。先備知識是**向量與矩陣的 norm**、**condition number**（決定問題是否 ill-posed）。接著是兩大類解法：**直接法**——三角矩陣的前／後代入、**高斯消去法**與各種 **pivoting**、**LU decomposition**（Doolittle、Crout、Cholesky，以及「高斯消去法本身就是 LU 分解」）；**迭代法**——一般形式 $\mathbf x^{\left(k+1\right)}=T\mathbf x^{\left(k\right)}+\mathbf c$ 收斂 $\iff\rho\left(T\right)<1$，**Jacobi、Gauss-Seidel、Relaxation（SOR）**，以及把 $A\mathbf x=\mathbf b$ 化成最小值問題的 **Gradient iteration、Conjugate direction、Conjugate Gradient**，最後點到 **Preconditioner** 的觀念。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為什麼需要數值解矩陣方程式](#1-為什麼需要數值解矩陣方程式)
- [2. 向量 norm 與矩陣 norm](#2-向量-norm-與矩陣-norm)
- [3. Condition number 與 well/ill-posed 問題](#3-condition-number-與-wellill-posed-問題)
- [4. 三角矩陣：Backward 與 Forward Substitution](#4-三角矩陣backward-與-forward-substitution)
- [5. 高斯消去法（Gaussian Elimination）](#5-高斯消去法gaussian-elimination)
- [6. Pivoting](#6-pivoting)
  - [6.1 Pivoting：往下找第一個非零](#61-pivoting往下找第一個非零)
  - [6.2 Partial pivoting：找絕對值最大](#62-partial-pivoting找絕對值最大)
  - [6.3 Scaled pivoting：比相對大小](#63-scaled-pivoting比相對大小)
  - [6.4 Maximal pivoting：行列都換](#64-maximal-pivoting行列都換)
- [7. LU Decomposition](#7-lu-decomposition)
  - [7.1 用 LU 解 Ax=b](#71-用-lu-解-axb)
  - [7.2 自由度與逐列求 L、U](#72-自由度與逐列求-lu)
  - [7.3 Doolittle、Crout、Cholesky 與 positive definite](#73-doolittlecroutcholesky-與-positive-definite)
  - [7.4 高斯消去法就是 LU 分解](#74-高斯消去法就是-lu-分解)
  - [7.5 高斯消去法 vs LU：什麼時候該存 LU](#75-高斯消去法-vs-lu什麼時候該存-lu)
- [8. 迭代法的一般架構](#8-迭代法的一般架構)
  - [8.1 Residual 與停止準則](#81-residual-與停止準則)
  - [8.2 x⁽ᵏ⁺¹⁾ = T x⁽ᵏ⁾ + c 與收斂定理](#82-xᵏ¹--t-xᵏ--c-與收斂定理)
  - [8.3 收斂定理的證明](#83-收斂定理的證明)
- [9. Jacobi Iteration Method](#9-jacobi-iteration-method)
- [10. Gauss-Seidel Iteration Method](#10-gauss-seidel-iteration-method)
  - [10.1 用最新的分量](#101-用最新的分量)
  - [10.2 Strictly diagonally dominant 收斂定理](#102-strictly-diagonally-dominant-收斂定理)
  - [10.3 另一個角度：每次滿足一道方程式](#103-另一個角度每次滿足一道方程式)
- [11. Relaxation Method](#11-relaxation-method)
- [12. 把 Ax=b 變成最小值問題](#12-把-axb-變成最小值問題)
- [13. Gradient Iteration Method](#13-gradient-iteration-method)
- [14. Conjugate Direction Method](#14-conjugate-direction-method)
- [15. Conjugate Gradient Method](#15-conjugate-gradient-method)
  - [15.1 用 Gram-Schmidt 式的公式造 A-正交方向](#151-用-gram-schmidt-式的公式造-a-正交方向)
  - [15.2 收斂定理](#152-收斂定理)
  - [15.3 四個性質與化簡後的演算法](#153-四個性質與化簡後的演算法)
- [16. Preconditioner](#16-preconditioner)
- [17. 一頁速查表](#17-一頁速查表)
- [18. 與後續集數的連結](#18-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 問題設定、為什麼要數值解、方法總覽 | [▶ 00:00](https://youtu.be/VCdMLSRxzLA?t=0) | p. 1 |
| 向量 norm、矩陣 norm | [▶ 06:18](https://youtu.be/VCdMLSRxzLA?t=378) | p. 2 |
| Condition number、well/ill-posed | [▶ 15:12](https://youtu.be/VCdMLSRxzLA?t=912) | pp. 3–4 |
| Backward／Forward substitution | [▶ 22:56](https://youtu.be/VCdMLSRxzLA?t=1376) | pp. 4–5 |
| 高斯消去法 | [▶ 28:34](https://youtu.be/VCdMLSRxzLA?t=1714) | pp. 5–7 |
| Pivoting（四種） | [▶ 37:28](https://youtu.be/VCdMLSRxzLA?t=2248) | pp. 7–9 |
| LU decomposition、Doolittle／Crout／Cholesky | [▶ 51:54](https://youtu.be/VCdMLSRxzLA?t=3114) | pp. 9–12 |
| 高斯消去法 = LU 分解 | [▶ 1:08:40](https://youtu.be/VCdMLSRxzLA?t=4120) | pp. 12–14 |
| 迭代法一般架構、$\rho\left(T\right)<1$ 定理與證明 | [▶ 1:18:37](https://youtu.be/VCdMLSRxzLA?t=4717) | pp. 15–17 |
| Jacobi | [▶ 1:39:42](https://youtu.be/VCdMLSRxzLA?t=5982) | p. 18 |
| Gauss-Seidel（兩種觀點）、diagonally dominant | [▶ 1:47:33](https://youtu.be/VCdMLSRxzLA?t=6453) | pp. 19–21 |
| Relaxation | [▶ 2:04:41](https://youtu.be/VCdMLSRxzLA?t=7481) | pp. 21–22 |
| 最小值問題、Gradient iteration | [▶ 2:11:52](https://youtu.be/VCdMLSRxzLA?t=7912) | pp. 22–24 |
| Conjugate direction | [▶ 2:37:00](https://youtu.be/VCdMLSRxzLA?t=9420) | pp. 25–26 |
| Conjugate Gradient | [▶ 2:52:27](https://youtu.be/VCdMLSRxzLA?t=10347) | pp. 27–28 |
| Preconditioner | [▶ 3:08:55](https://youtu.be/VCdMLSRxzLA?t=11335) | pp. 29–31 |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。

**記號**（[▶ 03:09](https://youtu.be/VCdMLSRxzLA?t=189)）：本章**大寫英文字母是矩陣、小寫英文字母是向量、希臘字母是實數**。筆記中向量寫成 $\mathbf x$、$\mathbf b$ 以便辨認。

---

## 1. 為什麼需要數值解矩陣方程式

[▶ 00:00](https://youtu.be/VCdMLSRxzLA?t=0)（講義 p. 1）$N$ 個未知數 $x_1,\dots,x_N$、$N$ 道線性聯立方程式：

$$
\begin{aligned}
a_{11}x_1+a_{12}x_2+\cdots+a_{1N}x_N&=b_1\\
&\ \,\vdots\\
a_{N1}x_1+a_{N2}x_2+\cdots+a_{NN}x_N&=b_N
\end{aligned}
\qquad\Longleftrightarrow\qquad A\mathbf x=\mathbf b .
$$

【口頭】線性聯立方程式不是難的數學，為什麼要設計數值方法？因為用數值方法解 ODE、PDE 時，空間和時間都要離散成網格點，推導到最後常常就是一組**非常龐大**的線性聯立方程式。100 個網格點在工程上算非常少，但就已經要解 100 道方程式；常見的是一千、一萬道，絕對不會想用手做消去法。

**解的存在**（[▶ 03:09](https://youtu.be/VCdMLSRxzLA?t=189)，講義 p. 1）：

- $\det\left(A\right)\ne0$（non-singular，$A^{-1}$ 存在）⇒ 唯一解 $\mathbf x=A^{-1}\mathbf b$。
- $\det\left(A\right)=0$（singular）⇒ 無窮多解或無解。

【口頭】數值上無解和無窮多解都很頭痛：無解電腦當然找不到；無窮多解電腦不知道要收斂到哪裡。電腦能幫上忙的，都是**有唯一解**的情況。

**兩類方法**（[▶ 04:10](https://youtu.be/VCdMLSRxzLA?t=250)）：

1. **直接法**（direct solver）：直接把 $\mathbf x$ 求出來——高斯消去法、LU decomposition。
2. **迭代法**：像求根一樣，猜 $\mathbf x$、代進去看 $A\mathbf x$ 是否等於 $\mathbf b$，不對就修正——Jacobi、Gauss-Seidel、Conjugate Gradient。不同方法提供不同的「修正建議」。
3. 兩個小技巧：**Relaxation**、**Preconditioner**——幫助不收斂的變成收斂、收斂太慢的變快。

---

## 2. 向量 norm 與矩陣 norm

[▶ 06:18](https://youtu.be/VCdMLSRxzLA?t=378)（講義 p. 2）【口頭】很多定理不證明，但要介紹，因為它們幫助我們了解方法的收斂性、準確性和問題。先認識符號。

**向量 norm 的定義**：向量空間 $V$ 上，把每個向量對應到非負實數的函數 $\left\|\cdot\right\|$，滿足三條公設：

1. $\left\|\mathbf x\right\|\ge0$，且 $\left\|\mathbf x\right\|=0\iff\mathbf x=\mathbf 0$；
2. $\left\|\lambda\mathbf x\right\|=\left|\lambda\right|\left\|\mathbf x\right\|$（$\lambda$ 是實數）；
3. $\left\|\mathbf x+\mathbf y\right\|\le\left\|\mathbf x\right\|+\left\|\mathbf y\right\|$（三角不等式）。

【口頭】norm 的定義不唯一，滿足這三條就可以當 norm。

**常用的向量 norm**（$V=\mathbb R^N$，[▶ 09:01](https://youtu.be/VCdMLSRxzLA?t=541)）：

$$
\left\|\mathbf x\right\|_2\equiv\left(\sum_{i=1}^Nx_i^2\right)^{1/2},\qquad
\left\|\mathbf x\right\|_p\equiv\left(\sum_{i=1}^N\left|x_i\right|^p\right)^{1/p},\qquad
\left\|\mathbf x\right\|_\infty\equiv\max_{1\le i\le N}\left|x_i\right| .
$$

- $L_2$-norm 就是向量的**長度**，三條公設都容易驗證（第三條就是三角形兩邊和大於等於第三邊）。
- $L_\infty$ 的直覺（[▶ 10:06](https://youtu.be/VCdMLSRxzLA?t=606)）：$p\to\infty$ 時，絕對值最大的那個分量的 $p$ 次方遠大於其他分量，其他貢獻可忽略，再取 $1/p$ 次方就剩下最大分量的絕對值。
- 【口頭】$L_2$ 與 $L_\infty$ 是最常用的。

**矩陣 norm**（[▶ 11:07](https://youtu.be/VCdMLSRxzLA?t=667)）：由向量 norm 誘導（subordinate）：

$$
\left\|A\right\|\equiv\sup\left\{\left\|A\mathbf x\right\|:\ \mathbf x\in\mathbb R^N,\ \left\|\mathbf x\right\|=1\right\}.
$$

白話：把所有單位向量拿去乘 $A$，得到的向量的 norm 取**最小上界**（sup）。搭配不同的向量 norm 就得到不同的矩陣 norm：

- $L_\infty$（[▶ 12:39](https://youtu.be/VCdMLSRxzLA?t=759)）：$\displaystyle\left\|A\right\|_\infty=\max_{1\le i\le N}\sum_{j=1}^N\left|a_{ij}\right|$——每一列元素絕對值相加，$N$ 個和取最大。
- $L_2$（[▶ 13:11](https://youtu.be/VCdMLSRxzLA?t=791)）：$\displaystyle\left\|A\right\|_2=\max_{1\le i\le N}\sigma_i$，$\sigma_i$ 是 $A$ 的 **singular value**：$A^*A$ 的 eigenvalue 為 $\sigma_i^2$，$A^*$ 是 conjugate transpose（轉置再取共軛）。
  - 【口頭】直覺：$1\times1$ 的複數 $a$，$a^*a=\left|a\right|^2$（實部平方加虛部平方）。推廣到 $N\times N$，$A^*A$ 是 positive definite，有 $N$ 個正實數 eigenvalue。
- 若 $A$ 的 eigenvalue $\lambda_i$ 都是實數且為正（例如實係數且 positive definite），則 $\displaystyle\left\|A\right\|_2=\max_i\left|\lambda_i\right|$。

---

## 3. Condition number 與 well/ill-posed 問題

[▶ 15:12](https://youtu.be/VCdMLSRxzLA?t=912)（講義 pp. 3–4）

**定義**：$A$ 可逆時，

$$
\kappa\left(A\right)\equiv\left\|A\right\|\cdot\left\|A^{-1}\right\| .
$$

性質（不證明）：

- $\kappa\left(A\right)\ge1$；
- $\kappa\left(AB\right)\le\kappa\left(A\right)\kappa\left(B\right)$；
- $\kappa\left(A\right)=\sup\limits_{\left\|\mathbf x\right\|=\left\|\mathbf y\right\|}\dfrac{\left\|A\mathbf x\right\|}{\left\|A\mathbf y\right\|}$（任意兩個 norm 相同的向量分別乘 $A$，取比值的最小上界）；
- 若所有 eigenvalue 都是正實數：$\kappa_2\left(A\right)=\lambda_{\max}/\lambda_{\min}$。

**為什麼重要**（[▶ 16:45](https://youtu.be/VCdMLSRxzLA?t=1005)）：判斷問題是 **well-posed** 還是 **ill-posed**。ill-posed：手上的資訊只要有一點點擾動（disturbance），算出的解就差很多——「失之毫釐，差之千里」。【口頭】數值上 rounding error 無可避免，如果問題對誤差又很敏感，電腦給的答案很可能就是錯的。

**推導**（[▶ 18:16](https://youtu.be/VCdMLSRxzLA?t=1096)，講義 p. 4）：先忽略 $A$ 的 rounding error，只看 $\mathbf b$ 被擾動成 $\tilde{\mathbf b}$。$A\mathbf x=\mathbf b$，$A\tilde{\mathbf x}=\tilde{\mathbf b}$：

$$
\begin{aligned}
\left\|\mathbf x-\tilde{\mathbf x}\right\|&=\left\|A^{-1}\left(\mathbf b-\tilde{\mathbf b}\right)\right\|
\le\left\|A^{-1}\right\|\left\|\mathbf b-\tilde{\mathbf b}\right\|
=\left\|A^{-1}\right\|\left\|A\mathbf x\right\|\frac{\left\|\mathbf b-\tilde{\mathbf b}\right\|}{\left\|\mathbf b\right\|}\\
&\le\left\|A^{-1}\right\|\left\|A\right\|\left\|\mathbf x\right\|\frac{\left\|\mathbf b-\tilde{\mathbf b}\right\|}{\left\|\mathbf b\right\|}.
\end{aligned}
$$

（第二個等號：乘上 $\left\|A\mathbf x\right\|/\left\|\mathbf b\right\|=1$；兩處不等式都用「乘積的 norm $\le$ norm 的乘積」。）除以 $\left\|\mathbf x\right\|>0$：

$$
\boxed{\ \frac{\left\|\mathbf x-\tilde{\mathbf x}\right\|}{\left\|\mathbf x\right\|}\le\kappa\left(A\right)\frac{\left\|\mathbf b-\tilde{\mathbf b}\right\|}{\left\|\mathbf b\right\|}\ }
$$

**解的相對誤差 ≤ condition number × $\mathbf b$ 的相對誤差。** 【口頭】例如 $\mathbf b$ 只有 1% 誤差，但 $\kappa=100$，解最糟可能有 100% 的誤差。

- $\kappa$ 很大 ⇒ **ill-conditioned**（解對 $\mathbf b$ 的微小變化很敏感）。
- $\kappa$ 小到中等 ⇒ **well-conditioned**。

---

## 4. 三角矩陣：Backward 與 Forward Substitution

[▶ 22:56](https://youtu.be/VCdMLSRxzLA?t=1376)（講義 pp. 4–5）兩個特例不需要設計數值方法，答案直接求得。

**Upper triangular**（對角線下方全為 0）→ **backward substitution**（[▶ 23:28](https://youtu.be/VCdMLSRxzLA?t=1408)）：最後一道只含 $x_N$：$a_{NN}x_N=b_N$；倒數第二道只含 $x_{N-1},x_N$，而 $x_N$ 已知……由下往上：

$$
x_N=\frac{b_N}{a_{NN}},\qquad
x_i=\frac{1}{a_{ii}}\left(b_i-\sum_{j=i+1}^Na_{ij}x_j\right),\quad i=N-1,N-2,\dots,1 .
$$

**Lower triangular**（對角線上方全為 0）→ **forward substitution**（[▶ 26:33](https://youtu.be/VCdMLSRxzLA?t=1593)）：第一道只含 $x_1$，由上往下：

$$
x_1=\frac{b_1}{a_{11}},\qquad
x_i=\frac{1}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j\right),\quad i=2,3,\dots,N .
$$

【口頭】程式就是一個迴圈，倒著做（backward）或順著做（forward）。正常情況不會這麼幸運，遇到的都是「滿滿的矩陣」，所以要學正規的方法。

---

## 5. 高斯消去法（Gaussian Elimination）

[▶ 28:34](https://youtu.be/VCdMLSRxzLA?t=1714)（講義 pp. 5–7）【口頭】和工程數學學的高斯消去法一模一樣，只是現在要把邏輯用程式指令告訴電腦。電腦只做加減乘除，不知道為什麼；人知道目的是把係數消成 0。

記第 $i$ 道方程式為 $E_i$。

**Step 1**（[▶ 30:35](https://youtu.be/VCdMLSRxzLA?t=1835)）：若 $a_{11}\ne0$，對 $i=2,\dots,N$ 做 $-\left(a_{i1}/a_{11}\right)E_1+E_i\to E_i$，第 $i$ 道的 $x_1$ 係數變 0。新係數用上標 $\left(2\right)$：

$$
a_{ik}^{\left(2\right)}=a_{ik}-\frac{a_{i1}}{a_{11}}a_{1k},\qquad
b_i^{\left(2\right)}=b_i-\frac{a_{i1}}{a_{11}}b_1,\qquad i,k=2,\dots,N;
$$

第一道不動：$a_{1k}^{\left(2\right)}=a_{1k}$、$b_1^{\left(2\right)}=b_1$（只是為了寫法一致也加上標）。程式上是**兩層迴圈**：外層 $i=2..N$，內層 $k=2..N$ 更新 $a_{ik}$ 和 $b_i$。

**Step 2**（[▶ 34:16](https://youtu.be/VCdMLSRxzLA?t=2056)）：若 $a_{22}^{\left(2\right)}\ne0$，對 $i=3,\dots,N$ 做 $-\left(a_{i2}^{\left(2\right)}/a_{22}^{\left(2\right)}\right)E_2+E_i$，把 $a_{22}$ 下面消成 0：

$$
a_{ik}^{\left(3\right)}=a_{ik}^{\left(2\right)}-\frac{a_{i2}^{\left(2\right)}}{a_{22}^{\left(2\right)}}a_{2k}^{\left(2\right)},\qquad
b_i^{\left(3\right)}=b_i^{\left(2\right)}-\frac{a_{i2}^{\left(2\right)}}{a_{22}^{\left(2\right)}}b_2^{\left(2\right)},\qquad i,k=3,\dots,N .
$$

**Step $i$**：重複（只要 $a_{ii}^{\left(i\right)}\ne0$），從第 1 欄處理到第 $N-1$ 欄。最後對角線左下全為 0：

$$
U\mathbf x=\mathbf b^{\left(N\right)}\quad\Longrightarrow\quad\text{backward substitution}.
$$

**會卡住的地方**（[▶ 37:28](https://youtu.be/VCdMLSRxzLA?t=2248)）：每一步都要除 $a_{ii}^{\left(i\right)}$。只要某一步對角線元素是 0，就做不下去（電腦不會除以 0）。

---

## 6. Pivoting

[▶ 38:28](https://youtu.be/VCdMLSRxzLA?t=2308)（講義 pp. 7–9）用在 $a_{ii}=0$ 時，**甚至它不是 0、只是很小時**也要用。【口頭】第一章教過，除以很小的數會放大 rounding error。可以設一個容忍度，覺得太小就不要它。

### 6.1 Pivoting：往下找第一個非零

[▶ 39:30](https://youtu.be/VCdMLSRxzLA?t=2370) 例：做到第 3 步發現 $a_{33}=0$。在第 3 欄往下找，假設第 4、5、6 道也是 0，第 7 道的 $x_3$ 係數才不是 0，就把第 7 道和第 3 道**對調編號**。對調方程式不改變解，數學上允許。

講義定義：第 $i$ 步，和第 $p$ 列交換，$p$ 是**大於 $i$ 且 $a_{pi}\ne0$ 的最小整數**。

### 6.2 Partial pivoting：找絕對值最大

[▶ 42:04](https://youtu.be/VCdMLSRxzLA?t=2524) 既然除越小的數越不好，那除越大的數越好。第 $i$ 步在 $a_{ii},a_{i+1,i},\dots,a_{Ni}$ 中找**絕對值最大**的：

$$
p\ge i,\qquad\left|a_{pi}\right|=\max_{i\le j\le N}\left|a_{ji}\right| .
$$

理論上 rounding error 比較小。

### 6.3 Scaled pivoting：比相對大小

[▶ 43:05](https://youtu.be/VCdMLSRxzLA?t=2585)（講義 p. 8）有人對 partial pivoting 有意見：一道方程式乘 10 倍、100 倍還是同一道方程式，直接比數字大小不公平。改成比**相對大小**：

$$
S_m\equiv\max_{i\le j\le N}\left|a_{mj}\right|,\qquad
\frac{\left|a_{pi}\right|}{S_p}=\max_{i\le j\le N}\frac{\left|a_{ji}\right|}{S_j}.
$$

**例**：

$$
\begin{aligned}
0x_1+0x_2+891.2x_3+211x_4+349.7x_5+\cdots+1086.1x_N&=415.8\\
0x_1+0x_2+8.9x_3+1.4x_4+10.2x_5+\cdots+3.7x_N&=0.9815
\end{aligned}
$$

- 絕對值：$891.2>8.9$，partial pivoting 選第一道。
- 但第二道乘 100 就變 890，明顯大於第一道。先把每道方程式**最大係數 normalize 成 1** 再比：$891.2/1086.1\approx0.82<8.9/10.2\approx0.87$，scaled pivoting 選**第二道**。

**注意**：normalize 只用在**挑選**時比較；挑完後用**原來的係數**繼續做消去，避免增加計算量和額外的 rounding error（講義：scaling is used for comparison but not really computed）。

### 6.4 Maximal pivoting：行列都換

[▶ 46:09](https://youtu.be/VCdMLSRxzLA?t=2769)（講義 pp. 8–9）發揮到「最淋漓盡致」：第 $i$ 步不只在第 $i$ 欄找，而是在第 $i$ 到第 $N$ 欄、第 $i$ 到第 $N$ 列的所有係數中找最大：

$$
p,q\ge i,\qquad\left|a_{pq}\right|=\max_{i\le j,k\le N}\left|a_{jk}\right|,
$$

再把第 $i$ 列和第 $p$ 列交換、**第 $i$ 欄和第 $q$ 欄交換**。

**例**（$i=3$，講義 p. 9）：

$$
\begin{aligned}
E_3&:\ 3.3x_3+4.8x_4+7.17x_5+\cdots+6.8x_N=5.38\\
E_4&:\ 8.9x_3+1.4x_4+10.2x_5+\cdots+3.7x_N=0.9815\\
E_5&:\ 4.1x_3+4.3x_4-3.2x_5+\cdots+0.7x_N=6.891
\end{aligned}
$$

最大的是 $10.2$（$p=4$、$q=5$）。第 3、4 道對調，第 3、5 欄對調：

$$
\begin{aligned}
E_3'=E_4&:\ 10.2x_5+1.4x_4+8.9x_3+\cdots=0.9815\\
E_4'=E_3&:\ 7.17x_5+4.8x_4+3.3x_3+\cdots=5.38\\
E_5'=E_5&:\ -3.2x_5+4.3x_4+4.1x_3+\cdots=6.891
\end{aligned}
$$

然後用 10.2 把 7.17、−3.2 消成 0。

**欄交換要連未知數一起換**（[▶ 49:16](https://youtu.be/VCdMLSRxzLA?t=2956)）：只換係數就改變了方程式。換過之後，解出來的順序是 $\left(x_1,x_2,x_5,x_4,x_3,x_6,\dots\right)$。【口頭】若換了很多次（3 跟 5、4 跟 8、7 跟 11……），每次都要**依順序記錄**，最後依紀錄一一還原。這是 maximal pivoting 最麻煩的地方，但它能把 rounding error 降到最小。

---

## 7. LU Decomposition

### 7.1 用 LU 解 Ax=b

[▶ 51:54](https://youtu.be/VCdMLSRxzLA?t=3114)（講義 pp. 9–10）想法：三角矩陣很好解，能不能把 $A$ 拆成 **lower triangular $L$** 乘 **upper triangular $U$**？

$$
A=LU,\qquad
L=\begin{pmatrix}\ell_{11}&0&\cdots&0\\ \ell_{21}&\ell_{22}&\cdots&0\\ \vdots&&\ddots&\vdots\\ \ell_{N1}&\ell_{N2}&\cdots&\ell_{NN}\end{pmatrix},\quad
U=\begin{pmatrix}u_{11}&u_{12}&\cdots&u_{1N}\\ 0&u_{22}&\cdots&u_{2N}\\ \vdots&&\ddots&\vdots\\ 0&0&\cdots&u_{NN}\end{pmatrix}.
$$

若可以（後面會看到不但可以，選擇還不只一種）：$A\mathbf x=LU\mathbf x=L\left(U\mathbf x\right)\equiv L\mathbf y=\mathbf b$。

1. **Forward substitution** 解 $L\mathbf y=\mathbf b$：$y_1=b_1/\ell_{11}$，$y_k=\left(b_k-\sum_{j=1}^{k-1}\ell_{kj}y_j\right)/\ell_{kk}$。
2. **Backward substitution** 解 $U\mathbf x=\mathbf y$：$x_N=y_N/u_{NN}$，$x_k=\left(y_k-\sum_{j=k+1}^{N}u_{kj}x_j\right)/u_{kk}$。

### 7.2 自由度與逐列求 L、U

[▶ 54:57](https://youtu.be/VCdMLSRxzLA?t=3297)（講義 pp. 10–11）

- **限制條件**：$LU=A$ 兩個 $N\times N$ 矩陣相等，$N^2$ 條。
- **自由度**：$L$ 的對角線加左下、$U$ 的對角線加右上，共 $N^2+N$ 個。

自由度多於限制，所以**一定拆得出來，而且有無窮多種拆法**。多出 $N$ 個自由度可以任意指定。

**例**：指定 $L$ 的對角線 $\ell_{ii}$ 為已知（[▶ 56:34](https://youtu.be/VCdMLSRxzLA?t=3394)），逐列寫出 $a_{ik}=\left(\text{$L$ 的第 $i$ 列}\right)\cdot\left(\text{$U$ 的第 $k$ 欄}\right)$：

- **第 1 列**：$L$ 第一列只有 $\ell_{11}$ 非零 ⇒ $\ell_{11}u_{1k}=a_{1k}$，$k=1..N$，求出 $U$ 的第一列。
- **第 2 列**（[▶ 59:10](https://youtu.be/VCdMLSRxzLA?t=3550)）：$\ell_{21}u_{11}=a_{21}$ ⇒ 求 $\ell_{21}$；$\ell_{21}u_{1k}+\ell_{22}u_{2k}=a_{2k}$，$k=2..N$ ⇒ 求 $U$ 第二列。
- **第 3 列**（[▶ 1:01:18](https://youtu.be/VCdMLSRxzLA?t=3678)）：$\ell_{31}u_{11}=a_{31}$ ⇒ $\ell_{31}$；$\ell_{31}u_{12}+\ell_{32}u_{22}=a_{32}$ ⇒ $\ell_{32}$；$\ell_{31}u_{1k}+\ell_{32}u_{2k}+\ell_{33}u_{3k}=a_{3k}$，$k=3..N$ ⇒ $U$ 第三列。
- **一般第 $i$ 列**（講義 p. 11）：
$$
\sum_{m=1}^{k}\ell_{im}u_{mk}=a_{ik},\quad k=1,\dots,i-1\ \left(\text{求 }\ell_{ik}\right);\qquad
\sum_{m=1}^{i}\ell_{im}u_{mk}=a_{ik},\quad k=i,\dots,N\ \left(\text{求 }u_{ik}\right).
$$

每一道方程式都**只有一個未知數**，所以很容易。程式：外層 $i=1..N$；內層分兩段，先 $k=1..i-1$ 求 $\ell$、再 $k=i..N$ 求 $u$。

### 7.3 Doolittle、Crout、Cholesky 與 positive definite

[▶ 1:05:29](https://youtu.be/VCdMLSRxzLA?t=3929)（講義 p. 12）最簡單、最常用的兩種：

- **Doolittle's factorization**：$\ell_{ii}=1$。
- **Crout's factorization**：$u_{ii}=1$。

**特殊的拆法**（[▶ 1:06:31](https://youtu.be/VCdMLSRxzLA?t=3991)）：$U=L^T$。講義稱 **Cholesky's factorization**（課堂未說名稱）。不是任何矩陣都做得到：**只有**當 $A$ 是**實係數、對稱、positive definite** 時才可能（老師強調這是必要條件，only if）。

**Positive definite**（[▶ 1:07:02](https://youtu.be/VCdMLSRxzLA?t=4022)）：

$$
\mathbf x^TA\mathbf x>0\quad\forall\mathbf x\ne\mathbf 0 .
$$

【口頭】符號注意：$\mathbf x$ 是 $N\times1$ 矩陣，$\mathbf x^T$ 是 $1\times N$，所以 $\mathbf x^TA\mathbf x$ 是 $1\times1$，也就是一個實數（$\mathbf x$ 與 $A\mathbf x$ 的內積）。

### 7.4 高斯消去法就是 LU 分解

[▶ 1:08:40](https://youtu.be/VCdMLSRxzLA?t=4120)（講義 pp. 12–14）高斯消去法最後得到 upper triangular $U$；若把過程中的資訊存下來，其實就同時得到了 $L$。

> ⚠️ 逐字稿缺字：[▶ 1:08:40](https://youtu.be/VCdMLSRxzLA?t=4120)–[▶ 1:09:15](https://youtu.be/VCdMLSRxzLA?t=4155) 這段字幕重複了兩次相同開場（「結束這個 LU Decomposition 的介紹之前…」），應是錄影剪接重疊，內容不受影響。

**定理**（講義 p. 12）：若高斯消去法**不需要 row interchange**（沒做 pivoting）就能完成，則 $A=LU$。

**Step 1 寫成矩陣乘法**（[▶ 1:10:50](https://youtu.be/VCdMLSRxzLA?t=4250)）：令 $m_{i1}=a_{i1}/a_{11}$（第一步用的係數去掉負號），

$$
M^{\left(1\right)}=\begin{pmatrix}1&0&\cdots&0\\-m_{21}&1&\cdots&0\\ \vdots&&\ddots&\vdots\\-m_{N1}&0&\cdots&1\end{pmatrix},
\qquad M^{\left(1\right)}A\mathbf x=M^{\left(1\right)}\mathbf b\ \iff\ A^{\left(2\right)}\mathbf x=\mathbf b^{\left(2\right)} .
$$

$M^{\left(1\right)}$ 是對角線全 1、只有第一欄對角線下方非零的 lower triangular 矩陣。**Step 2** 同理，$m_{i2}=a_{i2}^{\left(2\right)}/a_{22}^{\left(2\right)}$ 放在 $M^{\left(2\right)}$ 第二欄對角線下方，$M^{\left(2\right)}A^{\left(2\right)}\mathbf x=M^{\left(2\right)}\mathbf b^{\left(2\right)}$，即 $A^{\left(3\right)}\mathbf x=\mathbf b^{\left(3\right)}$。

**做完 $N-1$ 步**（[▶ 1:12:56](https://youtu.be/VCdMLSRxzLA?t=4376)）：

$$
U=A^{\left(N\right)}=M^{\left(N-1\right)}M^{\left(N-2\right)}\cdots M^{\left(1\right)}A
\ \Longrightarrow\
A=\left(M^{\left(N-1\right)}\cdots M^{\left(1\right)}\right)^{-1}U=\left(M^{\left(1\right)}\right)^{-1}\left(M^{\left(2\right)}\right)^{-1}\cdots\left(M^{\left(N-1\right)}\right)^{-1}U .
$$

（乘積的反矩陣 = 各自反矩陣相乘、順序倒過來。）

**$M^{\left(k\right)}$ 的反矩陣**（[▶ 1:14:33](https://youtu.be/VCdMLSRxzLA?t=4473)）：把負號拿掉就好（相乘驗證等於單位矩陣）。而全部乘起來的結果「非常驚訝地」就是把每一步的係數依序放進各欄：

$$
L=\left(M^{\left(1\right)}\right)^{-1}\cdots\left(M^{\left(N-1\right)}\right)^{-1}=
\begin{pmatrix}
1&0&0&\cdots&0\\
m_{21}&1&0&\cdots&0\\
m_{31}&m_{32}&1&\cdots&0\\
\vdots&\vdots&&\ddots&\vdots\\
m_{N1}&m_{N2}&m_{N3}&\cdots&1
\end{pmatrix},
\qquad A=LU .
$$

所以收集高斯消去法過程中用到的所有 $m_{ij}$，就得到 $L$（而且是 Doolittle 形式，對角線為 1）。

### 7.5 高斯消去法 vs LU：什麼時候該存 LU

[▶ 1:16:35](https://youtu.be/VCdMLSRxzLA?t=4595) 兩者計算量相當，沒有誰比較快；高斯消去法最後也得到 LU。重點是**有沒有必要把 L、U 存起來下次再用**。

【口頭】工程上常有動力系統（dynamical system）：$A$ 代表系統特性，系統不變它就不變；$\mathbf b$ 是外力、擾動，隨時間變；$\mathbf x$ 是系統的反應（講義 p. 9：most often $A\mathbf x\left(t\right)=\mathbf b\left(t\right)$ but $A\ne A\left(t\right)$）。要對很多不同的 $\mathbf b$ 求 $\mathbf x$，用的都是同一個 $A$：**LU 拆一次存起來**，之後每個 $\mathbf b$ 只做 forward + backward substitution，節省很多功夫。

---

## 8. 迭代法的一般架構

[▶ 1:18:37](https://youtu.be/VCdMLSRxzLA?t=4717)（講義 p. 15）直接法雖然直接求出答案，但工程上矩陣常常非常龐大：

1. 計算量太大，算到「天長地久」都算不完；
2. 記憶體不夠，連矩陣都開不出來，求解過程還要額外記憶體存中間變數。

這時退而求其次用**迭代法**（講義：good for large, sparse matrices）。

### 8.1 Residual 與停止準則

[▶ 1:20:11](https://youtu.be/VCdMLSRxzLA?t=4811)

1. 猜一個解 $\mathbf x^{\left(k\right)}$；
2. 算 **residual**（誤差向量）$\mathbf r^{\left(k\right)}\equiv\mathbf b-A\mathbf x^{\left(k\right)}$；
3. $\mathbf r^{\left(k\right)}$ 太大 ⇒ 依方法的修正邏輯產生新的猜測 $\mathbf x^{\left(k+1\right)}$。

**停止準則**（[▶ 1:22:14](https://youtu.be/VCdMLSRxzLA?t=4934)，講義 p. 15）：

1. $\left\|\mathbf r^{\left(k\right)}\right\|<\varepsilon$（絕對誤差；norm 可選 $L_2$——長度小於容忍度，或 $L_\infty$——絕對值最大的分量小於容忍度）；
2. $\left\|\mathbf x^{\left(k+1\right)}-\mathbf x^{\left(k\right)}\right\|/\left\|\mathbf x^{\left(k\right)}\right\|<\varepsilon$（連續兩次的相對差異小，再迭代也是同一個向量）；
3. $\left\|\mathbf r^{\left(k\right)}\right\|/\left\|\mathbf b\right\|<\varepsilon$（相對誤差）。

**最好的情況**：$\left\|\mathbf r^{\left(k\right)}\right\|_\infty\to0$——最大分量都趨近 0，代表每道方程式的誤差都趨近 0。

### 8.2 x⁽ᵏ⁺¹⁾ = T x⁽ᵏ⁾ + c 與收斂定理

[▶ 1:24:16](https://youtu.be/VCdMLSRxzLA?t=5056)（講義 pp. 15–16）每個迭代法通常都能整理成

$$
\mathbf x^{\left(k+1\right)}=T\mathbf x^{\left(k\right)}+\mathbf c .
$$

不同方法提供不同的 $T$ 和 $\mathbf c$。收斂時，極限滿足 $\mathbf x=T\mathbf x+\mathbf c$；方法必須保證這個方程式的解**就是** $A\mathbf x=\mathbf b$ 的解，所以 $T$、$\mathbf c$ 和 $A$、$\mathbf b$ 一定有密切關係。

**定理**（[▶ 1:26:22](https://youtu.be/VCdMLSRxzLA?t=5182)，講義 p. 16）：對任意 $\mathbf x^{\left(0\right)}\in\mathbb R^N$，由 $\mathbf x^{\left(k+1\right)}=T\mathbf x^{\left(k\right)}+\mathbf c$（$\mathbf c\ne\mathbf 0$）產生的數列收斂到 $\mathbf x=T\mathbf x+\mathbf c$ 的唯一解，**若且唯若**

$$
\rho\left(T\right)<1,
$$

且

$$
\left\|\mathbf x^{\left(k\right)}-\mathbf x\right\|\approx\rho\left(T\right)^k\left\|\mathbf x^{\left(0\right)}-\mathbf x\right\| .
$$

**Spectral radius** $\rho\left(T\right)$：$T$ 所有 eigenvalue 中**絕對值最大**的那個，$\max\left|\lambda\right|$。

### 8.3 收斂定理的證明

[▶ 1:28:26](https://youtu.be/VCdMLSRxzLA?t=5306)（講義 pp. 16–17）老師說是「簡單的、不是非常嚴謹的」證明。

**工具：矩陣幾何級數**（[▶ 1:28:57](https://youtu.be/VCdMLSRxzLA?t=5337)）。大一微積分：$\left|\rho\right|<1$ 時

$$
\frac{1}{1-\rho}=1+\rho+\rho^2+\rho^3+\cdots
$$

（收斂半徑 1）。實數是 $1\times1$ 矩陣，推廣到 $N\times N$：1 換成 $I$，倒數換成反矩陣：

$$
\left(I-T\right)^{-1}=I+T+T^2+T^3+\cdots,\quad\text{收斂若 }\rho\left(T\right)<1 .
$$

線性代數可以嚴格證明，這裡不證。

**Step 1：$\mathbf x^{\left(k\right)}$ 收斂到哪裡**（[▶ 1:30:29](https://youtu.be/VCdMLSRxzLA?t=5429)）。一直代回去：

$$
\mathbf x^{\left(k\right)}=T\mathbf x^{\left(k-1\right)}+\mathbf c
=T^2\mathbf x^{\left(k-2\right)}+T\mathbf c+\mathbf c
=T^3\mathbf x^{\left(k-3\right)}+T^2\mathbf c+T\mathbf c+\mathbf c=\cdots
=T^k\mathbf x^{\left(0\right)}+\sum_{m=0}^{k-1}T^m\mathbf c .
$$

- 第一項：$\left\|T^k\mathbf x^{\left(0\right)}\right\|\le\left\|T^k\right\|\left\|\mathbf x^{\left(0\right)}\right\|\to0$，因為 $\rho\left(T\right)<1$ 時 $T^k\to$ 零矩陣。
  - 說明（[▶ 1:33:35](https://youtu.be/VCdMLSRxzLA?t=5615)）：回想工程數學的**對角化**。在以 eigenvector 為座標軸的座標系裡，$T$ 是對角矩陣，對角線是 eigenvalue；$T^k$ 就是每個 eigenvalue 取 $k$ 次方。大小都小於 1 ⇒ 都趨近 0 ⇒ 零矩陣；零矩陣在任何座標系下都還是零矩陣。
- 第二項：$\sum_{m=0}^{\infty}T^m\mathbf c=\left(I-T\right)^{-1}\mathbf c$。

所以 $\mathbf x^{\left(k\right)}\to\left(I-T\right)^{-1}\mathbf c\equiv\mathbf x$，即 $\left(I-T\right)\mathbf x=\mathbf c$，$\mathbf x=T\mathbf x+\mathbf c$。

**Step 2：收斂速度**（[▶ 1:36:38](https://youtu.be/VCdMLSRxzLA?t=5798)，講義 p. 17）。定義誤差向量 $\mathbf e^{\left(k\right)}\equiv\mathbf x^{\left(k\right)}-\mathbf x$：

$$
\mathbf e^{\left(k+1\right)}=\left(T\mathbf x^{\left(k\right)}+\mathbf c\right)-\left(T\mathbf x+\mathbf c\right)=T\mathbf e^{\left(k\right)}
\ \Longrightarrow\
\mathbf e^{\left(k\right)}=T^k\mathbf e^{\left(0\right)},\quad
\left\|\mathbf e^{\left(k\right)}\right\|\le\left\|T^k\right\|\left\|\mathbf e^{\left(0\right)}\right\| .
$$

再用對角化的想像（[▶ 1:38:41](https://youtu.be/VCdMLSRxzLA?t=5921)）：$k$ 很大但還不到無窮大時，$N$ 個趨近 0 的 $\lambda_i^k$ 中，**絕對值最大的 eigenvalue 主導**，其他可忽略，所以 $\left\|T^k\right\|\approx\rho\left(T\right)^k$：

$$
\left\|\mathbf e^{\left(k\right)}\right\|\lesssim\rho\left(T\right)^k\left\|\mathbf e^{\left(0\right)}\right\| .
$$

【講義補充】講義 p. 17 的 Error Analysis：要讓誤差降一個 order（$\left\|\mathbf e^{\left(k\right)}\right\|/\left\|\mathbf e^{\left(0\right)}\right\|=1/10$），需要 $k\ge-1/\log_{10}\rho\left(T\right)$ 次迭代；$\rho$ 越小收斂越快，但對給定問題和方法無法事先知道。本集沒講。

---

## 9. Jacobi Iteration Method

[▶ 1:39:42](https://youtu.be/VCdMLSRxzLA?t=5982)（講義 p. 18）

把第 $i$ 道方程式的 $a_{ii}x_i$ 留在左邊，其他移到右邊、除以 $a_{ii}$（若 $a_{ii}=0$ 就換一道方程式，類似 pivoting）：

$$
x_i=\frac{1}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j-\sum_{j=i+1}^{N}a_{ij}x_j\right),\quad i=1,\dots,N .
$$

**矩陣形式**（[▶ 1:40:46](https://youtu.be/VCdMLSRxzLA?t=6046)）：把 $A$ 拆成

$$
A=D+L+U,
$$

$D$ 是對角線部分；$L$ 是**不含對角線**的左下部分；$U$ 是**不含對角線**的右上部分（元素都直接從 $A$ 複製）。注意這裡的 $L$、$U$ 和 LU 分解的不同。對角矩陣的反矩陣就是對角線取倒數，所以 $1/a_{ii}$ 對應 $D^{-1}$；$\sum_{j<i}$ 用左下 ⇒ $L\mathbf x$；$\sum_{j>i}$ 用右上 ⇒ $U\mathbf x$：

$$
\mathbf x=D^{-1}\left(\mathbf b-L\mathbf x-U\mathbf x\right)=\underbrace{D^{-1}\mathbf b}_{\mathbf c}\ \underbrace{-D^{-1}\left(L+U\right)}_{T}\mathbf x .
$$

$A\mathbf x=\mathbf b$ 和 $\mathbf x=\mathbf c+T\mathbf x$ 是**同一組方程式**的兩種寫法，解相同。

**Jacobi 迭代**（[▶ 1:44:25](https://youtu.be/VCdMLSRxzLA?t=6265)）：

$$
x_i^{\left(k+1\right)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j^{\left(k\right)}-\sum_{j=i+1}^{N}a_{ij}x_j^{\left(k\right)}\right),\quad i=1,\dots,N,
$$
$$
T_{\text{Jacobi}}=-D^{-1}\left(L+U\right),\qquad\mathbf c_{\text{Jacobi}}=D^{-1}\mathbf b .
$$

【口頭】寫程式時**不會**真的建構這些矩陣，矩陣寫法只是幫助了解精神。程式就是用上一次的 $\mathbf x^{\left(k\right)}$ 代入右邊，迴圈 $i=1..N$ 更新全部分量。

**收斂是 case by case**（[▶ 1:46:29](https://youtu.be/VCdMLSRxzLA?t=6389)）：不同的 $A$ ⇒ 不同的 $D,L,U$ ⇒ 不同的 $T$ ⇒ 不同的 $\rho$。同一支程式，有些矩陣會收斂、有些不會。

---

## 10. Gauss-Seidel Iteration Method

### 10.1 用最新的分量

[▶ 1:47:33](https://youtu.be/VCdMLSRxzLA?t=6453)（講義 p. 19）Jacobi 更新第 $i$ 個分量時，右邊全用舊向量。但例如 $i=3$ 時，$x_1,x_2$ **已經更新過了**，而且期待它們比舊的準——何不直接用新的？

$$
x_i^{\left(k+1\right)}=\frac{1}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j^{\left(k+1\right)}-\sum_{j=i+1}^{N}a_{ij}x_j^{\left(k\right)}\right).
$$

**矩陣形式**（[▶ 1:50:38](https://youtu.be/VCdMLSRxzLA?t=6638)）：和 Jacobi 唯一的差別是 $L$ 乘新向量：

$$
\mathbf x^{\left(k+1\right)}=D^{-1}\left(\mathbf b-L\mathbf x^{\left(k+1\right)}-U\mathbf x^{\left(k\right)}\right).
$$

兩邊乘 $D$、把 $L\mathbf x^{\left(k+1\right)}$ 移到左邊：

$$
\left(D+L\right)\mathbf x^{\left(k+1\right)}=\mathbf b-U\mathbf x^{\left(k\right)}
\ \Longrightarrow\
\mathbf x^{\left(k+1\right)}=\left(D+L\right)^{-1}\mathbf b-\left(D+L\right)^{-1}U\mathbf x^{\left(k\right)},
$$
$$
T_{\text{GS}}=-\left(D+L\right)^{-1}U,\qquad\mathbf c_{\text{GS}}=\left(D+L\right)^{-1}\mathbf b .
$$

收斂一樣 case by case。

【口頭】[▶ 1:53:22](https://youtu.be/VCdMLSRxzLA?t=6802) 要不要先建構 $T$、算出 spectral radius 確認小於 1 才用？**不需要**：那花的功夫已經比直接解還多。直接套上去，會收斂就是會收斂，用了就知道。

### 10.2 Strictly diagonally dominant 收斂定理

[▶ 1:53:53](https://youtu.be/VCdMLSRxzLA?t=6833)（講義 p. 19）

**定理**：若 $A$ 是 **strictly diagonally dominant**，則對任意 $\mathbf x^{\left(0\right)}$，Jacobi 和 Gauss-Seidel 都收斂到 $A\mathbf x=\mathbf b$ 的唯一解。

老師的說法：對角線元素的大小「明顯遠大於」非對角線元素。

> 以下**不是逐字稿內容**，是依常用定義補充的（講義與課堂都只用文字描述，未寫出式子）：strictly diagonally dominant 的標準定義是每一列 $\left|a_{ii}\right|>\sum_{j\ne i}\left|a_{ij}\right|$。

【口頭】[▶ 1:54:54](https://youtu.be/VCdMLSRxzLA?t=6894) 慶幸的是，工程問題的 $A$ 大部分都是 strictly diagonally dominant。$A$ 是動力系統的特徵矩陣，$N$ 個自由度：$a_{ii}$ 是第 $i$ 個自由度**對自己**的影響，$a_{ij}$ 是第 $i$、$j$ 個自由度之間的交互作用；通常自己對自己的影響遠大於彼此的交互作用，所以大多可以期待 Jacobi、Gauss-Seidel 收斂。

### 10.3 另一個角度：每次滿足一道方程式

[▶ 1:55:55](https://youtu.be/VCdMLSRxzLA?t=6955)（講義 pp. 20–21）

定義**第 $k$ 次迭代中、正要更新第 $i$ 個分量但還沒更新時**的向量：

$$
\mathbf x^{\left(k,i\right)}\equiv\left(x_1^{\left(k\right)},\dots,x_{i-1}^{\left(k\right)},\ x_i^{\left(k-1\right)},x_{i+1}^{\left(k-1\right)},\dots,x_N^{\left(k-1\right)}\right)^T
$$

（前 $i-1$ 個已更新，從第 $i$ 個起還是舊的）。它的 residual $\mathbf r^{\left(k,i\right)}=\mathbf b-A\mathbf x^{\left(k,i\right)}$ 的第 $m$ 分量，把 $j=i$ 那項單獨拿出來：

$$
r_m^{\left(k,i\right)}=b_m-\sum_{j=1}^{i-1}a_{mj}x_j^{\left(k\right)}-\sum_{j=i+1}^{N}a_{mj}x_j^{\left(k-1\right)}-a_{mi}x_i^{\left(k-1\right)} .
$$

**取 $m=i$**（[▶ 1:59:30](https://youtu.be/VCdMLSRxzLA?t=7170)），移項、除以 $a_{ii}$：

$$
\underbrace{\frac{1}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j^{\left(k\right)}-\sum_{j=i+1}^{N}a_{ij}x_j^{\left(k-1\right)}\right)}_{\text{Gauss-Seidel 的新 }x_i^{\left(k\right)}}=x_i^{\left(k-1\right)}+\frac{r_i^{\left(k,i\right)}}{a_{ii}} .
$$

所以 Gauss-Seidel 等於：

$$
\boxed{\ x_i^{\left(k\right)}=x_i^{\left(k-1\right)}+\frac{r_i^{\left(k,i\right)}}{a_{ii}}\ }
$$

**舊分量 + 第 $i$ 道方程式的誤差 / $a_{ii}$** 就是修正量。

**為什麼這樣修正**（[▶ 2:01:36](https://youtu.be/VCdMLSRxzLA?t=7296)）：更新第 $i$ 分量**之後**，residual 的第 $i$ 分量

$$
r_i^{\left(k,i+1\right)}=\underbrace{\left(b_i-\sum_{j<i}a_{ij}x_j^{\left(k\right)}-\sum_{j>i}a_{ij}x_j^{\left(k-1\right)}\right)}_{=a_{ii}x_i^{\left(k\right)}}-a_{ii}x_i^{\left(k\right)}=0 .
$$

**Gauss-Seidel 在滿足第 $i$ 道方程式的條件下更新第 $i$ 個分量。** 它像在**掃描**：先滿足第 1 道更新 $x_1$，再滿足第 2 道更新 $x_2$……到第 $N$ 道，再回到第 1 道。每次只滿足一道，輪流不斷迭代，期待收斂到同時滿足所有方程式的答案。

---

## 11. Relaxation Method

[▶ 2:04:41](https://youtu.be/VCdMLSRxzLA?t=7481)（講義 pp. 21–22）迭代會不會收斂是 problem-dependent。以 Gauss-Seidel 的 $x_i^{\left(k\right)}=x_i^{\left(k-1\right)}+r_i^{\left(k,i\right)}/a_{ii}$ 為例：

- **發散**：會不會方向對、但每次修正太多？→ 打個折（八折、七折甚至一兩折）。
- **收斂但太慢**：收斂證明方向是對的，可能修正太少？→ 放大（1.2、1.3、2、3 倍）。

在修正量前乘一個正的倍數 $\omega$（正值不改變方向）：

$$
x_i^{\left(k\right)}=x_i^{\left(k-1\right)}+\omega\frac{r_i^{\left(k,i\right)}}{a_{ii}} .
$$

| $\omega$ | 名稱 | 何時用 |
|---|---|---|
| $0<\omega<1$ | under-relaxation | 原本發散 |
| $\omega>1$ | over-relaxation | 原本收斂太慢 |
| $\omega=1$ | Gauss-Seidel | — |

**矩陣形式**（[▶ 2:07:13](https://youtu.be/VCdMLSRxzLA?t=7633)，講義 p. 22）：代入 $r_i^{\left(k,i\right)}$，兩個 $x_i^{\left(k-1\right)}$ 項合併（$x_i^{\left(k-1\right)}-\omega\,a_{ii}x_i^{\left(k-1\right)}/a_{ii}$）：

$$
x_i^{\left(k\right)}=\left(1-\omega\right)x_i^{\left(k-1\right)}+\frac{\omega}{a_{ii}}\left(b_i-\sum_{j=1}^{i-1}a_{ij}x_j^{\left(k\right)}-\sum_{j=i+1}^{N}a_{ij}x_j^{\left(k-1\right)}\right),
$$
$$
\mathbf x^{\left(k\right)}=\left(1-\omega\right)\mathbf x^{\left(k-1\right)}+\omega D^{-1}\left\{\mathbf b-L\mathbf x^{\left(k\right)}-U\mathbf x^{\left(k-1\right)}\right\}.
$$

乘 $D$、把 $\mathbf x^{\left(k\right)}$ 項併到左邊：

$$
\left(D+\omega L\right)\mathbf x^{\left(k\right)}=\left\{\left(1-\omega\right)D-\omega U\right\}\mathbf x^{\left(k-1\right)}+\omega\mathbf b,
$$
$$
T_{\text{relax}}=\left(D+\omega L\right)^{-1}\left\{\left(1-\omega\right)D-\omega U\right\},\qquad
\mathbf c_{\text{relax}}=\omega\left(D+\omega L\right)^{-1}\mathbf b .
$$

$\omega$ 不同 ⇒ $T$ 不同 ⇒ spectral radius 不同 ⇒ 收斂速度不同。（$\omega=1$ 時回到 $T_{\text{GS}}$。）

---

## 12. 把 Ax=b 變成最小值問題

[▶ 2:11:52](https://youtu.be/VCdMLSRxzLA?t=7912)（講義 p. 22）Conjugate Gradient 是非常 popular 的方法，但要求 **$A$ 對稱且 positive definite**（因此所有 eigenvalue 都是正實數）。

定義 $\phi:\mathbb R^N\to\mathbb R$：

$$
\phi\left(\mathbf x\right)\equiv\frac12\mathbf x^TA\mathbf x-\mathbf x^T\mathbf b .
$$

（$\mathbf x^T\mathbf b$ 是 $1\times N$ 乘 $N\times1$，是純量，即兩向量內積。）

**宣稱**：$A\mathbf x=\mathbf b$ 的解使 $\phi$ 有最小值。

**證明**（[▶ 2:14:55](https://youtu.be/VCdMLSRxzLA?t=8095)）：寫成 summation：

$$
\phi\left(\mathbf x\right)=\frac12\sum_{i=1}^N\sum_{j=1}^Nx_ia_{ij}x_j-\sum_{j=1}^Nb_jx_j .
$$

$\phi$ 是 $N$ 個變數的函數，對每個 $x_k$ 偏微、令為 0。$a_{ij}$、$b_j$ 與 $\mathbf x$ 無關；各分量是獨立變數，所以 $\partial x_i/\partial x_k=\delta_{ik}$：

$$
0=\frac{\partial\phi}{\partial x_k}=\frac12\sum_{i}\sum_{j}\left(\delta_{ik}a_{ij}x_j+x_ia_{ij}\delta_{jk}\right)-\sum_jb_j\delta_{jk}
=\frac12\left(\sum_{j=1}^Na_{kj}x_j+\sum_{i=1}^Nx_ia_{ik}\right)-b_k .
$$

（每個 $\delta$ 只留下一項。）$\sum_ja_{kj}x_j$ 是 $A\mathbf x$ 的第 $k$ 分量；$A$ **對稱**，$a_{ik}=a_{ki}$，所以 $\sum_ix_ia_{ik}$ 也是 $A\mathbf x$ 的第 $k$ 分量。兩者相加除以 2 就是一個：

$$
\nabla\phi=A\mathbf x-\mathbf b=\mathbf 0 .
$$

**為什麼是最小值不是最大值**（[▶ 2:20:01](https://youtu.be/VCdMLSRxzLA?t=8401)）：$\phi$ 是廣義的 $N$ 元二次多項式；$A$ positive definite，代任何非零 $\mathbf x$ 進 $\mathbf x^TA\mathbf x$ 都是正的，相當於「二次項係數為正」，像開口朝上的拋物線，gradient 為 0 處是最小值。

---

## 13. Gradient Iteration Method

[▶ 2:21:03](https://youtu.be/VCdMLSRxzLA?t=8463)（講義 pp. 23–24）

> 記號注意：從這裡開始**下標** $k$ 代表第 $k$ 次迭代，$\mathbf x_k$ 是第 $k$ 次的向量，**不是**第 $k$ 個分量。

**一維最小化**：目前在 $\mathbf x_k$，先選一個方向 $\mathbf p_k\in\mathbb R^N$，沿著它走 $\alpha$ 倍：

$$
\mathbf x_{k+1}=\mathbf x_k+\alpha\mathbf p_k,\qquad\alpha\text{ 取使 }\phi\left(\mathbf x_k+\alpha\mathbf p_k\right)\text{ 最小}.
$$

代入展開（[▶ 2:23:04](https://youtu.be/VCdMLSRxzLA?t=8584)）：$\frac12\left(\mathbf x_k+\alpha\mathbf p_k\right)^TA\left(\mathbf x_k+\alpha\mathbf p_k\right)$ 有四項，其中 $\mathbf x_k^TA\alpha\mathbf p_k$ 與 $\alpha\mathbf p_k^TA\mathbf x_k$ **因 $A$ 對稱而相等**，合併後和 $\frac12$ 約掉：

$$
\phi\left(\mathbf x_{k+1}\right)=\left(\frac12\mathbf x_k^TA\mathbf x_k-\mathbf x_k^T\mathbf b\right)+\alpha\,\mathbf p_k^T\left(A\mathbf x_k-\mathbf b\right)+\frac12\alpha^2\,\mathbf p_k^TA\mathbf p_k .
$$

這是 $\alpha$ 的一元二次多項式。對 $\alpha$ 微分令為 0，並用 $\mathbf r_k=\mathbf b-A\mathbf x_k$：

$$
0=-\mathbf p_k^T\mathbf r_k+\alpha\,\mathbf p_k^TA\mathbf p_k
\ \Longrightarrow\
\boxed{\ \alpha=\frac{\mathbf p_k^T\mathbf r_k}{\mathbf p_k^TA\mathbf p_k}\ }
$$

**幾何意義**（[▶ 2:26:42](https://youtu.be/VCdMLSRxzLA?t=8802)，講義 p. 23）：這等於 $\mathbf p_k^T\nabla\phi\left(\mathbf x_{k+1}\right)=0$——$\phi$ 在 $\mathbf p_k$ 方向的方向導數在新位置為 0，即沿 $\mathbf p_k$ 有最小值。驗證：

$$
\mathbf p_k^T\left(A\mathbf x_{k+1}-\mathbf b\right)=\mathbf p_k^T\left(A\mathbf x_k-\mathbf b\right)+\alpha\,\mathbf p_k^TA\mathbf p_k=-\mathbf p_k^T\mathbf r_k+\mathbf p_k^T\mathbf r_k=0 .
$$

【口頭】[▶ 2:29:14](https://youtu.be/VCdMLSRxzLA?t=9014) 特別提醒：$\alpha$ 的分子、分母**各自是兩個向量的內積**，要先算成實數才能相除。**不能**看到上下都有 $\mathbf p_k$ 就約掉變成 $\mathbf r_k/A\mathbf p_k$——兩個向量不能相除；向量和矩陣不能隨便約分。

**方向怎麼選**（[▶ 2:30:49](https://youtu.be/VCdMLSRxzLA?t=9049)）：這就是名稱裡 gradient 的由來。沿 $\nabla\phi$ 方向 $\phi$ 增加最快，沿 $-\nabla\phi$ 減少最快；要找最小值，就選 $-\nabla\phi$：

$$
\mathbf p_k=-\nabla\phi\left(\mathbf x_k\right)=\mathbf b-A\mathbf x_k=\mathbf r_k,\qquad
\alpha_k=\frac{\mathbf r_k^T\mathbf r_k}{\mathbf r_k^TA\mathbf r_k},\qquad
\mathbf x_{k+1}=\mathbf x_k+\alpha_k\mathbf r_k .
$$

第一次也一樣：$\mathbf p_0=\mathbf r_0$。

**收斂定理**（[▶ 2:33:26](https://youtu.be/VCdMLSRxzLA?t=9206)，講義 p. 24）：對任意 $\mathbf x_0$，數列收斂到 $\mathbf x^*=A^{-1}\mathbf b$，且

$$
\left\|\mathbf x_k-\mathbf x^*\right\|_A\le\left(\frac{\kappa_2\left(A\right)-1}{\kappa_2\left(A\right)+1}\right)^k\left\|\mathbf x_0-\mathbf x^*\right\|_A,
\qquad\kappa_2\left(A\right)=\frac{\lambda_{\max}}{\lambda_{\min}}>1 .
$$

- **A-norm**（[▶ 2:35:29](https://youtu.be/VCdMLSRxzLA?t=9329)）：$\left\|\mathbf x\right\|_A\equiv\sqrt{\mathbf x^TA\mathbf x}$；$A$ positive definite 保證根號裡是正數。
- $\kappa_2>1$ ⇒ 括號小於 1 ⇒ $k\to\infty$ 時誤差 $\to0$。
- 畫 $\left(\kappa-1\right)/\left(\kappa+1\right)$ 對 $\kappa$ 的圖：$\kappa=1$ 時為 0（沒有誤差），$\kappa$ 越大越接近 1 但永遠小於 1。**$\kappa_2$ 越小收斂越快**；收斂快慢 case by case，取決於題目的 $A$。

---

## 14. Conjugate Direction Method

[▶ 2:37:00](https://youtu.be/VCdMLSRxzLA?t=9420)（講義 pp. 25–26）

Gradient iteration 一路代回去：

$$
\mathbf x_k=\mathbf x_{k-1}+\alpha_{k-1}\mathbf p_{k-1}=\cdots=\mathbf x_0+\sum_{j=0}^{k-1}\alpha_j\mathbf p_j,
$$

每次只強制 $\partial\phi/\partial\alpha_j=0$ 對**一個** $j$ 成立。它的修正方向「有點隨緣」：到了哪裡就看那裡的 $-\nabla\phi$。

【口頭】[▶ 2:38:32](https://youtu.be/VCdMLSRxzLA?t=9512) 像下山：每到岔路就選最陡的那條。但局部最陡不一定是最快到山底的路。Gradient 法第二次修正時只管第二個方向有最小值，**不管**第一個方向是否還保持最小——搜尋過的方向可能又重新搜尋，繞來繞去，多走很多冤枉路。Conjugate direction 的想法：**修正方向要參考過去修正過的方向**。

**兩步的情形**（[▶ 2:42:06](https://youtu.be/VCdMLSRxzLA?t=9726)，講義 p. 25）：

- $k=0$：選 $\alpha_0$ 使 $\mathbf p_0^T\nabla\phi\left(\mathbf x_1\right)=0$。
- $k=1$：選 $\alpha_1$ 使 $\mathbf p_1^T\nabla\phi\left(\mathbf x_2\right)=0$，**而且希望同時保持** $\mathbf p_0^T\nabla\phi\left(\mathbf x_2\right)=0$。

Gradient 法對 $\alpha_1$ 有約束，對 $\mathbf p_1$ 只有建議沒有約束；現在要對 $\mathbf p_1$ 加約束。計算（[▶ 2:45:10](https://youtu.be/VCdMLSRxzLA?t=9910)）：

$$
\mathbf p_0^T\nabla\phi\left(\mathbf x_2\right)=\mathbf p_0^T\left(A\left(\mathbf x_1+\alpha_1\mathbf p_1\right)-\mathbf b\right)
=\underbrace{\mathbf p_0^T\nabla\phi\left(\mathbf x_1\right)}_{=0}+\alpha_1\,\mathbf p_0^TA\mathbf p_1
=\alpha_1\left(\mathbf p_0^TA\mathbf p_1\right).
$$

若 $\mathbf p_0,\mathbf p_1$ 獨立選擇，這一般不為 0。要它為 0，就要求

$$
\mathbf p_0^TA\mathbf p_1=0,
$$

稱 $\mathbf p_0$、$\mathbf p_1$ **A-正交**（A-orthogonal）。【口頭】若 $A=I$，就是一般內積為 0 的正交；現在多了 positive definite 的 $A$。

**推廣**（[▶ 2:48:48](https://youtu.be/VCdMLSRxzLA?t=10128)，講義 p. 26）：$\mathbf p_2$ 要和 $\mathbf p_0$、$\mathbf p_1$ 都 A-正交……第 $k$ 個方向和前面每一個都 A-正交：

$$
\mathbf p_i^TA\mathbf p_j=0\quad\left(i\ne j\right).
$$

兩兩 A-正交 ⇒ 線性獨立。迭代 $N$ 次：

$$
\mathbf x_N=\mathbf x_0+\sum_{k=0}^{N-1}\alpha_k\mathbf p_k .
$$

**$N$ 次內必得真解**（[▶ 2:50:23](https://youtu.be/VCdMLSRxzLA?t=10223)）：$\left\{\mathbf p_k\right\}_{k=0}^{N-1}$ 是 $\mathbb R^N$ 的一組基底（座標軸），以 $\mathbf x_0$ 為原點，$\alpha_k$ 是 $\mathbf x_N$ 在各軸上的座標。$\mathbf x_N$ 讓 $\phi$ 在這 $N$ 個方向都有最小值，即 $\phi$ 對 $N$ 個座標 $\alpha$ 的偏微都為 0，也就是 $\nabla\phi=\mathbf 0$——這正是真正的答案。

---

## 15. Conjugate Gradient Method

### 15.1 用 Gram-Schmidt 式的公式造 A-正交方向

[▶ 2:52:27](https://youtu.be/VCdMLSRxzLA?t=10347)（講義 p. 27）問題：手上有 $\mathbf p_0,\dots,\mathbf p_{k-1}$，怎麼選 $\mathbf p_k$ 和它們都 A-正交？CG 的做法：

- 起點：$\mathbf p_0$ 沒有限制，參考 gradient 法，選 $\mathbf p_0=\mathbf r_0=\mathbf b-A\mathbf x_0$。
- 迭代：把 residual $\mathbf r_k$ 扣掉它在各 $\mathbf p_j$ 方向的「分量」，剩下的當新方向：
$$
\mathbf p_k=\mathbf r_k-\sum_{j=0}^{k-1}\left(\frac{\mathbf r_k^TA\mathbf p_j}{\mathbf p_j^TA\mathbf p_j}\right)\mathbf p_j .
$$
（括號是純量。）

> 以下**不是逐字稿內容**，是依公式形式的推論：這就是以 $A$-內積 $\left\langle\mathbf u,\mathbf v\right\rangle_A=\mathbf u^TA\mathbf v$ 做的 Gram-Schmidt 正交化。

**證明**（[▶ 2:54:30](https://youtu.be/VCdMLSRxzLA?t=10470)）：設 $\mathbf p_0,\dots,\mathbf p_{k-1}$ 已兩兩 A-正交，對 $i\le k-1$：

$$
\mathbf p_i^TA\mathbf p_k=\mathbf p_i^TA\mathbf r_k-\sum_{j=0}^{k-1}\left(\frac{\mathbf r_k^TA\mathbf p_j}{\mathbf p_j^TA\mathbf p_j}\right)\mathbf p_i^TA\mathbf p_j .
$$

$\mathbf p_i^TA\mathbf p_j=0$ 除了 $j=i$，summation 只剩一項，分母和 $\mathbf p_i^TA\mathbf p_i$ 約掉：

$$
\mathbf p_i^TA\mathbf p_k=\mathbf p_i^TA\mathbf r_k-\mathbf r_k^TA\mathbf p_i=\mathbf p_i^TA\mathbf r_k-\left(\mathbf p_i^TA^T\mathbf r_k\right)^T .
$$

（把 transpose 提出來，順序對調。）$1\times1$ 矩陣轉置還是自己，且 $A$ 對稱 $A^T=A$，兩項相同，相減為 0。∎

**演算法（初版）**（[▶ 2:58:06](https://youtu.be/VCdMLSRxzLA?t=10686)，講義 p. 27）：

1. 猜 $\mathbf x_0$，$\mathbf p_0=\mathbf r_0=\mathbf b-A\mathbf x_0$。
2. $\alpha_k=\dfrac{\mathbf r_k^T\mathbf p_k}{\mathbf p_k^TA\mathbf p_k}$，$\mathbf x_{k+1}=\mathbf x_k+\alpha_k\mathbf p_k$。
3. $\mathbf r_k=\mathbf b-A\mathbf x_k$，$\mathbf p_k=\mathbf r_k-\sum_{j=0}^{k-1}\left(\dfrac{\mathbf r_k^TA\mathbf p_j}{\mathbf p_j^TA\mathbf p_j}\right)\mathbf p_j$。

### 15.2 收斂定理

[▶ 2:59:10](https://youtu.be/VCdMLSRxzLA?t=10750)（講義 p. 27）

- Conjugate direction 演算法**最多 $N$ 次**迭代，$\mathbf x_N=\mathbf x^*$。
- 誤差估計：
$$
\left\|\mathbf x_k-\mathbf x^*\right\|_A\le\frac{2c^k}{1+c^{2k}}\left\|\mathbf x_0-\mathbf x^*\right\|_A,\qquad
c=\frac{\sqrt{\kappa_2\left(A\right)}-1}{\sqrt{\kappa_2\left(A\right)}+1},\quad\kappa_2\left(A\right)=\frac{\lambda_{\max}}{\lambda_{\min}} .
$$

$c$ 介於 0 到 1，越小收斂越快。

（$c$ 的根號已轉圖核對講義 p. 27 原頁；課堂只說「$c$ 跟 condition number 有關，介於 0 到 1」。）

### 15.3 四個性質與化簡後的演算法

[▶ 2:59:40](https://youtu.be/VCdMLSRxzLA?t=10780)（講義 p. 28）寫程式還不是用上面三步。數學家發現這樣產生的 $\mathbf r_k$、$\mathbf p_k$ 有特別的性質：

1. $\mathbf r_k^T\mathbf p_j=0$，$0\le j\le k-1$；
2. $\mathbf r_k^T\mathbf r_k=\mathbf r_k^T\mathbf p_k$；
3. $\mathbf r_k^T\mathbf r_j=0$，$0\le j\le k-1$（residual 兩兩正交）；
4. $\mathbf p_k=\mathbf 0\iff\mathbf r_k=\mathbf 0$。

第 4 點的意義（[▶ 3:00:40](https://youtu.be/VCdMLSRxzLA?t=10840)）：迭代中若算出 $\mathbf p_k=\mathbf 0$，好像迭代不下去？沒關係，那一定是 $\mathbf r_k=\mathbf 0$，所有方程式誤差都是 0，$\mathbf x_k$ 已是真解。

【口頭】這些性質用**數學歸納法**就能證明，留作作業。

**化簡 $\alpha_k$**：由性質 2，分子 $\mathbf r_k^T\mathbf p_k$ 換成 $\mathbf r_k^T\mathbf r_k$。

**化簡 $\mathbf p_k$**（[▶ 3:02:44](https://youtu.be/VCdMLSRxzLA?t=10964)）：原公式最難算——summation 裡有矩陣向量乘法，計算量大；還要存全部 $\mathbf p_0..\mathbf p_{k-1}$，佔記憶體。

由 $\mathbf x_{k+1}=\mathbf x_k+\alpha_k\mathbf p_k$：

$$
\mathbf r_{k+1}=\mathbf b-A\mathbf x_{k+1}=\mathbf r_k-\alpha_kA\mathbf p_k
\ \Longrightarrow\
A\mathbf p_k=\frac{\mathbf r_k-\mathbf r_{k+1}}{\alpha_k}
$$

（$\alpha_k$ 是實數，向量可以除以實數）。把 $A\mathbf p_j=\left(\mathbf r_j-\mathbf r_{j+1}\right)/\alpha_j$ 代入 summation 的分子：

$$
\mathbf p_k=\mathbf r_k-\sum_{j=0}^{k-1}\frac{\mathbf r_k^T\left(\mathbf r_j-\mathbf r_{j+1}\right)}{\alpha_j\left(\mathbf p_j^TA\mathbf p_j\right)}\mathbf p_j .
$$

由性質 3（residual 兩兩正交）（[▶ 3:05:49](https://youtu.be/VCdMLSRxzLA?t=11149)）：

- $\mathbf r_k^T\mathbf r_j$：$j\le k-1$，全為 0。
- $\mathbf r_k^T\mathbf r_{j+1}$：只有 $j=k-1$ 時 $j+1=k$ 不為 0，等於 $\mathbf r_k^T\mathbf r_k$。

summation 只剩一項（負負得正）：

$$
\mathbf p_k=\mathbf r_k+\frac{\mathbf r_k^T\mathbf r_k}{\alpha_{k-1}\left(\mathbf p_{k-1}^TA\mathbf p_{k-1}\right)}\mathbf p_{k-1} .
$$

而 $\alpha_{k-1}\mathbf p_{k-1}^TA\mathbf p_{k-1}=\mathbf r_{k-1}^T\mathbf r_{k-1}$（化簡後的 $\alpha$ 公式），所以

$$
\boxed{\ \mathbf p_k=\mathbf r_k+\frac{\mathbf r_k^T\mathbf r_k}{\mathbf r_{k-1}^T\mathbf r_{k-1}}\mathbf p_{k-1}\ }
$$

summation 不見了，計算量大減；只需要存**上一次**的方向，記憶體也大大節省。

**Conjugate Gradient 最終演算法**（[▶ 3:08:23](https://youtu.be/VCdMLSRxzLA?t=11303)，講義 p. 28）：

1. 猜 $\mathbf x_0$，$\mathbf p_0=\mathbf r_0=\mathbf b-A\mathbf x_0$。
2. $\alpha_k=\dfrac{\mathbf r_k^T\mathbf r_k}{\mathbf p_k^TA\mathbf p_k}$，$\mathbf x_{k+1}=\mathbf x_k+\alpha_k\mathbf p_k$（$k\ge0$）。
3. $\mathbf r_k=\mathbf b-A\mathbf x_k$，$\mathbf p_k=\mathbf r_k+\dfrac{\mathbf r_k^T\mathbf r_k}{\mathbf r_{k-1}^T\mathbf r_{k-1}}\mathbf p_{k-1}$（$k\ge1$）。

---

## 16. Preconditioner

[▶ 3:08:55](https://youtu.be/VCdMLSRxzLA?t=11335)（講義 pp. 29–31）【口頭】這是蠻難的技巧，只介紹觀念、點到為止。

**動機**：選了迭代法，發現 $A$ 的 condition number 太大、收斂太慢；換方法也許不行，因為本質上就是 $A$ 的 $\kappa$ 太大。

**做法**（[▶ 3:09:27](https://youtu.be/VCdMLSRxzLA?t=11367)，講義 p. 29）：找一個**對稱、positive definite** 的 $M$（就能定義 $M^{-1/2}$，線性代數會教）。兩邊左乘 $M^{-1/2}$，並在 $A$、$\mathbf x$ 之間插入 $M^{-1/2}M^{1/2}=I$：

$$
\underbrace{\left(M^{-1/2}AM^{-1/2}\right)}_{\tilde A}\underbrace{\left(M^{1/2}\mathbf x\right)}_{\tilde{\mathbf x}}=\underbrace{\left(M^{-1/2}\mathbf b\right)}_{\tilde{\mathbf b}} .
$$

改解 $\tilde A\tilde{\mathbf x}=\tilde{\mathbf b}$，收斂速度由 $\kappa_2\left(\tilde A\right)$ 決定。$M$ 選得好，$\kappa\left(\tilde A\right)<\kappa\left(A\right)$，同一個迭代法收斂更快；求出 $\tilde{\mathbf x}$ 再換算回 $\mathbf x$。

**不必真的算 $M^{\pm1/2}$**（[▶ 3:12:00](https://youtu.be/VCdMLSRxzLA?t=11520)，講義 pp. 30–31）：以 gradient iteration 為例，對 $\tilde A\tilde{\mathbf x}=\tilde{\mathbf b}$：

- $\tilde{\mathbf r}_k=\tilde{\mathbf b}-\tilde A\tilde{\mathbf x}_k=M^{-1/2}\mathbf b-M^{-1/2}A\mathbf x_k=M^{-1/2}\mathbf r_k$。
- $$\tilde\alpha_k=\frac{\tilde{\mathbf r}_k^T\tilde{\mathbf r}_k}{\tilde{\mathbf r}_k^T\tilde A\tilde{\mathbf r}_k}=\frac{\mathbf r_k^TM^{-1}\mathbf r_k}{\left(M^{-1}\mathbf r_k\right)^TA\left(M^{-1}\mathbf r_k\right)}$$（只用到 $M^{-1}$、$A$、$\mathbf r$）。
- $\mathbf x_{k+1}=M^{-1/2}\tilde{\mathbf x}_{k+1}=\mathbf x_k+\tilde\alpha_k\left(M^{-1}\mathbf r_k\right)$。
- $\mathbf r_{k+1}=\mathbf r_k-\tilde\alpha_kA\left(M^{-1}\mathbf r_k\right)$。

老師說推導只是簡單代數，不詳細說。**計算過程中算的還是原方程式的 $\mathbf r_k$，從頭到尾不會碰到 $\frac12$ 次方。**

**困難在哪裡**（[▶ 3:15:09](https://youtu.be/VCdMLSRxzLA?t=11709)）：怎麼找到適當的 $M$（就叫 **preconditioner**），使 $\tilde A$ 的 condition number 降低？這很困難，且隨問題不同有不同選擇，case by case。

---

## 17. 一頁速查表

### 基本量

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 向量 norm | $\lVert \mathbf x\rVert _2=\left(\sum x_i^2\right)^{1/2}$，$\lVert \mathbf x\rVert _\infty=\max\lvert x_i\rvert $ | 三公設：正定、齊次、三角不等式 |
| 矩陣 norm | $\lVert A\rVert =\sup_{\lVert \mathbf x\rVert =1}\lVert A\mathbf x\rVert $；$\lVert A\rVert _\infty=\max_i\sum_j\lvert a_{ij}\rvert $；$\lVert A\rVert _2=\max\sigma_i$ | $\sigma_i^2$ = $A^*A$ 的 eigenvalue |
| Condition number | $\kappa\left(A\right)=\lVert A\rVert \lVert A^{-1}\rVert \ge1$；正實 eigenvalue 時 $\kappa_2=\lambda_{\max}/\lambda_{\min}$ | — |
| 擾動誤差 | $\dfrac{\lVert \mathbf x-\tilde{\mathbf x}\rVert }{\lVert \mathbf x\rVert }\le\kappa\left(A\right)\dfrac{\lVert \mathbf b-\tilde{\mathbf b}\rVert }{\lVert \mathbf b\rVert }$ | 乘 $\lVert A\mathbf x\rVert /\lVert \mathbf b\rVert =1$ 再用 $\lVert A\mathbf x\rVert \le\lVert A\rVert \lVert \mathbf x\rVert $ |

### 直接法

| 方法 | 公式／重點 |
|---|---|
| Backward sub. | $x_i=\left(b_i-\sum_{j>i}a_{ij}x_j\right)/a_{ii}$，$i=N..1$ |
| Forward sub. | $x_i=\left(b_i-\sum_{j<i}a_{ij}x_j\right)/a_{ii}$，$i=1..N$ |
| 高斯消去 | $a_{ik}^{\left(i+1\right)}=a_{ik}^{\left(i\right)}-m_{ij}a_{jk}$，$m=a_{ij}/a_{jj}$；得 $U\mathbf x=\mathbf b^{\left(N\right)}$ |
| Pivoting | 第一個非零／partial：欄中 $\max\lvert a_{ji}\rvert $／scaled：$\max\lvert a_{ji}\rvert /S_j$（只比較不實算）／maximal：子矩陣中 $\max\lvert a_{jk}\rvert $，欄交換要記錄未知數順序 |
| LU | 限制 $N^2$、自由度 $N^2+N$；Doolittle $\ell_{ii}=1$、Crout $u_{ii}=1$、Cholesky $U=L^T$（實對稱正定才行） |
| GE = LU | 不換列時 $L$ 對角線為 1、下方放 $m_{ij}$；$\left(M^{\left(k\right)}\right)^{-1}$ 只要去掉負號 |
| 用途 | 同一個 $A$、多個 $\mathbf b$ → 存 LU，每次只做前後代入 |

### 迭代法（$A=D+L+U$）

| 方法 | 分量形式 | $T$ | $\mathbf c$ |
|---|---|---|---|
| 一般 | $\mathbf x^{\left(k+1\right)}=T\mathbf x^{\left(k\right)}+\mathbf c$ | 收斂 $\iff\rho\left(T\right)<1$ | $\lVert \mathbf e^{\left(k\right)}\rVert \approx\rho^k\lVert \mathbf e^{\left(0\right)}\rVert $ |
| Jacobi | 右邊全用 $\mathbf x^{\left(k\right)}$ | $-D^{-1}\left(L+U\right)$ | $D^{-1}\mathbf b$ |
| Gauss-Seidel | $j<i$ 用新值 | $-\left(D+L\right)^{-1}U$ | $\left(D+L\right)^{-1}\mathbf b$ |
| Relaxation | $x_i^{\left(k\right)}=x_i^{\left(k-1\right)}+\omega r_i^{\left(k,i\right)}/a_{ii}$ | $\left(D+\omega L\right)^{-1}\left\{\left(1-\omega\right)D-\omega U\right\}$ | $\omega\left(D+\omega L\right)^{-1}\mathbf b$ |

- 收斂證明關鍵：$\mathbf x^{\left(k\right)}=T^k\mathbf x^{\left(0\right)}+\sum_{m=0}^{k-1}T^m\mathbf c\to\left(I-T\right)^{-1}\mathbf c$；$\mathbf e^{\left(k+1\right)}=T\mathbf e^{\left(k\right)}$。
- Strictly diagonally dominant ⇒ Jacobi、GS 都收斂。
- GS 的意義：更新 $x_i$ 使第 $i$ 道方程式的 residual 為 0。
- $\omega<1$ under（救發散）、$\omega>1$ over（加速）、$\omega=1$ 即 GS。

### 對稱正定 $A$：最小化方法

| 方法 | 公式 | 收斂 |
|---|---|---|
| 目標 | $\phi=\frac12\mathbf x^TA\mathbf x-\mathbf x^T\mathbf b$，$\nabla\phi=A\mathbf x-\mathbf b$ | 對稱 ⇒ 兩項合併；正定 ⇒ 最小值 |
| 一維最小化 | $\alpha=\dfrac{\mathbf p^T\mathbf r}{\mathbf p^TA\mathbf p}$ ⇔ $\mathbf p_k^T\nabla\phi\left(\mathbf x_{k+1}\right)=0$ | 分子分母先各算內積 |
| Gradient | $\mathbf p_k=\mathbf r_k$，$\alpha_k=\dfrac{\mathbf r_k^T\mathbf r_k}{\mathbf r_k^TA\mathbf r_k}$ | $\lVert \mathbf e_k\rVert _A\le\left(\dfrac{\kappa_2-1}{\kappa_2+1}\right)^k\lVert \mathbf e_0\rVert _A$ |
| Conjugate direction | $\mathbf p_i^TA\mathbf p_j=0$ | 最多 $N$ 次得真解 |
| CG | $\alpha_k=\dfrac{\mathbf r_k^T\mathbf r_k}{\mathbf p_k^TA\mathbf p_k}$，$\mathbf p_k=\mathbf r_k+\dfrac{\mathbf r_k^T\mathbf r_k}{\mathbf r_{k-1}^T\mathbf r_{k-1}}\mathbf p_{k-1}$ | $\lVert \mathbf e_k\rVert _A\le\dfrac{2c^k}{1+c^{2k}}\lVert \mathbf e_0\rVert _A$；用 $A\mathbf p_k=\left(\mathbf r_k-\mathbf r_{k+1}\right)/\alpha_k$ 與 $\mathbf r_k\perp\mathbf r_j$ 化簡 |
| Preconditioner | $\tilde A=M^{-1/2}AM^{-1/2}$；$\mathbf x_{k+1}=\mathbf x_k+\tilde\alpha_kM^{-1}\mathbf r_k$ | 降低 $\kappa$；難在選 $M$ |

---

## 18. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 大型線性系統的由來（ODE／PDE 離散化） | [第 07 集](07-ordinary-differential-equation-2.md) §12 邊界值問題的有限差分；[第 08 集](08-partial-differential-equation-1.md) §3 橢圓型 PDE 離散成大型稀疏矩陣方程式；[第 10 集](10-approximation-theory-1.md) §6、§9、[第 11 集](11-approximation-theory-2.md) §2.5、§5.6 近似理論最後都化成矩陣方程式 |
| 三對角矩陣、前後代入 | 第 03 集 cubic spline／tension spline 的三對角系統（已出現）；[第 07 集](07-ordinary-differential-equation-2.md) §12 線性邊界值問題的有限差分（三對角） |
| 迭代法 $\rho\left(T\right)<1$、誤差 $\mathbf e^{\left(k+1\right)}=T\mathbf e^{\left(k\right)}$ | [第 08 集](08-partial-differential-equation-1.md) §3 大型稀疏矩陣可用直接法或迭代法；[第 10 集](10-approximation-theory-1.md) §9.4 解矩陣方程式可用 LU、高斯消去、迭代法、CG |
| 除以很小的數放大 rounding error（pivoting 的動機） | 承接第 01 集 |
| 最小化觀點、二次型 $\mathbf x^TA\mathbf x$ | [第 10 集](10-approximation-theory-1.md) §6、§9.3 最小平方近似、變分法把問題變成最小值問題，得到對稱矩陣 |

---

## 附：本集一句話總結

> **解 $A\mathbf x=\mathbf b$ 有兩條路：直接法（高斯消去＋pivoting 控制 rounding error、LU 分解讓同一個 $A$ 重複使用）適合中小型問題；迭代法（Jacobi、Gauss-Seidel、Relaxation 收斂 $\iff\rho\left(T\right)<1$，對稱正定時把問題變成最小化 $\phi$ 的 Gradient 與 Conjugate Gradient）適合大型稀疏問題，而 condition number 同時決定問題對誤差的敏感度與迭代的收斂速度。**

---

## ⚠️ 待確認清單

（目前沒有待確認項目。）

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH4 Matrix Equation 錄影逐字稿（whisper large-v3-turbo，3:16:15）與講義 `4_講義_CH4 Matrix Equation.pdf` 整理。*
