---
course: 電磁學（三）（中興大學物理系）
episode: 136
lecture: 電磁學（三）12-3 共振腔中的 TM 振動模
date: 2021-12-24（YouTube 上傳日）
video: https://youtu.be/hjJK2AAjGWw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Prob. 9.40（p. 436，Eq. 9.204，長方體共振腔的共振頻率）；圓柱形共振腔課本未處理（PDF p. 455）
---

# 第 136 集 · 電磁學（三）12-3：共振腔中的 TM 振動模——中空長方體共振腔：三部曲沿用、$z$ 部分是駐波解、$E_z$ 的四面牆邊界條件、$E_x$、$E_y$ 的邊界條件定出 $D_3 = 0$ 與 $k_z = \frac{l\pi}{L_3}$、$l$ 可以為零、共振角頻率 $\omega_{mnl}$、驗證磁場邊界條件（當場抓錯）；中空圓柱體共振腔：$J_n\left(k_Tb\right) = 0$、$k_z = \frac{p\pi}{L}$、$\omega_{n\ell p}$ [▶ 影片](https://youtu.be/hjJK2AAjGWw)

← 上一集：[135（同軸電纜和共振腔）](135-coaxial-cable-and-resonant-cavities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[137（共振腔的能量損耗）](137-energy-loss-in-resonant-cavities.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 136 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（46:28，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`07:23` 句尾至 `08:59`、`11:02` 句尾至 `13:55`（「谢谢大家／中文字幕——YK／著載合ателя」）、`14:57` 句尾至 `17:42`（「球材／такие／请不吝点赞…」）、`22:30` 句尾至 `24:25`（「以上で終わります」）、`25:59` 句尾至 `28:21`（「嘴巴／判了」）、`30:27` 句尾至 `33:44`、`36:52` 句尾至 `39:34`（「中间水／再等一 lại」）。本集大量板書式子是講者寫完才口述「套公式就出來了」，橫向場的完整式子字幕沒有念出，第 2、3、5 節依第 135 集的駐波公式補出並標明。其餘：「振動模」→ 振動膜／震动膜；「行波模」→ 形波膜；「取值」→ 曲直；「時變」→ 十变；「$t$」→ 7；「算符」→ 算幅；「Laplace 算符」→ plus算幅；「Helmholtz 方程」→ helmhaus function；「上一節課」→ 尚捷克（推定）；「縱向場」→ 中向场；「共振腔」→ 共振枪；「駐波解」→ 助波件／注波；「$\sin$」→ 3；「$\epsilon\mu$」→ Yμ；「正實數」→ 证实数；「那一項」→ 内向；「恆等於」→ 很等于；「決定」→ 折定；「$B_z$、$E_z$」→ BC、EC；「$m$」→ 小M1（推定）；「TM 模」→ TN膜；「中空」→ 入空；「電場」→ 电厂；「橫向場」→ 横向厂；「外積」→ 外机／Y机；「$\omega^2\epsilon\mu$」→ ω平方yμ化；「$n^2/L_2^2$」→ m平方除以l2平方（推定）；「加一個負號」→ 插一个符号（推定）；「趕快改」→ 赶快赶（推定）；「TE」→ T1；「長度是 $L$」→ 长度是Z 不长度是L；「$\phi$」→ C／V；「整數階 Bessel 函數的解」→ 整数接贝塞尔函数的接；「第 $\ell$ 個」→ DL个；「圓柱體型」→ 援柱起行；「徑向」→ 镜像；「平行於」→ 平行域；「自己想」→ 自详（推定）；「再頂區算案」→ 再定区算案（推定為「計算上」）；「梯度」→ 提度；「電磁學（一）」→ 电子学一；「$B_s$」→ B rho BS；「$\phi$ 方向」→ 进上方向；「乘」→ 呈；「微分」→ 权为分；「解決」→ 截覆；「良導體」→ 量导体。

> 用第 135 集推出的駐波公式解共振腔的 **TM 振動模**（不再是行波模，是振動模）。**中空長方體**：沿 $x$、$y$、$z$ 長 $L_1$、$L_2$、$L_3$；三部曲沿用，第一部曲仍是 $\left(\nabla_T^2 + k_T^2\right)W = 0$，只是 $z$ 部分現在是**駐波解** $C_3\cos k_zz + D_3\sin k_zz$；$k_x^2 + k_y^2 + k_z^2 = \omega^2\epsilon\mu$，要振盪解所以都是正實數（不可為純虛數），能不能有零要仔細探討。TM：$E_z$ 在四面側牆為零 ⇒ $\sin\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}$；$E_x$、$E_y$ 在前後兩個端面為零 ⇒ $D_3 = 0$、$k_z = \frac{l\pi}{L_3}$。$m, n$ 不可為零，但 $z$ 部分是 $\cos$，**$l$ 可以為零**。共振角頻率 $\omega_{mnl} = \frac{\pi}{\sqrt{\epsilon\mu}}\sqrt{\frac{m^2}{L_1^2} + \frac{n^2}{L_2^2} + \frac{l^2}{L_3^2}}$——頻率被腔選出來。講者驗證磁場邊界條件時發現自己照小抄抄的 $B_x$、$B_y$ 寫反了，當場更正，「一看邊界條件覺得怪怪的，就知道哪裡弄錯」。**中空圓柱體**（長 $L$、半徑 $b$）：$s = 0$ 在區域內，只能取 $J_n$；$E_z\left(b\right) = 0$ ⇒ $k_T = \frac{x_{n\ell}}{b}$；$E_s$ 在上下兩圓面為零 ⇒ $k_z = \frac{p\pi}{L}$（板書原寫 $l$，與零點序號 $\ell$ 撞名，改叫 $p$）；$\omega_{n\ell p} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\frac{x_{n\ell}^2}{b^2} + \frac{p^2\pi^2}{L^2}}$。TE 振動模都交給學生練習。驗證 Maxwell 方程時，Faraday、Ampère 定律中的 $\partial_t \to -i\omega$，$\omega$ 要用腔選出的共振頻率。管壁是良導體的能量流失留到下週。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 長方體共振腔：設定與第一部曲](#1-長方體共振腔設定與第一部曲)
- [2. TM 振動模：邊界條件定出 Ez](#2-tm-振動模邊界條件定出-ez)
- [3. 橫向場、共振角頻率、驗證磁場邊界條件](#3-橫向場共振角頻率驗證磁場邊界條件)
- [4. 圓柱體共振腔：Ez 與 kT](#4-圓柱體共振腔ez-與-kt)
- [5. 圓柱體：橫向場、kz、共振角頻率](#5-圓柱體橫向場kz共振角頻率)
- [6. 驗證 Maxwell 方程時的提醒；下週預告](#6-驗證-maxwell-方程時的提醒下週預告)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 長方體設定、第一部曲 | [▶ 00:00](https://youtu.be/hjJK2AAjGWw?t=0) | Prob. 9.40（p. 436） |
| TM 的 $E_z$ | [▶ 04:13](https://youtu.be/hjJK2AAjGWw?t=253) | — |
| 橫向場、$\omega_{mnl}$ | [▶ 14:25](https://youtu.be/hjJK2AAjGWw?t=865) | Eq. 9.204 |
| 圓柱體 TM | [▶ 24:55](https://youtu.be/hjJK2AAjGWw?t=1495) | —（課本未處理） |
| 驗證提醒 | [▶ 42:05](https://youtu.be/hjJK2AAjGWw?t=2525) | — |

---

## 1. 長方體共振腔：設定與第一部曲

[▶ 00:00](https://youtu.be/hjJK2AAjGWw?t=0)

**設定**（[▶ 00:00](https://youtu.be/hjJK2AAjGWw?t=0)、[▶ 00:31](https://youtu.be/hjJK2AAjGWw?t=31)）：中空長方體共振腔裡的 TM **振動模**（不是行波模了）。

$$
0 \le x \le L_1,\qquad 0 \le y \le L_2,\qquad 0 \le z \le L_3
$$

依照波導管 TM、TE 求解三部曲的過程，圖個方便，除少數地方例外，所有公式都沿用。共振腔牆壁仍假設是理想導體。

**Step 1：Helmholtz 方程**（[▶ 00:31](https://youtu.be/hjJK2AAjGWw?t=31)–[▶ 02:05](https://youtu.be/hjJK2AAjGWw?t=125)）：本來是波動方程；頻率被選出來是 $\omega$，時變部分仍是 $e^{-i\omega t}$，兩次對 $t$ 偏微下來 $-\omega^2$，得 $k^2 = \omega^2\epsilon\mu$（定義和以前一樣）。$\nabla^2$ 裡對 $z$ 的兩次偏微下來 $-k_z^2$（第 135 集：駐波雖不能 $\partial_z \to ik_z$，但 $\partial_z^2 = -k_z^2$ 仍成立），$k^2 - k_z^2 = k_T^2$，剩下橫向部分：

$$
\left(\nabla_T^2 + k_T^2\right)W = 0,\qquad
\begin{cases}\text{TM：}W = E_z,\ \text{主邊界條件 } E_z = 0\ \left(\text{平行壁面}\right) \\ \text{TE：}W = B_z,\ \text{主邊界條件 } \partial B_z/\partial n = 0\end{cases}
$$

本來每個分量都滿足 Helmholtz 方程，但上節課（第 135 集）分析過，橫向場可寫成縱向場 $E_z$、$B_z$ 的表達式，只要解縱向場再代公式。

**Step 2：分離變數**（[▶ 02:05](https://youtu.be/hjJK2AAjGWw?t=125)–[▶ 03:09](https://youtu.be/hjJK2AAjGWw?t=189)）：$W\left(x, y\right)$ 同第 126 集；$z$ 部分現在是**駐波解**，補上乘上去：

$$
W = \left(C_1\cos k_xx + D_1\sin k_xx\right)\left(C_2\cos k_yy + D_2\sin k_yy\right)\left(C_3\cos k_zz + D_3\sin k_zz\right)e^{-i\omega t}
$$

$$
k_x^2 + k_y^2 + k_z^2 = \omega^2\epsilon\mu,\qquad k_T^2 = k_x^2 + k_y^2
$$

**Step 3：正負**（[▶ 03:09](https://youtu.be/hjJK2AAjGWw?t=189)–[▶ 03:41](https://youtu.be/hjJK2AAjGWw?t=221)）：要的是共振腔裡的振動駐波——振盪解，所以 $k_x$、$k_y$、$k_z$ 都是正實數；不可以其中有一個平方是負實數而使它成純虛數。有一個或兩個可以等於零嗎？要仔細探討。只示範 TM 模。

---

## 2. TM 振動模：邊界條件定出 Ez

[▶ 04:13](https://youtu.be/hjJK2AAjGWw?t=253)

**Step 1：$E_z$ 在四面側牆**（[▶ 04:13](https://youtu.be/hjJK2AAjGWw?t=253)–[▶ 05:49](https://youtu.be/hjJK2AAjGWw?t=349)）：TM 的 $B_z = 0$；$W = E_z$。$E_z$ 在 $x = 0$、$x = L_1$、$y = 0$、$y = L_2$ 四個面都是平行於界面的分量，要為零（講者口誤說成 $x = a$，當場改成 $L_1$、$L_2$）。代入得（同第 126 集）：

$$
E_z = \sin\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\left(C_3\cos k_zz + D_3\sin k_zz\right)e^{-i\omega t}
$$

$z$ 部分還看不出是怎麼回事。

**Step 2：橫向電場與殘餘邊界條件**（[▶ 05:49](https://youtu.be/hjJK2AAjGWw?t=349)–[▶ 07:23](https://youtu.be/hjJK2AAjGWw?t=443)）：立刻代入第 135 集的 $\vec{E}_T$ 公式（TM 的 $B_z \equiv 0$，那一項不見）：

$$
\vec{E}_T = \frac{1}{k_T^2}\frac{\partial}{\partial z}\nabla_TE_z
$$

找出 $E_x$、$E_y$，再代殘餘的邊界條件：$E_x$ 平行於 $y = 0$、$y = L_2$ 兩面，$E_y$ 平行於 $x = 0$、$x = L_1$ 兩面（這些由 $\sin$ 因子自動滿足）；通通代進去，$z$ 的部分也解出來了：$D_3 = 0$，$k_z = \frac{l\pi}{L_3}$。

> 以下**不是逐字稿內容**，是依公式補出的推導：$\partial_z\left(C_3\cos k_zz + D_3\sin k_zz\right) = k_z\left(-C_3\sin k_zz + D_3\cos k_zz\right)$。$E_x$、$E_y$ 也平行於前、後兩個端面 $z = 0$、$z = L_3$：在 $z = 0$ 要為零 ⇒ $D_3k_z = 0$ ⇒ $D_3 = 0$；在 $z = L_3$ 要為零 ⇒ $\sin k_zL_3 = 0$ ⇒ $k_z = \frac{l\pi}{L_3}$。

**Step 3：$E_z$ 與指標**（[▶ 09:29](https://youtu.be/hjJK2AAjGWw?t=569)–[▶ 11:02](https://youtu.be/hjJK2AAjGWw?t=662)）：

$$
\boxed{E_z = C_3\sin\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\cos\frac{l\pi z}{L_3}\,e^{-i\omega t}}
$$

$C_3$ 應該還是由初始條件決定。不要零解：TM 振動模 $B_z$ 已經是零，$E_z$ 再是零會使所有橫向場跟著是零。所以 $C_3 \ne 0$，$m$、$n$ 不可以是零（都是正整數）；但 $z$ 部分是 $\cos$，**$l$ 可以是零**。對 TM 模，$k_x$、$k_y$、$k_z$ 固然都要大於零，但 **$k_z$ 可以等於零**。

---

## 3. 橫向場、共振角頻率、驗證磁場邊界條件

[▶ 14:25](https://youtu.be/hjJK2AAjGWw?t=865)

**橫向電場**（[▶ 14:25](https://youtu.be/hjJK2AAjGWw?t=865)–[▶ 14:57](https://youtu.be/hjJK2AAjGWw?t=897)）：代公式很快得出；計算過程非常機械化，不囉嗦。

> 以下**不是逐字稿內容**，是依 $\vec{E}_T = \frac{1}{k_T^2}\partial_z\nabla_TE_z$ 補出的式子（板書未念出；共同因子 $e^{-i\omega t}$ 省略）：
> $$E_x = -\frac{C_3}{k_T^2}\frac{m\pi}{L_1}\frac{l\pi}{L_3}\cos\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\sin\frac{l\pi z}{L_3},\qquad
> E_y = -\frac{C_3}{k_T^2}\frac{n\pi}{L_2}\frac{l\pi}{L_3}\sin\frac{m\pi x}{L_1}\cos\frac{n\pi y}{L_2}\sin\frac{l\pi z}{L_3}$$
> $k_T^2 = \left(\frac{m\pi}{L_1}\right)^2 + \left(\frac{n\pi}{L_2}\right)^2$。$l = 0$ 時 $\vec{E}_T = 0$，只剩 $E_z$ 與 $\vec{B}_T$。

**橫向磁場**（[▶ 18:12](https://youtu.be/hjJK2AAjGWw?t=1092)、[▶ 18:43](https://youtu.be/hjJK2AAjGWw?t=1123)）：代公式稍微複雜一點，牽涉到和 $\nabla_TE_z$ 取外積：

$$
\vec{B}_T = \frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_z\times\nabla_TE_z
$$

> 以下**不是逐字稿內容**，是依公式補出的式子（已採用講者更正後的版本，見下）：
> $$B_x = -\frac{i\omega\epsilon\mu C_3}{k_T^2}\frac{n\pi}{L_2}\sin\frac{m\pi x}{L_1}\cos\frac{n\pi y}{L_2}\cos\frac{l\pi z}{L_3},\qquad
> B_y = \frac{i\omega\epsilon\mu C_3}{k_T^2}\frac{m\pi}{L_1}\cos\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\cos\frac{l\pi z}{L_3}$$

**共振角頻率**（[▶ 18:43](https://youtu.be/hjJK2AAjGWw?t=1123)–[▶ 19:51](https://youtu.be/hjJK2AAjGWw?t=1191)）：剛才列式子時忘了寫一個條件式：三個平方和要等於 $k^2 = \omega^2\epsilon\mu$。這個條件限制了被選的角頻率：

$$
\boxed{\omega_{mnl} = \frac{\pi}{\sqrt{\epsilon\mu}}\sqrt{\frac{m^2}{L_1^2} + \frac{n^2}{L_2^2} + \frac{l^2}{L_3^2}}}
$$

這是中空長方體共振腔裡 TM 振動模的**共振角頻率**。

**驗證磁場邊界條件、當場抓錯**（[▶ 19:51](https://youtu.be/hjJK2AAjGWw?t=1191)–[▶ 22:30](https://youtu.be/hjJK2AAjGWw?t=1350)）：剩下的邊界條件：磁場垂直界面的分量在界面上要為零。
- $B_x$ 在 $x = 0$、$x = L_1$ 是垂直分量，要為零；
- $B_y$ 在 $y = 0$、$y = L_2$ 是垂直分量，要為零。

講者檢查時發現「怪怪的」：剛才拿著小抄抄給大家的 $B_x$、$B_y$ **寫反了**——因為取外積後 $x$、$y$ 會顛倒過來，而且有一個地方要加負號。改正後（上面的式子）$B_x \propto \sin\frac{m\pi x}{L_1}$、$B_y \propto \sin\frac{n\pi y}{L_2}$，檢查完發現一切都很好。【口頭】「我一看這個邊界條件覺得怪怪的，就知道什麼地方弄錯。」——驗證邊界條件也是抓錯的好方法。

【課本補充】Griffiths Prob. 9.40（p. 436）：把長方形波導管在 $z = 0$、$z = d$ 封閉成理想導體空盒，證明 TE 與 TM 模的共振頻率都是 $\omega_{lmn} = c\pi\sqrt{\left(l/d\right)^2 + \left(m/a\right)^2 + \left(n/b\right)^2}$（Eq. 9.204），並求對應的電場與磁場。（課本以 $l$ 為 $z$ 方向指標、放在最前面。）

---

## 4. 圓柱體共振腔：Ez 與 kT

[▶ 24:55](https://youtu.be/hjJK2AAjGWw?t=1495)

**設定**（[▶ 24:55](https://youtu.be/hjJK2AAjGWw?t=1495)–[▶ 25:59](https://youtu.be/hjJK2AAjGWw?t=1559)）：長方體的 TE 振動模交給學生回去練習，都只講 TM。中空圓柱體共振腔：沿軸線長 $L$（講者先口誤說成 $Z$），橫截面正圓、半徑 $b$；腔內區域 $0 \le s \le b$、$\phi$ 轉一圈、$0 \le z \le L$。

**Step 1：只能取 $J_n$**（[▶ 28:51](https://youtu.be/hjJK2AAjGWw?t=1731)–[▶ 29:54](https://youtu.be/hjJK2AAjGWw?t=1794)）：分離變數解出 $E_z$（第 128 集）。這下子又回到 $s$ 可以是零的情況，物理量在 $s = 0$ 不能發散，只能取第一類整數階 Bessel 函數；第二類在 $s = 0$ 發散，不成：

$$
E_z = DJ_n\left(k_Ts\right)\cos n\phi\left(C_3\cos k_zz + D_3\sin k_zz\right)e^{-i\omega t}
$$

**Step 2：主邊界條件**（[▶ 29:54](https://youtu.be/hjJK2AAjGWw?t=1794)–[▶ 30:27](https://youtu.be/hjJK2AAjGWw?t=1827)）：$E_z$ 在繞一圈的側面上是平行分量，$E_z\left(s = b\right) = 0$ ⇒ $J_n\left(k_Tb\right) = 0$；$k_Tb$ 必須是 $J_n$ 某一個零點的 $x$ 值，假設是第 $\ell$ 個：

$$
k_T = \frac{x_{n\ell}}{b}
$$

---

## 5. 圓柱體：橫向場、kz、共振角頻率

[▶ 34:14](https://youtu.be/hjJK2AAjGWw?t=2054)

**橫向電場**（[▶ 34:14](https://youtu.be/hjJK2AAjGWw?t=2054)–[▶ 35:17](https://youtu.be/hjJK2AAjGWw?t=2117)）：代入公式得徑向分量與切線方向（$\phi$ 方向）分量。

**Step 1：上下兩圓面**（[▶ 35:17](https://youtu.be/hjJK2AAjGWw?t=2117)–[▶ 35:47](https://youtu.be/hjJK2AAjGWw?t=2147)）：電場平行界面的分量在界面上要為零：徑向分量在上、下兩個圓面（$z = 0$、$z = L$）都是平行分量，代進去 ⇒ 與長方體相同，$z$ 部分只剩 $\cos$，且

$$
k_z = \frac{p\pi}{L}
$$

$p$ 到底能不能等於零，可以再進一步考究。

**Step 2：側面上的 $E_\phi$**（[▶ 36:21](https://youtu.be/hjJK2AAjGWw?t=2181)–[▶ 36:52](https://youtu.be/hjJK2AAjGWw?t=2212)）：剛才忘了講——$E_\phi$ 在 $s = b$ 也是平行分量，要為零。$k_T$ 已經是 $\frac{x_{n\ell}}{b}$，所以在 $s = b$ 確實等於零，很好想。

> 以下**不是逐字稿內容**，是依 $\vec{E}_T = \frac{1}{k_T^2}\partial_z\nabla_TE_z$、$\nabla_T = \vec{e}_s\partial_s + \vec{e}_\phi\frac{1}{s}\partial_\phi$ 補出的式子（共同因子 $e^{-i\omega t}$ 省略，$C_3$ 併入 $D$）：
> $$E_s = -\frac{D}{k_T}\frac{p\pi}{L}J_n'\left(k_Ts\right)\cos n\phi\sin\frac{p\pi z}{L},\qquad
> E_\phi = \frac{Dn}{k_T^2s}\frac{p\pi}{L}J_n\left(k_Ts\right)\sin n\phi\sin\frac{p\pi z}{L}$$
> $E_\phi \propto J_n\left(k_Ts\right)$，在 $s = b$ 為 $J_n\left(x_{n\ell}\right) = 0$ ✓。

**橫向磁場**（[▶ 40:04](https://youtu.be/hjJK2AAjGWw?t=2404)–[▶ 41:04](https://youtu.be/hjJK2AAjGWw?t=2464)）：式子稍微複雜，計算上要用平面極座標的梯度公式（電磁學（一）介紹過）。得出徑向分量時還有一個 $-n$ 的因子，應該把它和負號合併，負負得正，寫起來比較漂亮；$\phi$ 分量中的 $J_n'$ 是對裡面的 $k_Ts$ 微分。

> 以下**不是逐字稿內容**，是依 $\vec{B}_T = \frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_z\times\nabla_TE_z$（$\vec{e}_z\times\vec{e}_s = \vec{e}_\phi$、$\vec{e}_z\times\vec{e}_\phi = -\vec{e}_s$）補出的式子：
> $$B_s = \frac{i\omega\epsilon\mu Dn}{k_T^2s}J_n\left(k_Ts\right)\sin n\phi\cos\frac{p\pi z}{L},\qquad
> B_\phi = \frac{i\omega\epsilon\mu D}{k_T}J_n'\left(k_Ts\right)\cos n\phi\cos\frac{p\pi z}{L}$$

**Step 3：磁場邊界條件**（[▶ 41:04](https://youtu.be/hjJK2AAjGWw?t=2464)–[▶ 41:35](https://youtu.be/hjJK2AAjGWw?t=2495)）：養成好習慣，看磁場是否自動滿足邊界條件：垂直界面的分量——徑向分量在 $s = b$ 要為零；$B_s \propto J_n\left(k_Ts\right)$，$s = b$ 代進去是 $J_n$ 的第 $\ell$ 個零點，等於零，沒錯。

**Step 4：共振角頻率；改名 $p$**（[▶ 42:35](https://youtu.be/hjJK2AAjGWw?t=2555)–[▶ 44:39](https://youtu.be/hjJK2AAjGWw?t=2679)）：$\omega$ 是被定下來的：$\omega^2\epsilon\mu = k^2 = k_T^2 + k_z^2$。寫到這裡講者發現**兩個小 $l$ 搞混了**（$z$ 方向指標和 Bessel 零點序號），「這個不太好」，把 $z$ 方向指標改叫 $p$；$p$ 取 $1, 2, 3, \ldots$ 沒問題，能不能取 0 要仔細檢討：

$$
\boxed{\omega_{n\ell p} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\frac{x_{n\ell}^2}{b^2} + \frac{p^2\pi^2}{L^2}}}
$$

中空圓柱體共振腔的 TE 振動模交給學生練習（[▶ 42:05](https://youtu.be/hjJK2AAjGWw?t=2525)）。

> 以下**不是逐字稿內容**，是依長方體 $l = 0$ 的同一理由推論的：$p = 0$ 時 $E_z = DJ_n\left(k_Ts\right)\cos n\phi$ 不為零、$\vec{E}_T = 0$、$\vec{B}_T \ne 0$，邊界條件都滿足，所以 $p = 0$ 允許。$\mathrm{TM}_{010}$（$\omega = \frac{x_{01}}{b\sqrt{\epsilon\mu}} \approx \frac{2.405}{b\sqrt{\epsilon\mu}}$，與 $L$ 無關）就是常見的圓柱腔模式。

---

## 6. 驗證 Maxwell 方程時的提醒；下週預告

[▶ 42:05](https://youtu.be/hjJK2AAjGWw?t=2525)

**驗證 Maxwell 方程**（[▶ 42:05](https://youtu.be/hjJK2AAjGWw?t=2525)–[▶ 45:10](https://youtu.be/hjJK2AAjGWw?t=2710)）：TM 振動模還要通通檢查是否滿足四個 Maxwell 方程。注意：檢查 Faraday 定律或無自由源 Ampère 定律這種含 $\partial_t$ 的方程時，現在仍是單頻，$\partial_t \to -i\omega$；而這個 $\omega$ 是**被共振腔選出來的頻率**（$\omega_{mnl}$ 或 $\omega_{n\ell p}$），要代這個值。

**下週預告**（[▶ 45:45](https://youtu.be/hjJK2AAjGWw?t=2745)–[▶ 46:15](https://youtu.be/hjJK2AAjGWw?t=2775)）：共振腔還有一點小尾巴，下週一開始處理：管壁材料不可能是理想導體，是良導體，所以會有能量流失；下週快速複習怎麼估算。今天共振腔若有任何未盡事宜，下週上課補充。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 第一部曲 | $\left(\nabla_T^2 + k_T^2\right)W = 0$，$z$ 部分 $C_3\cos k_zz + D_3\sin k_zz$ | $\partial_z^2 = -k_z^2$ |
| 長方體 $E_z$ | $C_3\sin\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\cos\frac{l\pi z}{L_3}$ | 側牆 $E_z = 0$；端面 $E_x = E_y = 0$ ⇒ $D_3 = 0$ |
| 指標 | $m, n \ge 1$，$l \ge 0$ | $\cos 0 = 1$，$k_z$ 可為零 |
| 長方體 $\vec{E}_T$ | $\frac{1}{k_T^2}\partial_z\nabla_TE_z$ | 駐波公式（第 135 集） |
| 長方體 $\vec{B}_T$ | $\frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_z\times\nabla_TE_z$ | 外積使 $x$、$y$ 顛倒並多負號 |
| 長方體共振頻率 | $\omega_{mnl} = \frac{\pi}{\sqrt{\epsilon\mu}}\sqrt{\frac{m^2}{L_1^2} + \frac{n^2}{L_2^2} + \frac{l^2}{L_3^2}}$ | $k_x^2 + k_y^2 + k_z^2 = \omega^2\epsilon\mu$ |
| 圓柱體 $E_z$ | $DJ_n\left(\frac{x_{n\ell}}{b}s\right)\cos n\phi\cos\frac{p\pi z}{L}$ | $s = 0$ 不發散；$J_n\left(k_Tb\right) = 0$ |
| 圓柱體共振頻率 | $\omega_{n\ell p} = \frac{1}{\sqrt{\epsilon\mu}}\sqrt{\frac{x_{n\ell}^2}{b^2} + \frac{p^2\pi^2}{L^2}}$ | $l \to p$ 避免與 $\ell$ 撞名 |
| 邊界條件驗證 | $B_\perp$：$B_x\left(0, L_1\right)$、$B_y\left(0, L_2\right)$、$B_s\left(b\right)$ 為零 | 可用來抓錯 |
| 驗證 Maxwell | $\partial_t \to -i\omega$，$\omega$ 用共振頻率 | |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 良導體管壁的能量流失（共振腔版） | 第 137 集（共振腔的能量損耗） |
| TE 振動模（長方體、圓柱體） | 學生練習 |

---

## 附：本集一句話總結

> **共振腔沿用波導管三部曲，但 $z$ 部分是駐波 $C_3\cos k_zz + D_3\sin k_zz$：長方體 TM 振動模由側牆 $E_z = 0$ 與端面 $\vec{E}_T = 0$ 得 $E_z = C_3\sin\frac{m\pi x}{L_1}\sin\frac{n\pi y}{L_2}\cos\frac{l\pi z}{L_3}$（$l$ 可為零），共振頻率 $\omega_{mnl} \propto \sqrt{m^2/L_1^2 + n^2/L_2^2 + l^2/L_3^2}$；圓柱體 TM 振動模 $E_z = DJ_n\left(x_{n\ell}s/b\right)\cos n\phi\cos\frac{p\pi z}{L}$，共振頻率 $\omega_{n\ell p} \propto \sqrt{x_{n\ell}^2/b^2 + p^2\pi^2/L^2}$；頻率由腔的幾何與模式選定，邊界條件驗證可順便抓錯。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。另註：講者於 [第 137 集](137-energy-loss-in-resonant-cavities.md) 開場 `00:00–02:40` 補充釐清本集 `06:00–08:00` 矩形共振腔邊界條件板書：側牆上其餘的切向電場條件 $E_x, E_y$ 為自動成立，而 $D_3 = 0$ 與 $k_z = l\pi/L_3$ 乃由前後端面 $z = 0, L_3$ 上 $\left.E_x\right|_{z=0,L_3} = \left.E_y\right|_{z=0,L_3} = 0$ 導出。）

---

*筆記依據中興大學物理系「電磁學（三）」12-3 錄影逐字稿（whisper large-v3-turbo，46:28）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5 整理。*
