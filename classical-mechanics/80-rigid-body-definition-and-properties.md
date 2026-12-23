---
course: 理論力學（二）（中興大學物理系，林立）
episode: 80
lecture: 11-2（剛體的定義與性質）
date: —
video: https://youtu.be/CkuKHOZAyT0
notes: 課本 `Thornton & Marion` Ch. 11 §11.1 (pp. 411–412)
---

# 第 80 集 · 11-2：剛體的定義與性質 [▶ 影片](https://youtu.be/CkuKHOZAyT0)

← 上一集：[79](79-proving-earth-rotation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[81](81-internal-kinetic-energy-of-rigid-body.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 80 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（33:53，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.1, pp. 411–412
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「第 $i$ 個」聽成「Di 的／DI 個」、「趨近於零」聽成「臨正／零正」、「質心」聽成「直心／直錫／直行」、「內勢能」聽成「內視能／續能」、「連心力」聽成「聯心力」、「$\vec r_i$」聽成「2i」、「$\Delta\vec r$」聽成「Δ2／delta2」、「轉動慣量」聽成「轉動灌量」、「主值」聽成「主持」、「Euler 角」聽成「OILER 腳」等。以下正文依黑板影格還原，不再逐處標註。

> **剛體**是運動時不會變形的物體。從這個定義可以證明三個性質：(1) 內勢能不變；(2) 所有粒子相對於剛體上某一點，都用**同一個角速度** $\vec\omega$ 轉動；(3) 換一個點當參考點，$\vec\omega$ **還是一樣**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 剛體的定義](#1-剛體的定義)
- [2. 性質一：內勢能不變](#2-性質一內勢能不變)
- [3. 性質二和性質三在說什麼](#3-性質二和性質三在說什麼)
- [4. 先說明：距離不變就是轉動](#4-先說明距離不變就是轉動)
- [5. 證明性質二：統一角速度](#5-證明性質二統一角速度)
- [6. 證明性質三：換參考點也一樣](#6-證明性質三換參考點也一樣)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 剛體的定義 | [▶ 00:30](https://youtu.be/CkuKHOZAyT0?t=30) | §11.1 (p. 411) |
| 性質一 | [▶ 03:11](https://youtu.be/CkuKHOZAyT0?t=191) | §11.1 沒有 |
| 性質二、三的內容 | [▶ 05:47](https://youtu.be/CkuKHOZAyT0?t=347) | §11.1 沒有證明 |
| 先說明：距離不變就是轉動 | [▶ 08:52](https://youtu.be/CkuKHOZAyT0?t=532) | — |
| 證明性質二 | [▶ 15:02](https://youtu.be/CkuKHOZAyT0?t=902) | — |
| 證明性質三 | [▶ 26:23](https://youtu.be/CkuKHOZAyT0?t=1583) | — |
| 預告剛體運動的內容 | [▶ 31:57](https://youtu.be/CkuKHOZAyT0?t=1917) | — |

---

## 1. 剛體的定義

[▶ 00:30](https://youtu.be/CkuKHOZAyT0?t=30)

**剛體（rigid body）**：運動過程中不會形變的物體。用數學寫：

$$
\boxed{\lvert\vec r_i - \vec r_j\rvert \ \text{與時間 } t \text{ 無關，對所有的 } i < j}
$$

這裡把剛體看成一個**點粒子系統**：把剛體切成無窮多小塊，每塊的體積趨近於零，就像一個點粒子。第 $i$ 個粒子的質量是 $m_i$，位置向量是 $\vec r_i$。

> 【課本補充】真正的剛體不存在，因為原子一直在振動，物體也會有彈性形變。但是很多時候這些變化很小，可以忽略 (p. 411)。

---

## 2. 性質一：內勢能不變

[▶ 03:11](https://youtu.be/CkuKHOZAyT0?t=191)

假設粒子之間的力是保守力，也是連心力。那麼勢能只和距離有關：

$$
U_{ij} = U_{ij}\left(\lvert\vec r_i - \vec r_j\rvert\right) = U_{ji}
$$

總的內勢能，每一對只算一次：

$$
U = \sum_{i<j}U_{ij} = \frac12\sum_{i\neq j}U_{ij}
$$

第二種寫法每一對算了兩次，所以乘 $\frac12$。

剛體的 $\lvert\vec r_i - \vec r_j\rvert$ 不變 $\Rightarrow$ 每個 $U_{ij}$ 不變 $\Rightarrow$

$$
\boxed{U = \text{常數}}
$$

**結果**：內勢能不變，所以總能量 $E$ 的變化，全部來自動能。

- $E$ 不守恆 $\Rightarrow$ 是動能不守恆。
- $E$ 守恆 $\Rightarrow$ 動能自己也守恆。

> 以下**不是逐字稿內容**，是推論的：這裡的 $E$ 要理解成「動能 + 內勢能」。如果還有外力的勢能，例如重力，就不能這樣說。剛體落下時，動能加重力勢能守恆，但動能自己會增加。

---

## 3. 性質二和性質三在說什麼

[▶ 05:47](https://youtu.be/CkuKHOZAyT0?t=347)

| 性質 | 內容 | 引出的觀念 |
|---|---|---|
| 二 | 在任一時刻，剛體所有的粒子，相對於剛體上某一點的運動，都是**同一個角速度** $\vec\omega$ 的轉動 | 體參考系 |
| 三 | 相對於剛體上**不同的點**，這個統一角速度是**相同的** | 體參考系的原點可以自由選 |

兩個性質不同：性質二是參考點固定，比較不同的**粒子**；性質三是比較不同的**參考點**。

「某一點」可以是質心，也可以不是。質心可能不在剛體的實體裡面，例如圓環。但它總是跟著剛體一起動，所以也可以當參考點。

---

## 4. 先說明：距離不變就是轉動

[▶ 08:52](https://youtu.be/CkuKHOZAyT0?t=532)

證明性質二之前，先說明一件事：

> 一個粒子，相對於某個參考點，如果在某個瞬間**距離不變**，$\frac{d}{dt}\lvert\vec r\rvert = 0$，那麼那個瞬間的運動一定可以寫成轉動：
>
> $$
> \frac{d\vec r}{dt} = \vec\omega\times\vec r
> $$

**看大小。** 在很短的 $\Delta t$ 裡，粒子從 $\vec r\left(t\right)$ 走到 $\vec r\left(t + \Delta t\right)$，繞著轉軸轉了 $\Delta\theta$。$\vec r$ 和轉軸的夾角是 $\alpha$，所以圓的半徑是 $\lvert\vec r\rvert\sin\alpha$。

$\Delta t \to 0$ 時，弧長等於位移的長度：

$$
\lvert\Delta\vec r\rvert = \lvert\vec r\rvert\sin\alpha\;\Delta\theta
$$

兩邊除以 $\Delta t$：

$$
\left\lvert\frac{d\vec r}{dt}\right\rvert = \lvert\vec r\rvert\sin\alpha\;\lvert\vec\omega\rvert = \lvert\vec\omega\times\vec r\rvert
$$

**看方向。** 用右手定則檢查，$\vec\omega\times\vec r$ 的方向就是 $\Delta\vec r$ 的方向。所以大小和方向都對。

**反過來驗證。** 兩邊和 $\vec r$ 取內積：

$$
\vec r\cdot\frac{d\vec r}{dt} = \vec r\cdot\left(\vec\omega\times\vec r\right) = 0
$$

右邊是零，因為三重積裡有兩個一樣的向量。左邊是 $\frac{d}{dt}\left(\frac12\lvert\vec r\rvert^2\right)$，所以 $\frac{d}{dt}\lvert\vec r\rvert = 0$。

也就是說，**只有距離不變，才能寫成轉動**。

---

## 5. 證明性質二：統一角速度

[▶ 15:02](https://youtu.be/CkuKHOZAyT0?t=902)

用剛體上某一點當原點。根據定義，有三個量不隨時間變：$\lvert\vec r_i\rvert$、$\lvert\vec r_j\rvert$、$\lvert\vec r_i - \vec r_j\rvert$。

**第 1 步：用兩粒子的距離不變。** 在 $\Delta t \to 0$ 的時段裡，$\vec r_i \to \vec r_i + \Delta\vec r_i$，$\vec r_j \to \vec r_j + \Delta\vec r_j$。距離不變，兩邊平方：

$$
\lvert\vec r_i - \vec r_j\rvert^2 = \lvert\left(\vec r_i - \vec r_j\right) + \left(\Delta\vec r_i - \Delta\vec r_j\right)\rvert^2
$$

右邊展開，忽略 $\Delta\vec r$ 的二次方項：

$$
\lvert\vec r_i - \vec r_j\rvert^2 = \lvert\vec r_i - \vec r_j\rvert^2 + 2\left(\vec r_i - \vec r_j\right)\cdot\left(\Delta\vec r_i - \Delta\vec r_j\right)
$$

消去相同的項：

$$
\vec r_i\cdot\Delta\vec r_i + \vec r_j\cdot\Delta\vec r_j - \vec r_i\cdot\Delta\vec r_j - \vec r_j\cdot\Delta\vec r_i = 0
$$

**第 2 步：每個粒子各自是轉動。** $\lvert\vec r_i\rvert$ 和 $\lvert\vec r_j\rvert$ 不變，由第 4 節：

$$
\Delta\vec r_i = \Delta t\;\vec\omega_i\times\vec r_i, \qquad \Delta\vec r_j = \Delta t\;\vec\omega_j\times\vec r_j
$$

代入，消去 $\Delta t$：

$$
\underbrace{\vec r_i\cdot\left(\vec\omega_i\times\vec r_i\right)}_{0} + \underbrace{\vec r_j\cdot\left(\vec\omega_j\times\vec r_j\right)}_{0} - \vec r_i\cdot\left(\vec\omega_j\times\vec r_j\right) - \vec r_j\cdot\left(\vec\omega_i\times\vec r_i\right) = 0
$$

**第 3 步：循環排列。** 三重積循環排列，值不變：

$$
\vec r_i\cdot\left(\vec\omega_j\times\vec r_j\right) = \vec\omega_j\cdot\left(\vec r_j\times\vec r_i\right) = -\vec\omega_j\cdot\left(\vec r_i\times\vec r_j\right)
$$

$$
\vec r_j\cdot\left(\vec\omega_i\times\vec r_i\right) = \vec\omega_i\cdot\left(\vec r_i\times\vec r_j\right)
$$

兩個加起來是零：

$$
\boxed{\left(\vec\omega_i - \vec\omega_j\right)\cdot\left(\vec r_i\times\vec r_j\right) = 0 \quad\text{對所有的 } i < j}
$$

**第 4 步：三種可能。**

| 可能 | 老師的判斷 |
|---|---|
| $\vec r_i\times\vec r_j = 0$ | 不可能對所有的 $i < j$ 都成立 |
| $\left(\vec\omega_i - \vec\omega_j\right) \perp \left(\vec r_i\times\vec r_j\right)$ | 不可能對所有的 $i < j$ 都成立 |
| $\vec\omega_i = \vec\omega_j$ | 只剩這個 |

所以角標可以拿掉，有一個**統一角速度** $\vec\omega$：

$$
\boxed{\vec\omega_i = \vec\omega_j = \vec\omega}
$$

> 以下**不是逐字稿內容**，是推論的：第二種可能其實要多說一句。
>
> $\vec\omega_i$ 本來就**不是唯一的**。把它加上一段平行於 $\vec r_i$ 的向量，速度不會變，因為 $\vec r_i\times\vec r_i = 0$：
>
> $$
> \left(\vec\omega_i + c_i\vec r_i\right)\times\vec r_i = \vec\omega_i\times\vec r_i
> $$
>
> 所以，如果每個粒子各自加上不同的 $c_i\vec r_i$，方框的式子還是全部成立，但是 $\vec\omega_i \neq \vec\omega_j$。
>
> 性質二的準確意思是：**可以選到**一個共同的 $\vec\omega$，讓每個粒子都滿足 $\frac{d\vec r_i}{dt} = \vec\omega\times\vec r_i$。結論沒有變。

**引出的觀念：體參考系（body frame）。** 它跟剛體黏在一起，隨剛體轉動，像雙胞胎一樣。它就是第 10 章的**轉動參考系**。

> 【課本補充】課本第 11 章也改用 body system 這個名稱，代替第 10 章的 rotating system (p. 412)。

---

## 6. 證明性質三：換參考點也一樣

[▶ 26:23](https://youtu.be/CkuKHOZAyT0?t=1583)

先用 $O$ 點當參考點。由性質二，有統一角速度 $\vec\omega$。任一粒子 $\vec r$，和剛體上另一點 $P$ 的 $\vec r_p$，都滿足

$$
\frac{d\vec r}{dt} = \vec\omega\times\vec r, \qquad \frac{d\vec r_p}{dt} = \vec\omega\times\vec r_p
$$

現在改用 $P$ 當參考點。粒子相對於 $P$ 的位置是（黑板用草寫的 $r$）

$$
\vec{\mathcal r} \equiv \vec r - \vec r_p
$$

微分：

$$
\frac{d\vec{\mathcal r}}{dt} = \frac{d\vec r}{dt} - \frac{d\vec r_p}{dt} = \vec\omega\times\vec r - \vec\omega\times\vec r_p = \vec\omega\times\left(\vec r - \vec r_p\right)
$$

$$
\boxed{\frac{d\vec{\mathcal r}}{dt} = \vec\omega\times\vec{\mathcal r}}
$$

相對於 $P$ 的轉動，用的是**同一個** $\vec\omega$，大小和方向都一樣。

**結果**：體參考系的原點，可以選在剛體上的任何一點。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 剛體 | $\lvert\vec r_i - \vec r_j\rvert$ 與 $t$ 無關 | 看成點粒子系統 |
| 性質一 | $U = \sum_{i<j}U_{ij}$ 不變 | $U_{ij}$ 只和距離有關 |
| 距離不變 | $\frac{d\vec r}{dt} = \vec\omega\times\vec r$ | 和 $\vec r$ 取內積得零 |
| 性質二 | 所有粒子有統一角速度 $\vec\omega$ | $\left(\vec\omega_i - \vec\omega_j\right)\cdot\left(\vec r_i\times\vec r_j\right) = 0$ |
| 性質三 | 換參考點，$\vec\omega$ 不變 | 兩式相減，提出 $\vec\omega$ |
| 體參考系 | 和剛體黏在一起轉的參考系 | 就是第 10 章的轉動參考系 |

---

## 8. 與後續集數的連結

老師預告的內容 [▶ 31:57](https://youtu.be/CkuKHOZAyT0?t=1917)：

| 部分 | 內容 |
|---|---|
| 運動學 | 總動能與**內動能**（第 81 集）、總角動量與**內角動量**（第 82 集）、轉動慣量（二階張量）、主值與主軸、三個 Euler 角 |
| 動力學 | 注意事項、一般的運動方程、三個例題 |

---

## 附：本集一句話總結

> **剛體不變形，所以在每個瞬間，整個剛體只有一個角速度 $\vec\omega$，不管用剛體上哪一點當參考點都一樣。**

---

*筆記依據林立教授「理論力學（二）」11-2 錄影逐字稿（whisper large-v3-turbo，33:53）、黑板影格與 `Thornton & Marion`（5th ed.）§11.1 整理。*
