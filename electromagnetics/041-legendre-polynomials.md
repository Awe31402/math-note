---
course: 電磁學（一）（中興大學物理系）
episode: 41
lecture: 電磁學（一）14-2 勒讓得多項式
date: 2020-12-14（YouTube 上傳日）
video: https://youtu.be/NwiHSAXoo30
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2（pp. 141–145，Eqs. 3.57–3.68，Table 3.1）（PDF pp. 160–164）
---

# 第 41 集 · 電磁學（一）14-2：球座標變數分離收尾（軸對稱與 $C_1=\ell(\ell+1)$）、徑向通解 $R_\ell(r)$ 與勒讓得多項式 $P_\ell(x)$ 及其正交性證明 [▶ 影片](https://youtu.be/NwiHSAXoo30)

← 上一集：[040（例題三與球座標系中的變數分離）](040-example-3-spherical-separation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[042（求解 Laplace 方程之例題四五）](042-laplace-equation-examples-4-5.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 41 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（56:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂修正】` 承接前集板書細節的即時更正
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「負號」→ 符號、「方位角 $\phi$」→ 方位找C／方位叫V／小P、「$\Phi\left(\phi\right)$」→ 大P of 小P／大C、「振盪型」→ 正當型、「多項式」→ 多項識／多上式／桌像是、「級數」→ 極數／集數、「$R\left(r\right)$」→ 大2／大R、「猜解」→ 拆解、「連鎖律」→ 連鎖率、「分部積分」→ 分布積分、「邊界項」→ 面積項（講者口誤或語音辨識，一維為端點邊界項）、「奇偶性／奇函數」→ 基偶性／g函數、「正交性」→ 正標性／證銷性、「線性代數」→ 線性怠數、「基底」→ 基地。板書安靜空檔（`07:53–08:53`、`12:30–13:15`、`15:07–17:07`、`20:58–21:58`、`30:23–31:42`、`34:33–37:03`、`44:06–44:36`、`46:40–47:26`、`49:00–50:09`、`51:00–51:38`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集承接第 40 集完成球座標系 Laplace 方程的變數分離，系統建立**勒讓得多項式（Legendre polynomials）**的完整數學基礎：先由方位角單值條件 $\Phi\left(\phi+2\pi\right)=\Phi\left(\phi\right)$ 定出 $C_3 = m^2$（$m=0,1,2,\dots$），再依大學部電磁學範圍聚焦於**軸對稱問題**（$m=0,\ C_3=0$）與整數分離常數 $C_1 = \ell\left(\ell+1\right)$（$\ell=0,1,2,\dots$）；接著以冪次猜解 $R_\ell = C r^m$ 俐落求得徑向通解 $R_\ell\left(r\right) = A_\ell r^\ell + B_\ell r^{-\left(\ell+1\right)}$；再透過連鎖律算符恆等式 $-\frac{1}{\sin\theta}\frac{d}{d\theta} = \frac{d}{d\left(\cos\theta\right)}$ 與代換 $x \equiv \cos\theta \in \left[-1, 1\right]$ 將極角方程化為標準 **Legendre 微分方程**；最後列出 $P_0 \sim P_3$ 與五大性質，並以兩次分部積分從頭嚴格證明**勒讓得多項式的兩兩正交性**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 球座標分離常數 $C_3 = m^2$、軸對稱簡化與 $C_1 = \ell\left(\ell + 1\right)$](#1-球座標分離常數-c_3--m2軸對稱簡化與-c_1--ellleftell--1right)
- [2. 徑向方程求解：$R_\ell\left(r\right) = A_\ell r^\ell + B_\ell / r^{\ell + 1}$](#2-徑向方程求解r_ellleftrright--a_ell-rell--b_ell--rell--1)
- [3. 極角方程換元（$x = \cos\theta$）與勒讓得多項式 $P_\ell\left(x\right)$](#3-極角方程換元x--costheta與勒讓得多項式-p_ellleftxright)
  - [3.1 算符代換 $-\frac{1}{\sin\theta}\frac{d}{d\theta} = \frac{d}{d\left(\cos\theta\right)}$ 與標準 Legendre 方程](#31-算符代換--frac1sinthetafracddtheta--fracddleftcosthetaright-與標準-legendre-方程)
  - [3.2 前幾階勒讓得多項式與一般性質](#32-前幾階勒讓得多項式與一般性質)
- [4. 嚴格證明勒讓得多項式的正交性](#4-嚴格證明勒讓得多項式的正交性)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 補上第 40 集漏負號；由 $\Phi\left(\phi+2\pi\right)=\Phi\left(\phi\right)$ 得 $C_3 = m^2$，簡化至軸對稱 $m=0$ 與 $C_1=\ell(\ell+1)$ | [▶ 00:00](https://youtu.be/NwiHSAXoo30?t=0) | §3.3.2 Eq. 3.57（p. 142） |
| 冪次猜解 $R_\ell\left(r\right) = C r^m$ 求徑向通解 $A_\ell r^\ell + B_\ell/r^{\ell+1}$ | [▶ 17:07](https://youtu.be/NwiHSAXoo30?t=1027) | §3.3.2 Eqs. 3.58–3.59（p. 142） |
| 換元 $x = \cos\theta \in \left[-1, 1\right]$ 化為 Legendre 微分方程，列出 $P_0 \sim P_3$ | [▶ 21:58](https://youtu.be/NwiHSAXoo30?t=1318) | §3.3.2 Eqs. 3.60–3.63, Table 3.1（pp. 142–143） |
| 勒讓得多項式五大性質（奇偶性、人為約定 $P_\ell(1)=1$、次數、正交性、完備性） | [▶ 37:03](https://youtu.be/NwiHSAXoo30?t=2223) | §3.3.2（pp. 143–145） |
| 以分部積分嚴格證明 $\int_{-1}^{1} P_\ell\left(x\right)P_{\ell'}\left(x\right) dx = 0$（$\ell\neq\ell'$） | [▶ 44:36](https://youtu.be/NwiHSAXoo30?t=2676) | §3.3.2 Eq. 3.68（p. 145） |

---

## 1. 球座標分離常數 $C_3 = m^2$、軸對稱簡化與 $C_1 = \ell\left(\ell + 1\right)$

[▶ 00:00](https://youtu.be/NwiHSAXoo30?t=0)

- `【課堂修正】`（[▶ 00:00](https://youtu.be/NwiHSAXoo30?t=0)）：承接第 40 集末，學生指正板書最後一條方程漏寫一個負號，講者立刻補齊，並再次提醒：三變數做兩步分離只會產生**兩個**獨立的分離常數（$C_1$ 與 $C_3$）。
- **先處理最簡單的方位角方程 $\Phi\left(\phi\right)$**（[▶ 01:40](https://youtu.be/NwiHSAXoo30?t=100)）：
  $$
  \frac{d^2\Phi\left(\phi\right)}{d\phi^2} = -C_3\,\Phi\left(\phi\right)
  $$
  - **幾何單值條件**：在三維球座標系中，$\left(r, \theta, \phi + 2\pi\right)$ 與 $\left(r, \theta, \phi\right)$ 是空間中**完全同一點**，故靜電勢單值性要求
    $$
    \Phi\left(\phi + 2\pi\right) = \Phi\left(\phi\right)
    $$
  - **檢驗 $C_3$ 的符號**：
    - $C_3 < 0$：解為實指數函數 $e^{\pm\sqrt{-C_3}\phi}$，不具週期性，無法滿足 $\Phi\left(\phi+2\pi\right) = \Phi\left(\phi\right)$，排除！
    - $C_3 > 0$：解為週期振盪函數 $\cos\left(\sqrt{C_3}\phi\right)$ 與 $\sin\left(\sqrt{C_3}\phi\right)$；要滿足週期 $2\pi$，必有 $\sqrt{C_3} = m \in \left\{1, 2, 3, \dots\right\}$，即 $C_3 = m^2$。
    - $C_3 = 0$（即 $m = 0$）：$\Phi\left(\phi\right) = \text{常數}$ 顯然滿足 $\Phi\left(\phi+2\pi\right) = \Phi\left(\phi\right)$，亦成立！
  - 總結：$C_3 = m^2$，$m = 0, 1, 2, \dots$。

- **簡化一：聚焦「軸對稱（azimuthal symmetry）」問題**（[▶ 05:19](https://youtu.be/NwiHSAXoo30?t=319)）：
  - 本課為大學部《電磁學（一）》（非研究所《電動力學》），故僅討論**具繞 $z$ 軸對稱性**的問題：$V$ 與 $\phi$ 無關，即 $V = V\left(r, \theta\right)$。
  - 注意「$\phi$ 不見了」是指 $\Phi\left(\phi\right) = \text{非零常數}$（切勿誤設為零函數，否則 $V \equiv 0$！），對應 **$m = 0 \implies C_3 = 0$**。
  - 此時剩餘兩條常微分方程為：
    $$
    \frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = C_1 R, \qquad \frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) = -C_1\Theta
    $$

- **簡化二：選取 $C_1 = \ell\left(\ell + 1\right)$（$\ell = 0, 1, 2, \dots$）**（[▶ 08:53](https://youtu.be/NwiHSAXoo30?t=533)）：
  - 憑後見之明，當 $C_1$ 取一般值時，$\Theta$ 方程的解是無窮級數形式的**勒讓德函數（Legendre functions）**；而唯有令 $C_1 = \ell\left(\ell + 1\right)$（$\ell \in \left\{0, 1, 2, \dots\right\}$）時，該無窮級數截斷成有限項的**勒讓得多項式（Legendre polynomials）**，大幅簡化問題！（物理上，非整數 $\ell$ 對應的解在南北極 $\theta = 0, \pi$ 會發散。）

---

## 2. 徑向方程求解：$R_\ell\left(r\right) = A_\ell r^\ell + B_\ell / r^{\ell + 1}$

[▶ 17:07](https://youtu.be/NwiHSAXoo30?t=1027)

對固定的非負整數 $\ell$，標註下標 $\ell$ 以資識別，求解徑向方程（一式）：
$$
\frac{d}{dr}\left(r^2\frac{dR_\ell}{dr}\right) = \ell\left(\ell + 1\right) R_\ell
$$
1. **冪次猜解**（Euler–Cauchy 型方程，物數一已學）：設 $R_\ell\left(r\right) = C r^m$（$C \neq 0$）。
2. **代入求導**：
   $$
   \frac{d}{dr}\left(r^2 \cdot C m r^{m-1}\right) = \frac{d}{dr}\left(C m r^{m+1}\right) = C m\left(m + 1\right) r^m = C\,\ell\left(\ell + 1\right) r^m
   $$
3. **解特徵二次方程**：消去非零的 $C r^m$，得 $m^2 + m - \ell\left(\ell + 1\right) = 0$：
   $$
   m = \frac{-1 \pm \sqrt{1 + 4\ell^2 + 4\ell}}{2} = \frac{-1 \pm \sqrt{\left(2\ell + 1\right)^2}}{2} = \frac{-1 \pm \left(2\ell + 1\right)}{2} \implies m = \ell \ \text{ 或 }\ m = -\left(\ell + 1\right)
   $$
4. **一般解**（兩個線性獨立解的任意線性疊加）：
   $$
   R_\ell\left(r\right) = A_\ell r^\ell + \frac{B_\ell}{r^{\ell + 1}}
   $$

---

## 3. 極角方程換元（$x = \cos\theta$）與勒讓得多項式 $P_\ell\left(x\right)$

### 3.1 算符代換 $-\frac{1}{\sin\theta}\frac{d}{d\theta} = \frac{d}{d\left(\cos\theta\right)}$ 與標準 Legendre 方程

[▶ 21:58](https://youtu.be/NwiHSAXoo30?t=1318)

處理極角方程（二式）：
$$
\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta_\ell}{d\theta}\right) = -\ell\left(\ell + 1\right)\Theta_\ell
$$
1. **以連鎖律轉換自變數 $\theta \to \cos\theta$**：
   $$
   \frac{d}{d\theta} = \frac{d\left(\cos\theta\right)}{d\theta}\frac{d}{d\left(\cos\theta\right)} = -\sin\theta\frac{d}{d\left(\cos\theta\right)} \implies -\frac{1}{\sin\theta}\frac{d}{d\theta} = \frac{d}{d\left(\cos\theta\right)}
   $$
   （講者提醒：讀算符恆等式時，腦中須自行補上右端有一個待作用的函數。）
2. **巧用 $\left(-1\right)^2 = 1$ 與 $\sin\theta = \dfrac{\sin^2\theta}{\sin\theta} = \dfrac{1 - \cos^2\theta}{\sin\theta}$ 改寫左側**（[▶ 24:02](https://youtu.be/NwiHSAXoo30?t=1442)）：
   $$
   \frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta_\ell}{d\theta}\right) = \left(-\frac{1}{\sin\theta}\frac{d}{d\theta}\right)\left[\left(1 - \cos^2\theta\right)\left(-\frac{1}{\sin\theta}\frac{d\Theta_\ell}{d\theta}\right)\right] = \frac{d}{d\left(\cos\theta\right)}\left[\left(1 - \cos^2\theta\right)\frac{d\Theta_\ell}{d\left(\cos\theta\right)}\right]
   $$
3. **令 $x \equiv \cos\theta$ 並改採標準記號 $P_\ell\left(x\right)$**（[▶ 26:35](https://youtu.be/NwiHSAXoo30?t=1595)）：
   - **重要警示**：此處 $x = \cos\theta$ **絕不是**三維直角座標的 $x \in \left(-\infty, +\infty\right)$，其取值範圍嚴格為 $x \in \left[-1, +1\right]$！
   - 即得標準 **Legendre 微分方程**：
     $$
     \frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_\ell\left(x\right)}{dx}\right] = -\ell\left(\ell + 1\right) P_\ell\left(x\right), \qquad x \in \left[-1, 1\right],\quad \ell = 0, 1, 2, \dots
     $$

### 3.2 前幾階勒讓得多項式與一般性質

[▶ 31:42](https://youtu.be/NwiHSAXoo30?t=1902)、[▶ 37:03](https://youtu.be/NwiHSAXoo30?t=2223)

- **課堂列出前四階（直接代回方程即可檢驗）**：
  $$
  P_0\left(x\right) = 1, \qquad P_1\left(x\right) = x, \qquad P_2\left(x\right) = \frac{1}{2}\left(3x^2 - 1\right), \qquad P_3\left(x\right) = \frac{1}{2}\left(5x^3 - 3x\right)
  $$
  - `【課本補充】` Griffiths Eq. 3.62 & Table 3.1（p. 142）給出 **Rodrigues 公式**：
    $$
    P_\ell\left(x\right) = \frac{1}{2^\ell\,\ell!}\frac{d^\ell}{dx^\ell}\left(x^2 - 1\right)^\ell
    $$
    以及 $P_4\left(x\right) = \dfrac{1}{8}\left(35x^4 - 30x^2 + 3\right)$、$P_5\left(x\right) = \dfrac{1}{8}\left(63x^5 - 70x^3 + 15x\right)$。另一組線性獨立解（第二類勒讓德函數，如 $\ell=0$ 之 $\ln\tan\left(\theta/2\right)$）在 $\theta = 0$ 或 $\pi$ 發散，物理上剔除。

- **勒讓得多項式的五項一般性質**（[▶ 37:03](https://youtu.be/NwiHSAXoo30?t=2223)）：
  1. **奇偶性（parity）**：$\ell$ 為偶數（$0, 2, 4, \dots$）時 $P_\ell\left(x\right)$ 是 $x$ 的**偶函數**；$\ell$ 為奇數（$1, 3, 5, \dots$）時 $P_\ell\left(x\right)$ 是 $x$ 的**奇函數**，即 $P_\ell\left(-x\right) = \left(-1\right)^\ell P_\ell\left(x\right)$。
  2. **人為歸一化約定**：Legendre 方程為齊次線性微分方程，將任一解 $P_\ell\left(x\right)$ 乘上任意非零常數 $C$ 仍是解；學界統一**人為約定**：
     $$
     P_\ell\left(1\right) = 1
     $$
  3. **多項式次數**：$P_\ell\left(x\right)$ 中 $x$ 的最高冪次恰為 $x^\ell$。
  4. **正交性（orthogonality）**：不同階的勒讓得多項式在 $x \in \left[-1, 1\right]$ 上兩兩相互正交（下節嚴格證明）：
     $$
     \int_{-1}^{1} P_\ell\left(x\right) P_{\ell'}\left(x\right) dx = 0 \qquad \left(\ell \neq \ell'\right)
     $$
  5. **（完備性 completeness）**：對應線性代數中向量空間「基底」的展開能力；講者加括號先點名、暫不展開。

---

## 4. 嚴格證明勒讓得多項式的正交性

[▶ 44:36](https://youtu.be/NwiHSAXoo30?t=2676)

1. **分別寫出 $\ell$ 與 $\ell'$ 所滿足的 Legendre 方程**：
   $$
   \frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_\ell\left(x\right)}{dx}\right] = -\ell\left(\ell + 1\right) P_\ell\left(x\right) \tag{1}
   $$
   $$
   \frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_{\ell'}\left(x\right)}{dx}\right] = -\ell'\left(\ell' + 1\right) P_{\ell'}\left(x\right) \tag{2}
   $$
2. **交叉相乘再相減**（(1) 式左乘 $P_{\ell'}\left(x\right)$ 減去 (2) 式左乘 $P_\ell\left(x\right)$，利用函數乘法交換律 $P_{\ell'}P_\ell = P_\ell P_{\ell'}$）：
   $$
   P_{\ell'}\frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_\ell}{dx}\right] - P_\ell\frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_{\ell'}}{dx}\right] = \left[\ell'\left(\ell' + 1\right) - \ell\left(\ell + 1\right)\right] P_\ell\left(x\right) P_{\ell'}\left(x\right) \tag{3}
   $$
3. **兩側在 $x \in \left[-1, 1\right]$ 上積分**（[▶ 50:09](https://youtu.be/NwiHSAXoo30?t=3009)）：
   對左側兩項各自做一次**分部積分（integration by parts）**：
   - 第一項：
     $$
     \int_{-1}^{1} P_{\ell'}\frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_\ell}{dx}\right] dx = \underbrace{\left. P_{\ell'}\left(x\right)\left(1 - x^2\right)\frac{dP_\ell\left(x\right)}{dx}\right|_{-1}^{1}}_{=\,0} - \int_{-1}^{1}\left(1 - x^2\right)\frac{dP_{\ell'}}{dx}\frac{dP_\ell}{dx}\,dx
     $$
   - 第二項：
     $$
     \int_{-1}^{1} P_\ell\frac{d}{dx}\left[\left(1 - x^2\right)\frac{dP_{\ell'}}{dx}\right] dx = \underbrace{\left. P_\ell\left(x\right)\left(1 - x^2\right)\frac{dP_{\ell'}\left(x\right)}{dx}\right|_{-1}^{1}}_{=\,0} - \int_{-1}^{1}\left(1 - x^2\right)\frac{dP_\ell}{dx}\frac{dP_{\ell'}}{dx}\,dx
     $$
   - **邊界端點全歸零**：因為因子 $\left(1 - x^2\right)$ 在上限 $x = +1$ 與下限 $x = -1$ 均等於 $0$，兩個邊界項雙雙消失。
   - **兩剩餘積分精確相消**：第一項減第二項時負負得正，兩個被積函數完全一樣、符號相反，直接抵消成 $0$！
4. **得出正交性**（[▶ 55:10](https://youtu.be/NwiHSAXoo30?t=3310)）：
   $$
   0 = \left[\ell'\left(\ell' + 1\right) - \ell\left(\ell + 1\right)\right]\int_{-1}^{1} P_\ell\left(x\right) P_{\ell'}\left(x\right) dx
   $$
   因為 $\ell, \ell' \in \left\{0, 1, 2, \dots\right\}$，只要 $\ell \neq \ell'$，必有 $\ell'\left(\ell' + 1\right) \neq \ell\left(\ell + 1\right)$，因此必然迫使
   $$
   \int_{-1}^{1} P_\ell\left(x\right) P_{\ell'}\left(x\right) dx = 0 \qquad \left(\ell \neq \ell'\right)
   $$
   證畢！
   - `【課本補充】` 當 $\ell = \ell'$ 時，歸一化積分值為（Griffiths Eq. 3.68, p. 145）：
     $$
     \int_{-1}^{1} \left[P_\ell\left(x\right)\right]^2 dx = \frac{2}{2\ell + 1}
     $$
     （第 42 集解球座標例題時將與本集正交性配合使用。）

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 方位角單值條件 | $\Phi\left(\phi + 2\pi\right) = \Phi\left(\phi\right) \implies C_3 = m^2$（$m = 0, 1, 2, \dots$） | 軸對稱問題取 $m = 0$（$\Phi = \text{非零常數}$） |
| 軸對稱球座標徑向通解 | $R_\ell\left(r\right) = A_\ell r^\ell + \dfrac{B_\ell}{r^{\ell + 1}}$ | 對應 $C_1 = \ell\left(\ell + 1\right)$，$\ell = 0, 1, 2, \dots$ |
| 軸對稱球座標通解 | $V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\left(A_\ell r^\ell + \dfrac{B_\ell}{r^{\ell+1}}\right) P_\ell\left(\cos\theta\right)$ | 結合線性疊加（下集正式應用） |
| Legendre 微分方程 | $\dfrac{d}{dx}\left[\left(1 - x^2\right)\dfrac{dP_\ell}{dx}\right] = -\ell\left(\ell+1\right)P_\ell$ | $x \equiv \cos\theta \in \left[-1, 1\right]$ |
| 前四階 $P_\ell\left(x\right)$ | $P_0 = 1$，$P_1 = x$，$P_2 = \frac{1}{2}\left(3x^2-1\right)$，$P_3 = \frac{1}{2}\left(5x^3-3x\right)$ | 歸一化約定 $P_\ell\left(1\right) = 1$ |
| 正交性（含歸一化） | $\int_{-1}^{1} P_\ell\left(x\right)P_{\ell'}\left(x\right) dx = \dfrac{2}{2\ell + 1}\delta_{\ell\ell'}$ | $\ell \neq \ell'$ 本集以分部積分證畢 |

---

## 6. 與後續集數的連結

- **球座標 Laplace 方程例題四、五、六、七（第 42–44 集）**：下一集起將直接套用軸對稱球座標一般解 $V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\left(A_\ell r^\ell + B_\ell r^{-\left(\ell+1\right)}\right)P_\ell\left(\cos\theta\right)$ 與 $P_\ell$ 正交性，依序求解空心球殼給定電勢、導體球置於均勻外電場、球面給定面電荷密度等四道經典球對稱邊值例題（Griffiths Examples 3.6–3.9）。
- **函數空間與多極展開（第 45–48 集）**：本集以括號點名的「完備性」與「正交基底」觀念，將於第 45 集《函數與向量》深入發揮；而 $P_\ell\left(\cos\theta\right)$ 也將在第 46–48 集靜電勢多極展開中再次擔綱主角。
