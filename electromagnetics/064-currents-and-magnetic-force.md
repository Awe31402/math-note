---
course: 電磁學（二）（中興大學物理系）
episode: 64
lecture: 電磁學（二）5-3 電流與磁力
date: 2021-03-25（YouTube 上傳日）
video: https://youtu.be/_XFAG-hzPfc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2–§5.1.3（pp. 212–222）
---

# 第 64 集 · 電磁學（二）5-3：體電流密度、穩恒電流、三種電流之積分關聯與電流在外加磁場中的磁力 [▶ 影片](https://youtu.be/_XFAG-hzPfc)

← 上一集：[063（介質的受力）](063-force-on-dielectrics-and-electric-current.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[065（點電荷在外加磁場中的運動）](065-charged-particle-motion-in-magnetic-field.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 64 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（50:22，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2–§5.1.3（SI 單位制）

---

## 本集概要

1. **體電流密度 $\vec{J} = \rho\vec{v}$ 的定義與推導**：延續第 63 集線電流與面電流之架構，以垂直於 $\vec{v}$ 的無窮小微面元 $\Delta a_\perp \to \left(0^+\right)^2$ 定義 $\vec{J}$ 的強度並推得 $\vec{J} = \rho\vec{v}$（強調負電荷流動時與 $\vec{v}$ 反平行，符號嚴謹修正詳見第 65 集 §1）。
2. **穩恒電流（Steady Current）的物理本質**：從電荷守恆連續方程式 $\nabla\cdot\vec{J} + \frac{\partial\rho}{\partial t} = 0$ 出發，闡明穩恒電流意指「流動同時不改變空間電荷密度分布」（$\nabla\cdot\vec{J} = 0$，任意點流入量等於流出量）；推論穩恒線電流強度 $I$ 與空間位置及時間皆無關，並拋出二維面散度與一維線散度之思考題。
3. **三種電流之間的積分關聯**：推導面電流轉線電流 $I = \int \vec{K}\cdot d\vec{\ell}$（透過學生提問釐清特殊線段向量 $d\vec{\ell}$ 須同時垂直線段本身**且位於該電流曲面內**）與體電流轉線電流 $I = \int_S \vec{J}\cdot d\vec{a}$。
4. **線、面、體電流在外加磁場中的磁力**：由羅倫茲磁力 $\vec{F}_m = q\left(\vec{v}\times\vec{B}\right)$（對靜場與時變場皆成立）結合線性疊加與無窮細分，依序推得穩恒線電流 $\vec{F}_m = I\int d\vec{r}\times\vec{B}$、面電流 $\vec{F}_m = \int \left(\vec{K}\times\vec{B}\right) da$、體電流 $\vec{F}_m = \int \left(\vec{J}\times\vec{B}\right) d^3 r$，並警示研究靜磁問題前務必檢核 $\nabla\cdot\vec{J} = 0$（如同靜電須檢核 $\nabla\times\vec{E} = \vec{0}$）。

---

## 1. 體電流密度 $\vec{J}$ 的定義與表達式

[▶ 00:00](https://youtu.be/_XFAG-hzPfc?t=0) 對應 Griffiths §5.1.3（pp. 220–221）。

- **方向**：與電荷瞬時流動速度 $\vec{v}$ **平行**（若 $\rho > 0$ 同向，若 $\rho < 0$ 則反平行；故先前口語之「正平行」須去掉「正」字）。
- **強度定義**：每單位時段內、沿 $\vec{v}$ 方向通過一個**與 $\vec{v}$ 垂直且面積無窮小**（$\Delta a_\perp \to \left(0^+\right)^2$）之微面元的「每單位面積」總淨電量。
  - **為何面積必須無窮小？** 因為體電流在三維空間各點的流動方向可以處處不同，處處與 $\vec{J}$ 垂直的幾何對象是一張曲面，僅在每一點的無窮小鄰域內才能取平面微元 $\Delta a_\perp$ 與 $\vec{v}$ 嚴格垂直。
- **推導** [▶ 02:36](https://youtu.be/_XFAG-hzPfc?t=156)：
  在極短時段 $\Delta t$ 內，體積為 $\left(\left|\vec{v}\right|\Delta t\right)\Delta a_\perp$ 之小長方體內的電荷全部流過 $\Delta a_\perp$，總電量為 $\Delta q = \rho\left|\vec{v}\right|\Delta t\,\Delta a_\perp$。除以 $\Delta t$ 與 $\Delta a_\perp$ 並納入方向（符號嚴謹寫法見 [第 65 集](065-charged-particle-motion-in-magnetic-field.md) §1 勘誤修正）：
  $$\vec{J} = \rho\vec{v}$$
- **一般時變情形** [▶ 04:14](https://youtu.be/_XFAG-hzPfc?t=254)：在非靜磁的一般情形下，$\lambda, \sigma, \rho$ 與 $\vec{v}$ 皆可同時是空間座標 $\vec{r}$ 與時間 $t$ 的函數。

---

## 2. 穩恒電流（Steady Current）

[▶ 05:16](https://youtu.be/_XFAG-hzPfc?t=316) 對應 Griffiths §5.2.1（pp. 223–224）。

### 2.1 由電荷守恆定律定義穩恒體電流

由上學期推導之電荷守恆連續方程式（continuity equation）：
$$\nabla\cdot\vec{J} + \frac{\partial\rho}{\partial t} = 0$$

- **穩恒電流定義**：電流在流動的同時，**不改變空間各點的電荷密度分布**，即 $\frac{\partial\rho}{\partial t} = 0$，等價於：
  $$\nabla\cdot\vec{J} = 0 \quad \Longleftrightarrow \quad \oint_{\partial\Omega} \vec{J}\cdot d\vec{a} = 0 \qquad \left(\forall \text{區域 }\Omega\right)$$
- **直觀意義** [▶ 06:22](https://youtu.be/_XFAG-hzPfc?t=382)：在任意時刻、對任意區域 $\Omega$（乃至將 $\Omega$ 縮至體積 $\left(0^+\right)^3$ 包圍單一點），流進的總電量與流出的總電量恰好正負抵消，使該點電荷密度維持恆定。

### 2.2 穩恒線電流與穩恒面電流

1. **穩恒線電流** [▶ 08:28](https://youtu.be/_XFAG-hzPfc?t=508)：沿電流曲線任取長度為 $0^+$ 的微線段，流進與流出的電流大小必須相等，否則該微段內電荷總量將隨時間變化。因此對穩恒線電流而言，電流強度 $I$ 既不是空間座標 $\vec{r}$ 的函數，也不是時間 $t$ 的函數（沿導線處處為常數）。
2. **穩恒面電流與高／低維散度思考題** [▶ 10:38](https://youtu.be/_XFAG-hzPfc?t=638)：對曲面上任一無窮小面積元 $\left(0^+\right)^2$，穩恒面電流要求其內部總電量不隨時間改變。講者留給學生思考：能否將三維散度 $\nabla\cdot\vec{J} = 0$ 的概念推廣到二維曲面的「二維散度 $= 0$」（描述穩恒面電流 $\vec{K}$），乃至一維曲線的「一維散度 $= 0$」（還原穩恒線電流 $I$ 為常數）？

---

## 3. 線電流 $I$ 與面電流 $\vec{K}$、體電流 $\vec{J}$ 之積分關聯

### 3.1 面電流 $\vec{K}$ 積分為線電流 $I$

[▶ 15:14](https://youtu.be/_XFAG-hzPfc?t=914)

- 若曲面上取一長度為 $d\ell_\perp$ 且與該處 $\vec{K}$ 垂直的微線段，通過之微電流為 $dI = \left|\vec{K}\right| d\ell_\perp$。
- 若曲面上任意取一未與 $\vec{K}$ 垂直的斜向微線段（長度 $d\ell$），須先投影出垂直於 $\vec{K}$ 的有效寬度 $d\ell_\perp = d\ell \cos\theta$。為了寫成內積形式，刻意將微線段定義為向量 $d\vec{\ell}$，則：
  $$dI = \vec{K}\cdot d\vec{\ell} \implies I = \int \vec{K}\cdot d\vec{\ell}$$
- **特殊向量 $d\vec{\ell}$ 的方向約定（課堂問答修正）** [▶ 18:00](https://youtu.be/_XFAG-hzPfc?t=1080) [▶ 21:39](https://youtu.be/_XFAG-hzPfc?t=1299)：
  - 此處 $d\vec{\ell}$ 的方向**並非**沿線段本身，而是與線段本身**垂直**；
  - 經台下學生敏銳指正：空間中與線段垂直的方向有一整圈（包含穿出黑板面的方向），因此必須額外規定 **$d\vec{\ell}$ 必須同時位於該電流所在的曲面內**（且在平面內兩個反方向中擇一選定正向）。

### 3.2 體電流 $\vec{J}$ 積分為線電流 $I$

[▶ 24:38](https://youtu.be/_XFAG-hzPfc?t=1478) 若在三維空間任意選一微面元 $da$（面法向量 $d\vec{a}$ 與 $\vec{J}$ 夾角 $\theta$），則垂直於 $\vec{J}$ 的有效截面積為 $da_\perp = da \cos\theta$，故流過任意曲面 $S$ 的總電流為：

$$dI = \left|\vec{J}\right| da_\perp = \left|\vec{J}\right| da \cos\theta = \vec{J}\cdot d\vec{a} \implies I = \int_S \vec{J}\cdot d\vec{a}$$

---

## 4. 電流在外加磁場中所受的磁力

[▶ 27:41](https://youtu.be/_XFAG-hzPfc?t=1661) 出發點為電磁學理論基礎第五式——**羅倫茲力公式**之磁力項（講者再次強調四條馬克士威方程與羅倫茲力公式於靜場與時變場**永遠成立**）：

$$\vec{F}_m = q\left(\vec{v} \times \vec{B}\right)$$

運用電磁學理論的**線性疊加原理**，將連續電流作無窮細微分割，視每個微元為點電荷後逐一積分加總：

### 4.1 線電流受力（一般三維空間曲線）

[▶ 29:52](https://youtu.be/_XFAG-hzPfc?t=1792) 導線一般可於三維空間中任意彎繞，未必共面。將曲線細分為無窮多段長度 $\left|d\vec{r}\right| \to 0^+$ 之微元，每段帶電量 $dq = \lambda\left|d\vec{r}\right|$：

- **最一般（時變）情形**：$d\vec{F}_m = \lambda\left(\vec{r}, t\right)\left|d\vec{r}\right|\left[\vec{v}\left(\vec{r}, t\right)\times\vec{B}\left(\vec{r}, t\right)\right]$。
- **靜磁（穩恒電流）情形**：$\vec{I}\left(\vec{r}\right) = \lambda\left(\vec{r}\right)\vec{v}\left(\vec{r}\right)$ 的強度 $I \equiv \left|\vec{I}\right|$ 與 $\vec{r}, t$ 無關（$\lambda, \vec{v}$ 各自可隨 $\vec{r}$ 變，但乘積強度為常數），且微位移向量 $d\vec{r}$ 沿曲線切線方向與 $\vec{I}$ 同向，故有兩種等價寫法：
  $$\vec{F}_m = \int \left[\vec{I}\left(\vec{r}\right) \times \vec{B}\left(\vec{r}\right)\right] \left|d\vec{r}\right| = I \int d\vec{r} \times \vec{B}\left(\vec{r}\right)$$
- **兩個課後思考題** [▶ 36:49](https://youtu.be/_XFAG-hzPfc?t=2209)：
  1. 若外加靜磁場 $\vec{B}$ 進一步為均勻常向量，上式將化簡為何？（回歸高中物理公式 $\vec{F}_m = I\vec{L}\times\vec{B}$。）
  2. 既然穩恒線電流的純量強度 $I$ 可提出積分號外，請問**向量** $\vec{I}\times$ 能否從 $\int \left[\vec{I}\left(\vec{r}\right)\times\vec{B}\left(\vec{r}\right)\right]\left|d\vec{r}\right|$ 提出積分號外？（提示：彎曲導線上 $\vec{I}\left(\vec{r}\right)$ 的方向隨 $\vec{r}$ 改變！）

### 4.2 面電流受力

[▶ 38:09](https://youtu.be/_XFAG-hzPfc?t=2289) 將曲面細分為無窮多塊面積 $da \to \left(0^+\right)^2$ 之微面元，每塊帶電量 $dq = \sigma\,da$。於靜磁（穩恒面電流 $\vec{K}\left(\vec{r}\right) = \sigma\vec{v}$、靜磁場 $\vec{B}\left(\vec{r}\right)$）情形下：

$$\vec{F}_m = \int \left[\vec{K}\left(\vec{r}\right) \times \vec{B}\left(\vec{r}\right)\right] da$$

### 4.3 體電流受力與靜磁自洽性警覺

[▶ 42:56](https://youtu.be/_XFAG-hzPfc?t=2576) 將三維體區域細分為無窮多塊體積 $d^3 r \to \left(0^+\right)^3$ 之微體積元，每塊帶電量 $dq = \rho\,d^3 r$。於靜磁（穩恒體電流 $\vec{J}\left(\vec{r}\right) = \rho\vec{v}$ 且 $\nabla\cdot\vec{J} = 0$、靜磁場 $\vec{B}\left(\vec{r}\right)$）情形下：

$$\vec{F}_m = \int \left[\vec{J}\left(\vec{r}\right) \times \vec{B}\left(\vec{r}\right)\right] d^3 r$$

> **重要方法論提醒** [▶ 45:59](https://youtu.be/_XFAG-hzPfc?t=2759)：研究靜電問題時，須時時檢核所給電場是否滿足 $\nabla\times\vec{E} = \vec{0}$；同樣地，進入第五章研究靜磁問題時，務必先檢查所給電流密度是否滿足穩恒條件 **$\nabla\cdot\vec{J} = 0$**——若未檢查便將非穩恒電流強套靜磁理論，推演到最後必將出現自相矛盾！

---

## 本集重點小結

| 電流形態 | 定義表達式 | 穩恒條件 | 總電流 $I$ 關聯 | 外加靜磁場受力 $\vec{F}_m$ |
| :--- | :---: | :--- | :---: | :---: |
| **線電流** | $\vec{I} = \lambda\vec{v}$ | 強度 $I$ 與 $\vec{r}, t$ 無關 | $I$ | $I\int d\vec{r}\times\vec{B}\left(\vec{r}\right)$ |
| **面電流** | $\vec{K} = \sigma\vec{v}$ | 任意微面元淨電荷不變 | $I = \int \vec{K}\cdot d\vec{\ell}$（$d\vec{\ell}$ 垂直線段且在面內） | $\int \left[\vec{K}\left(\vec{r}\right)\times\vec{B}\left(\vec{r}\right)\right] da$ |
| **體電流** | $\vec{J} = \rho\vec{v}$ | $\nabla\cdot\vec{J} = 0$ | $I = \int_S \vec{J}\cdot d\vec{a}$ | $\int \left[\vec{J}\left(\vec{r}\right)\times\vec{B}\left(\vec{r}\right)\right] d^3 r$ |
