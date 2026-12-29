---
course: 理論力學（二）（中興大學物理系，林立）
episode: 92
lecture: 14-4（補充說明）
date: —
video: https://youtu.be/o0a_o6EXf6Y
notes: 課本 `Thornton & Marion` Ch. 11 §11.8 (pp. 441–443)
---

# 第 92 集 · 14-4：補充說明（角速度與歐拉角） [▶ 影片](https://youtu.be/o0a_o6EXf6Y)

← 上一集：[91](91-three-euler-angles-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[93](93-rigid-body-dynamics-prep.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 92 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（27:17，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.8, pp. 441–443
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler 角」聽成「Oiler 角／boiler 角／OEA 的腳」、「$\phi$」聽成「P／V／C」、「$\psi$」聽成「普系／PuC／普C」、「時變率」聽成「識變率／十變率」、「共時性」聽成「共識性」、「歷時性」聽成「歷史性」、「鉛直」聽成「牽直／遷直」、「倉促」聽成「參促／充促」、「算符」聽成「算幅」、「向量」聽成「項量／像樣／上量」、「一次微分」聽成「一次尾分」、「投影」聽成「曲線」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集補充說明上一集講得太快的式子 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$。老師說清楚三件事：這些變化率是**相對於慣性系**的；每一項指向哪裡、分量怎麼找；以及**為什麼可以直接相加**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 是相對於慣性系的變化率](#1-是相對於慣性系的變化率)
- [2. 三個角的物理意義](#2-三個角的物理意義)
- [3. 找體座標系的分量](#3-找體座標系的分量)
- [4. 習題：慣性系的分量](#4-習題慣性系的分量)
- [5. 為什麼可以相加](#5-為什麼可以相加)
- [6. 三轉是同時發生的](#6-三轉是同時發生的)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 相對於慣性系的變化率 | [▶ 00:35](https://youtu.be/o0a_o6EXf6Y?t=35) | Eq. (11.100) (p. 442) |
| 三個角的物理意義 | [▶ 03:43](https://youtu.be/o0a_o6EXf6Y?t=223) | Fig. 11-9 (p. 441) |
| 找體座標系的分量 | [▶ 09:42](https://youtu.be/o0a_o6EXf6Y?t=582) | Eqs. (11.101)–(11.102) (p. 443) |
| 習題：慣性系的分量 | [▶ 15:23](https://youtu.be/o0a_o6EXf6Y?t=923) | 課本習題 |
| 為什麼可以相加 | [▶ 16:24](https://youtu.be/o0a_o6EXf6Y?t=984) | 課本直接使用 (p. 442) |
| 三轉是同時發生的 | [▶ 24:14](https://youtu.be/o0a_o6EXf6Y?t=1454) | — |

> **符號**：同[第 90 集](90-three-euler-angles.md)。白系 $x_i{}'$ 是慣性系（或質心系），紅系 $x_i$ 是體座標系。白圓盤是 $x_1{}'$-$x_2{}'$ 平面，綠圓盤是 $x_1$-$x_2$ 平面，兩個圓盤夾角 $\theta$。

---

## 1. 是相對於慣性系的變化率

[▶ 00:35](https://youtu.be/o0a_o6EXf6Y?t=35)

$$
\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}
$$

- $\vec\omega$ 是剛體**相對於慣性系**的轉動角速度。
- 右邊的點都是 $\left(\frac{d}{dt}\right)_f$，也是相對於慣性系。

為什麼？因為三個 Euler 角，就是把白系（慣性系）轉到紅系（體座標系）的角度。它們的時變率，描述的就是剛體相對於慣性系的轉動。

---

## 2. 三個角的物理意義

[▶ 03:43](https://youtu.be/o0a_o6EXf6Y?t=223)

以後的例子，剛體的質量分布都有對稱軸，例如陀螺。把 $x_3$ 軸選在**對稱軸**上，並假設 $x_3{}'$ 是鉛直向上：

| 角 | 描述什麼 |
|---|---|
| $\theta$ | 對稱軸偏離鉛直方向多少 |
| $\phi$ | 對稱軸繞著鉛直方向**進動**（precession）多少 |
| $\psi$ | 剛體繞著自己的對稱軸轉多少 |

三項裡，只有 $\dot{\vec\psi}$ 沿著對稱軸。所以總的 $\vec\omega$ **不一定**沿著對稱軸 $x_3$。

---

## 3. 找體座標系的分量

[▶ 09:42](https://youtu.be/o0a_o6EXf6Y?t=582)

向量式不依賴座標系，但是可以寫成任何座標系的分量。先看體座標系：

**（a）** $\dot{\vec\psi}$ 最簡單。它沿著 $x_3$ 軸：

$$
\dot\psi_1 = 0, \qquad \dot\psi_2 = 0, \qquad \dot\psi_3 = \dot\psi
$$

**（b）** $\dot{\vec\theta}$ 沿著 $x_1{}''$ 軸。這個軸在綠圓盤裡，和 $x_1$ 軸的夾角是 $\psi$，沒有 $x_3$ 分量：

$$
\dot\theta_1 = \dot\theta\cos\psi, \qquad \dot\theta_2 = -\dot\theta\sin\psi, \qquad \dot\theta_3 = 0
$$

**（c）** $\dot{\vec\phi}$ 最複雜。它沿著 $x_3{}'$ 軸，和 $x_3$ 軸的夾角是 $\theta$：

- 沿 $x_3$ 軸的分量：$\dot\phi\cos\theta$。
- 在綠圓盤上的投影：長度是 $\dot\phi\sin\theta$，方向沿著 $x_2{}'''$ 軸。

為什麼是 $x_2{}'''$ 軸？第二轉是在一個鉛直面裡把圓盤「提上去」，$x_3{}'$、$x_3$、$x_2{}''$、$x_2{}'''$ 四個軸都在這個鉛直面裡。

再把這個投影分到 $x_1$ 和 $x_2$ 軸。$x_2{}'''$ 和 $x_2$ 的夾角是 $\psi$：

$$
\dot\phi_1 = \dot\phi\sin\theta\sin\psi, \qquad \dot\phi_2 = \dot\phi\sin\theta\cos\psi, \qquad \dot\phi_3 = \dot\phi\cos\theta
$$

> **黑板筆誤**：黑板寫「投影為 $x_3{}'''$ 軸」，應該是 $x_2{}'''$ 軸。$x_3{}'''$ 就是 $x_3$，和綠圓盤垂直，不可能是盤面上的投影。老師口頭講到這裡時，先說的是 $x_2{}'''$，是對的 [▶ 14:21](https://youtu.be/o0a_o6EXf6Y?t=861)。

三項加起來，就是第 91 集的結果，課本 Eq. (11.102) (p. 443)：

$$
\boxed{\begin{aligned}
\omega_1 &= \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi \\
\omega_2 &= \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi \\
\omega_3 &= \dot\phi\cos\theta + \dot\psi
\end{aligned}}
$$

---

## 4. 習題：慣性系的分量

[▶ 15:23](https://youtu.be/o0a_o6EXf6Y?t=923)

課本有一個習題：找 $\vec\omega$ 在**慣性系**（白系）的三個分量 $\omega_1{}', \omega_2{}', \omega_3{}'$。做法一樣，把三項分別投影到白系的軸上。老師留給大家練習。

> 以下**不是逐字稿內容**，是依同樣的方法推論的答案：
>
> - $\dot{\vec\phi}$ 沿著 $x_3{}'$ 軸：$\left(0,\ 0,\ \dot\phi\right)$。
> - $\dot{\vec\theta}$ 沿著 $x_1{}''$ 軸，在白圓盤裡，和 $x_1{}'$ 的夾角是 $\phi$：$\left(\dot\theta\cos\phi,\ \dot\theta\sin\phi,\ 0\right)$。
> - $\dot{\vec\psi}$ 沿著 $x_3$ 軸，和 $x_3{}'$ 的夾角是 $\theta$，在白圓盤的投影沿著 $-x_2{}''$ 方向：$\left(\dot\psi\sin\theta\sin\phi,\ -\dot\psi\sin\theta\cos\phi,\ \dot\psi\cos\theta\right)$。
>
> $$
> \begin{aligned}
> \omega_1{}' &= \dot\theta\cos\phi + \dot\psi\sin\theta\sin\phi \\
> \omega_2{}' &= \dot\theta\sin\phi - \dot\psi\sin\theta\cos\phi \\
> \omega_3{}' &= \dot\phi + \dot\psi\cos\theta
> \end{aligned}
> $$

---

## 5. 為什麼可以相加

[▶ 16:24](https://youtu.be/o0a_o6EXf6Y?t=984)

**先複習第 91 集的結論。** 有限角度的轉動，轉軸不同就不能交換順序。**無限小**角度的轉動，不管轉軸，都可以交換順序。$\Delta t \to 0$ 時，$\Delta\phi,\Delta\theta,\Delta\psi$ 都是無限小，所以順序沒關係。

**這次直接用向量式證明。** 任何一個轉動，角速度先寫成 $\vec\square$，可以填任何內容：

$$
\frac{d\vec r}{dt} = \vec\square\times\vec r \quad\Longrightarrow\quad \vec r\left(t + \Delta t\right) = \vec r\left(t\right) + \Delta t\;\vec\square\times\vec r\left(t\right) = \left(1 + \Delta t\;\vec\square\,\times\right)\vec r\left(t\right)
$$

把括號看成一個**算符**，作用在 $\vec r\left(t\right)$ 上。三轉按順序作用，第一轉寫在最右邊：

$$
\vec r\left(t + \Delta t\right) = \left(1 + \Delta t\;\dot{\vec\psi}\,\times\right)\left(1 + \Delta t\;\dot{\vec\theta}\,\times\right)\left(1 + \Delta t\;\dot{\vec\phi}\,\times\right)\vec r\left(t\right)
$$

一層一層算：

$$
\begin{aligned}
\vec r_\phi &= \vec r\left(t\right) + \Delta t\;\dot{\vec\phi}\times\vec r\left(t\right) \\
\vec r_\theta &= \vec r_\phi + \Delta t\;\dot{\vec\theta}\times\vec r_\phi \\
\vec r\left(t + \Delta t\right) &= \vec r_\theta + \Delta t\;\dot{\vec\psi}\times\vec r_\theta
\end{aligned}
$$

代回去，$\Delta t^2$ 和 $\Delta t^3$ 的項在 $\Delta t \to 0$ 時忽略，只留一次方：

$$
\vec r\left(t + \Delta t\right) = \vec r\left(t\right) + \Delta t\left(\dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}\right)\times\vec r\left(t\right)
$$

但是剛體只有一個總的角速度 $\vec\omega$：

$$
\vec r\left(t + \Delta t\right) = \vec r\left(t\right) + \Delta t\;\vec\omega\times\vec r\left(t\right)
$$

比較兩式：

$$
\boxed{\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}}
$$

---

## 6. 三轉是同時發生的

[▶ 24:14](https://youtu.be/o0a_o6EXf6Y?t=1454)

【口頭】「第一轉、第二轉、第三轉」聽起來像是一個接一個發生。**不是**。

- 三個 Euler 角的變化率，是**同一個時刻**的（共時性）。
- 這是一個**虛擬的分析**：把時間凍結，把總的轉動 $\vec\omega$ 拆成三份來看。實際上只有一個 $\vec\omega$。

如果誤以為每一轉各花 $\Delta t$，總共用了 $3\Delta t$，式子就會多出一個 $\frac13$，那是**錯的**。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 角速度的拆解 | $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$ | 忽略 $\Delta t^2$ 以上的項 |
| 變化率相對於誰 | 慣性系 $\left(\frac{d}{dt}\right)_f$ | Euler 角是紅系相對於白系的角度 |
| $\dot{\vec\phi}$ | 沿 $x_3{}'$ 軸，進動 | 在綠圓盤的投影沿 $x_2{}'''$ |
| $\dot{\vec\theta}$ | 沿 $x_1{}''$ 軸，偏離鉛直 | 在綠圓盤裡，和 $x_1$ 夾角 $\psi$ |
| $\dot{\vec\psi}$ | 沿 $x_3$ 軸，繞對稱軸轉 | 只有第三個分量 |
| 三轉的時間 | 同一個時刻 | 虛擬的分析，沒有 $\frac13$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 用 Euler 角寫 $\omega_1,\omega_2,\omega_3$ | 第 96、97 集：受外力矩的軸對稱剛體 |
| 進動、對稱軸 | 第 95 集：軸對稱自由剛體之運動 |
| 運動學結束 | 第 93 集：剛體動力學的準備知識 |

---

## 附：本集一句話總結

> **無限小的轉動可以直接相加，所以剛體的角速度，就是三個 Euler 角的變化率向量加起來。**

---

*筆記依據林立教授「理論力學（二）」14-4 錄影逐字稿（whisper large-v3-turbo，27:17）、黑板影格與 `Thornton & Marion`（5th ed.）§11.8 整理。*
