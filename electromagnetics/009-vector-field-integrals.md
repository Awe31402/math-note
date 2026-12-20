---
course: 電磁學（一）（中興大學物理系）
episode: 9
lecture: 電磁學（一）3-3 數學工具（純向量場的積分）
date: 2020-09-22（YouTube 上傳日）
video: https://youtu.be/yCv_8hdRGWc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.7（p. 22）、§1.3.1–1.3.3（pp. 24–30，Ex. 1.7–1.8）、Appendix A §A.6（p. 581）（PDF pp. 41, 43–49, 600）
---

# 第 9 集 · 電磁學（一）3-3：Laplacian 算符、線面體積分與梯度定理 [▶ 影片](https://youtu.be/yCv_8hdRGWc)

← 上一集：[008（旋度）](008-divergence-intuition-and-curl.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[010（散度旋度定理）](010-divergence-and-curl-theorems.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 9 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（53:03，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.7、§1.3.1–1.3.3（Ex. 1.7–1.8）、Appendix A §A.6（課本 pp. 22, 24–30, 581）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「旋度」常聽成「旋路／旋渡／旋律」，「Laplace 算符」聽成「拉克拉斯／拉帕斯／Lacroix／拉化算符」，「梯度」聽成「T 度／七度／提度」，「散度」聽成「閃度／傘度」，「$d\vec{A}$」聽成「底 A／DA」，「$d\vec{r}$」聽成「第二／ER」，「$dV$」聽成「devolume」，「$\phi$」聽成「C」，「對角線」聽成「最繞線／最角線」，「正立方體」聽成「正立方式／正義房子」，「微積分基本定理」聽成「微積分基本定義」，「互為反運算」聽成「互違反運算／互違反認算」。板書安靜空檔（`11:27–11:57`、`15:50–18:20`、`29:44–32:14`、`38:23–39:53`、`48:23–49:53`）出現的字幕組字樣與「豆腐」「混合」等為 whisper 靜音幻覺，正文一律略過。

> 這一集收尾微分算符並銜接向量場積分：開場先釐清同學對「旋度推導中 $d\vec{A}$ 取正或負方向」的疑問（右手定則讓兩個負號自然抵消）；接著定義純量場的 **Laplacian 算符 $\nabla^2 T \equiv \nabla\cdot\left(\nabla T\right)$**，推導一般正交座標系、直角與球座標的標準表達式；隨後透過三道經典例題（折線**線積分**、正立方體**面積分** Griffiths Ex. 1.7、三角柱**體積分** Griffiths Ex. 1.8）示範微元代入與積分上下限技巧；最後在一般正交座標系中直接證明**梯度定理**，點出它正是大一微積分基本定理的三維推廣。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場 Q&A：推導旋度時 $d\vec{A}$ 方向取反會改變公式嗎？](#1-開場-qa推導旋度時-dveca-方向取反會改變公式嗎)
- [2. 純量場的 Laplacian 算符 $\nabla^2 T$](#2-純量場的-laplacian-算符-nabla2-t)
  - [2.1 定義與一般正交座標系通式](#21-定義與一般正交座標系通式)
  - [2.2 直角座標系與球座標系標準式（含課堂習題）](#22-直角座標系與球座標系標準式含課堂習題)
- [3. 例題一：向量場的線積分（折線路徑）](#3-例題一向量場的線積分折線路徑)
- [4. 例題二：向量場的面積分（正立方體，Griffiths Ex. 1.7）](#4-例題二向量場的面積分正立方體griffiths-ex-17)
- [5. 例題三：純量場的體積分（三角柱，Griffiths Ex. 1.8）](#5-例題三純量場的體積分三角柱griffiths-ex-18)
- [6. 梯度定理（Fundamental Theorem for Gradients）](#6-梯度定理fundamental-theorem-for-gradients)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| Q&A：旋度推導中 $d\vec{A}$ 取 $+\vec{e}_{q_1}$ 與 $-\vec{e}_{q_1}$ 的等價性 | [▶ 00:00](https://youtu.be/yCv_8hdRGWc?t=0) | Appendix A §A.5（pp. 579–580） |
| 純量場的 Laplacian 算符 $\nabla^2 T$（通式、直角、球座標） | [▶ 02:06](https://youtu.be/yCv_8hdRGWc?t=126) | §1.2.7（p. 22）、App. A §A.6（p. 581） |
| 例題一：向量場沿三段折線的線積分 | [▶ 18:50](https://youtu.be/yCv_8hdRGWc?t=1130) | §1.3.1 (a)（pp. 24–26，類 Ex. 1.6） |
| 例題二：向量場在正立方體六面上的面積分 | [▶ 32:44](https://youtu.be/yCv_8hdRGWc?t=1964) | §1.3.1 (b) Ex. 1.7（pp. 26–27） |
| 例題三：純量場在三角柱上的體積分 | [▶ 40:23](https://youtu.be/yCv_8hdRGWc?t=2423) | §1.3.1 (c) Ex. 1.8（pp. 27–28） |
| 梯度定理與證明（微積分基本定理之三維推廣） | [▶ 47:25](https://youtu.be/yCv_8hdRGWc?t=2845) | §1.3.2–1.3.3（pp. 29–30，Eq. 1.55） |

---

## 1. 開場 Q&A：推導旋度時 $d\vec{A}$ 方向取反會改變公式嗎？

[▶ 00:00](https://youtu.be/yCv_8hdRGWc?t=0)

【Q&A】同學發問：上一節（第 8 集）在推導 $\left(\nabla \times \vec{V}\right)_1$ 時，為什麼選面積元 $d\vec{A}$ 沿著 $+\vec{e}_{q_1}$？難道不能選成 $-\vec{e}_{q_1}$ 嗎？

- **回答**：當然可以！無論選 $+\vec{e}_{q_1}$ 或 $-\vec{e}_{q_1}$，**推導出來的 $\left(\nabla \times \vec{V}\right)_1$ 表達式完全一樣**。
- **原因**：根據右手定則（right-hand rule），當你把法線方向 $d\vec{A}$ 反向（多一個負號），包圍 $d\vec{A}$ 的邊界封閉路徑積分 $\oint \vec{V}\cdot d\vec{r}$ 的繞行方向也同步反向（再多一個負號）。**兩個負號負負得正、剛好完全抵消**。
- **釐清兩個不可混淆的問題**（[▶ 03:12](https://youtu.be/yCv_8hdRGWc?t=192)）：
  1. **問題一（公式推導）**：推導旋度公式本身時，$d\vec{A}$ 選正或負方向都不會影響最終公式（還沒牽涉任何特定向量場）。
  2. **問題二（物理符號）**：一旦公式確立，針對某個**具體給定的逆時針旋轉向量場**套公式計算，它的旋度為正數（順時針為負數）。兩件事切勿混為一談。

---

## 2. 純量場的 Laplacian 算符 $\nabla^2 T$

[▶ 02:06](https://youtu.be/yCv_8hdRGWc?t=126)

### 2.1 定義與一般正交座標系通式

[▶ 05:43](https://youtu.be/yCv_8hdRGWc?t=343)

對任意純量場 $T\left(\vec{r}, t\right)$（無論靜場或時變場，從頭到尾同樣將時間 $t$ **暫時凍結**），**Laplacian 算符（Laplacian operator）** $\nabla^2$ 作用在 $T$ 上定義為「**先取梯度（變向量場），再取散度（變回純量場）**」：

$$
\nabla^2 T \equiv \nabla \cdot \left(\nabla T\right)
$$

因此 $\nabla^2 T$ 仍然是一個**純量場**。

**推導一般正交座標系通式**（直接套第 7 集的梯度與散度公式，[▶ 06:50](https://youtu.be/yCv_8hdRGWc?t=410)）：
1. 把 $\nabla T$ 視為散度公式中的向量場 $\vec{V}$，其三個分量由第 7 集已知為：
   $$
   \left(\nabla T\right)_1 = \frac{1}{h_1}\frac{\partial T}{\partial q_1},\qquad \left(\nabla T\right)_2 = \frac{1}{h_2}\frac{\partial T}{\partial q_2},\qquad \left(\nabla T\right)_3 = \frac{1}{h_3}\frac{\partial T}{\partial q_3}
   $$
2. 代入一般正交座標系散度通式 $\nabla\cdot\vec{V} = \dfrac{1}{h_1 h_2 h_3}\sum \dfrac{\partial}{\partial q_1}\left(h_2 h_3 V_1\right)$，直接得：
   $$
   \nabla^2 T = \frac{1}{h_1 h_2 h_3}\left[\frac{\partial}{\partial q_1}\left(\frac{h_2 h_3}{h_1}\frac{\partial T}{\partial q_1}\right) + \frac{\partial}{\partial q_2}\left(\frac{h_3 h_1}{h_2}\frac{\partial T}{\partial q_2}\right) + \frac{\partial}{\partial q_3}\left(\frac{h_1 h_2}{h_3}\frac{\partial T}{\partial q_3}\right)\right]
   $$

### 2.2 直角座標系與球座標系標準式（含課堂習題）

[▶ 08:51](https://youtu.be/yCv_8hdRGWc?t=531)

1. **三維直角座標系**（$h_x = h_y = h_z = 1$）：
   - 老師再次鼓勵採用**算符向右作用**的寫法：
     $$
     \nabla^2 T = \left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}\right) T
     $$

2. **三維球座標系**（$h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$，[▶ 10:33](https://youtu.be/yCv_8hdRGWc?t=633)）：
   - 先直接套通式：
     $$
     \nabla^2 T = \frac{1}{r^2\sin\theta}\left[\frac{\partial}{\partial r}\left(r^2\sin\theta\frac{\partial T}{\partial r}\right) + \frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial T}{\partial \theta}\right) + \frac{\partial}{\partial \phi}\left(\frac{1}{\sin\theta}\frac{\partial T}{\partial \phi}\right)\right]
     $$
   - **逐步提出常數化簡**（[▶ 11:57](https://youtu.be/yCv_8hdRGWc?t=717)）：
     - 第一項（對 $r$ 偏微）：$\sin\theta$ 為常數，提出與分母 $\sin\theta$ 消去 → $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial T}{\partial r}\right)$；
     - 第二項（對 $\theta$ 偏微）：$\sin\theta$ 是變數不可提出，保持 $\dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial T}{\partial \theta}\right)$；
     - 第三項（對 $\phi$ 偏微）：$\dfrac{1}{\sin\theta}$ 為常數，提出與分母 $\sin\theta$ 合併成 $\sin^2\theta$ → $\dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 T}{\partial \phi^2}$。
   - **球座標系 Laplacian 標準式**：
     $$
     \nabla^2 T = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial T}{\partial \theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 T}{\partial \phi^2}
     $$

3. **課堂習題（球座標徑向項的等價改寫）**（[▶ 13:58](https://youtu.be/yCv_8hdRGWc?t=838)）：
   - 老師指出球座標 Laplacian 的第一項在實際解題時常改寫成另一種等價形式，要求同學「硬算」證明兩者恆等。
   - > ⚠️ 待確認：[▶ 14:43](https://youtu.be/yCv_8hdRGWc?t=883) 逐字稿未唸出黑板上該等價改寫式。依球座標物理常用恆等式，應為 $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial T}{\partial r}\right) = \dfrac{1}{r}\dfrac{\partial^2\left(r T\right)}{\partial r^2}$。
   - > 以下**不是逐字稿內容**，是依上述推測式展開的驗證：
     > $$
     > \frac{1}{r}\frac{\partial^2\left(r T\right)}{\partial r^2} = \frac{1}{r}\frac{\partial}{\partial r}\left(T + r\frac{\partial T}{\partial r}\right) = \frac{1}{r}\left(2\frac{\partial T}{\partial r} + r\frac{\partial^2 T}{\partial r^2}\right) = \frac{2}{r}\frac{\partial T}{\partial r} + \frac{\partial^2 T}{\partial r^2} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T}{\partial r}\right)
     > $$

---

## 3. 例題一：向量場的線積分（折線路徑）

[▶ 18:50](https://youtu.be/yCv_8hdRGWc?t=1130)

**題目**：給定直角座標向量場
$$
\vec{V} = x^2\,\vec{e}_x - xz\,\vec{e}_y - y^2\,\vec{e}_z
$$
求沿著有向折線路徑 $L$：$\left(0,0,0\right) \xrightarrow{\text{(1)}} \left(1,0,0\right) \xrightarrow{\text{(2)}} \left(1,1,1\right) \xrightarrow{\text{(3)}} \left(0,1,0\right)$ 的線積分 $\displaystyle\int_L \vec{V}\cdot d\vec{r}$。

**解法**：因場與路徑以直角座標給出，沿用直角座標線段元 $d\vec{r} = dx\,\vec{e}_x + dy\,\vec{e}_y + dz\,\vec{e}_z$，並分三段計算：

1. **第一段**：$\left(0,0,0\right) \to \left(1,0,0\right)$（[▶ 20:54](https://youtu.be/yCv_8hdRGWc?t=1254)）
   - 沿 $x$ 軸移動，$y \equiv 0,\ z \equiv 0 \implies dy = 0,\ dz = 0$，故 $d\vec{r} = dx\,\vec{e}_x$。
   - 內積只挑出 $V_x = x^2$：
     $$
     \int_{\text{(1)}} \vec{V}\cdot d\vec{r} = \int_0^1 x^2\,dx
     $$
2. **第二段**：$\left(1,0,0\right) \to \left(1,1,1\right)$（[▶ 22:58](https://youtu.be/yCv_8hdRGWc?t=1378)）
   - 沿單位正立方體前面正方形的對角線移動：$x \equiv 1 \implies dx = 0$；且 $y = z$ 同步由 $0$ 增至 $1 \implies dy = dz$。
   - 故 $d\vec{r} = dy\,\vec{e}_y + dz\,\vec{e}_z = dy\left(\vec{e}_y + \vec{e}_z\right)$。
   - 與 $\vec{V}$ 取內積挑出 $V_y = -xz$ 與 $V_z = -y^2$，代入 $x = 1,\ z = y$（[▶ 24:33](https://youtu.be/yCv_8hdRGWc?t=1473)）：
     $$
     \int_{\text{(2)}} \vec{V}\cdot d\vec{r} = \int_0^1 \left(-xz\right)dy + \int_0^1 \left(-y^2\right)dy = -\int_0^1 y\,dy - \int_0^1 y^2\,dy
     $$
3. **第三段**：$\left(1,1,1\right) \to \left(0,1,0\right)$（[▶ 26:09](https://youtu.be/yCv_8hdRGWc?t=1569)）
   - 沿正立方體右面正方形的對角線移動：$y \equiv 1 \implies dy = 0$；且 $x = z$ 同步由 $1$ 減至 $0 \implies dx = dz$，故 $d\vec{r} = dx\left(\vec{e}_x + \vec{e}_z\right)$。
   - **關鍵提醒（上下限方向）**（[▶ 27:10](https://youtu.be/yCv_8hdRGWc?t=1630)）：若以 $x$ 為積分變數，**下限必為 $1$、上限必為 $0$**（$\int_1^0$），不可擅自顛倒上下限，否則路徑方向反轉會差一個負號！

> 以下**不是逐字稿內容**，是依上述三段積分式補完的數值結果：
> - 第一段：$\int_0^1 x^2\,dx = \dfrac{1}{3}$。
> - 第二段：$-\int_0^1 y\,dy - \int_0^1 y^2\,dy = -\dfrac{1}{2} - \dfrac{1}{3} = -\dfrac{5}{6}$。
> - 第三段：$\vec{V}\cdot d\vec{r} = \left(x^2 - y^2\right)dx = \left(x^2 - 1\right)dx$，故 $\int_1^0 \left(x^2 - 1\right)dx = \left[\dfrac{x^3}{3} - x\right]_1^0 = 0 - \left(\dfrac{1}{3} - 1\right) = \dfrac{2}{3}$。
> - 總線積分：$\dfrac{1}{3} - \dfrac{5}{6} + \dfrac{2}{3} = \dfrac{1}{6}$。

> 【Q&A】[▶ 27:45](https://youtu.be/yCv_8hdRGWc?t=1665) 同學對第二段黑板書寫較草的 $\vec{e}_y\cdot\vec{V}$ 與 $\vec{e}_z\cdot\vec{V}$ 提出確認，老師逐項重念一次並說明單位向量內積等於 $1$ 消去後的結果。

---

## 4. 例題二：向量場的面積分（正立方體，Griffiths Ex. 1.7）

[▶ 32:44](https://youtu.be/yCv_8hdRGWc?t=1964)

**題目**（Griffiths 4th Ed. Example 1.7, pp. 26–27）：給定向量場
$$
\vec{V} = 2xz\,\vec{e}_x + \left(x + 2\right)\vec{e}_y + y\left(z^2 - 3\right)\vec{e}_z
$$
求 $\vec{V}$ 在邊長為 $2$ 的正立方體（頂點自 $\left(0,0,0\right)$ 至 $\left(2,2,2\right)$）封閉六個面上的總面積分 $\displaystyle\oiint_S \vec{V}\cdot d\vec{A}$。

**解法要點與「前面」示範**：
1. **選座標系與外法線方向**：配合正立方體幾何形狀選直角座標系；6 個面（前、後、左、右、上、下）的面積元 $d\vec{A}$ 一律取相對於封閉體積的**外法線方向**（前 $+\vec{e}_x$、後 $-\vec{e}_x$、右 $+\vec{e}_y$、左 $-\vec{e}_y$、上 $+\vec{e}_z$、下 $-\vec{e}_z$）。
2. **示範「前面」（$x = 2$，$y \in \left[0,2\right],\ z \in \left[0,2\right]$）**（[▶ 34:48](https://youtu.be/yCv_8hdRGWc?t=2088)）：
   - 面積元 $d\vec{A} = dy\,dz\,\vec{e}_x$。
   - 與 $\vec{V}$ 取內積挑出 $V_x = 2xz$；因在整個前面上 $x$ 恆定等於 $2$，故 $2xz = 4z$：
     $$
     \iint_{\text{前面}} \vec{V}\cdot d\vec{A} = \int_0^2 \int_0^2 4z\,dy\,dz = 4\left(\int_0^2 dy\right)\left(\int_0^2 z\,dz\right) = 4 \cdot 2 \cdot 2 = 16
     $$
3. **其餘五面留作習題**：老師預告這題的總結果將來會用來驗證**散度定理（高斯定理）**。
   - 【課本補充】Griffiths Ex. 1.7（p. 27）僅積不包含底面的五個面得總通量 $16 + 0 + 12 - 12 + 4 = 20$；Problem 1.30（p. 28）補算底面（$z = 0$，外法線 $-\vec{e}_z$，通量 $= 12$），六面封閉總通量為 $32$。
4. **觀念強調（二重積分習慣）**（[▶ 36:21](https://youtu.be/yCv_8hdRGWc?t=2181)）：幾何上曲面的維數（自由度）是 $2$，面積元展開必含兩個微分元，因此面積分先天上是**二重積分**；老師建議養成寫兩個積分號 $\iint$ 的習慣以隨時提醒自己。

---

## 5. 例題三：純量場的體積分（三角柱，Griffiths Ex. 1.8）

[▶ 40:23](https://youtu.be/yCv_8hdRGWc?t=2423)

【口頭】電磁學應用中遇到的體積分絕大多數是**純量場的體積分**，偶爾會遇到向量場的體積分。

**題目**（Griffiths 4th Ed. Example 1.8, p. 28）：計算純量場 $T = xyz^2$ 在三維區域 $\Omega$ 上的體積分 $\displaystyle\iiint_\Omega T\,dV$，其中 $\Omega$ 是一個高為 $3$（$z \in \left[0, 3\right]$）、水平橫截面為兩股長各為 $1$ 之等腰直角三角形（位於 $xy$ 平面第一象限，斜邊方程式 $x + y = 1$）的三角柱。

**解法**：
1. 體積為三維區域，先天上是**三重積分**（建議寫三條積分號 $\iiint$），配合形狀選直角座標系 $dV = dx\,dy\,dz$。
2. **$z$ 方向獨立分離**（[▶ 42:28](https://youtu.be/yCv_8hdRGWc?t=2548)）：三角柱沿 $z$ 方向截面不變，$z$ 的積分上下限 $\left[0, 3\right]$ 與 $x, y$ 完全無關，可獨立積出：
   $$
   \int_0^3 z^2\,dz = \left[\frac{1}{3}z^3\right]_0^3 = \frac{1}{3}\cdot 27 = 9
   $$
3. **關鍵陷阱：$xy$ 三角形區域的積分上下限**（[▶ 43:30](https://youtu.be/yCv_8hdRGWc?t=2610)）：
   - 絕對**不可**寫成 $\int_0^1 dx \int_0^1 dy$——那積的是正方形而不是三角形！
   - $x$ 與 $y$ 地位平等，先積 $x$ 再積 $y$：固定一個 $y \in \left[0, 1\right]$ 時，由斜邊 $x + y = 1$ 可知 $x$ 只能從 $0$ 積到 **$1 - y$**。
4. **逐步計算**（[▶ 45:34](https://youtu.be/yCv_8hdRGWc?t=2734)）：
   $$
   \begin{aligned}
   \iiint_\Omega xyz^2\,dx\,dy\,dz
   &= \left(\int_0^3 z^2\,dz\right) \int_0^1 y \left(\int_0^{1-y} x\,dx\right) dy \\
   &= 9 \int_0^1 y \cdot \frac{1}{2}\left(1 - y\right)^2 dy
   \end{aligned}
   $$
   - 【課本補充】由 Griffiths Ex. 1.8（p. 28），後續積出 $\int_0^1 y\left(1-y\right)^2 dy = \int_0^1 \left(y - 2y^2 + y^3\right)dy = \frac{1}{2} - \frac{2}{3} + \frac{1}{4} = \frac{1}{12}$，故總結果為 $9 \cdot \frac{1}{2} \cdot \frac{1}{12} = \dfrac{3}{8}$。

---

## 6. 梯度定理（Fundamental Theorem for Gradients）

[▶ 47:25](https://youtu.be/yCv_8hdRGWc?t=2845)

> **梯度定理（Fundamental Theorem for Gradients）**
> 對任意純量場 $T$，其梯度向量場 $\nabla T$ 沿任意路徑自點 $a$ 到點 $b$ 的線積分，等於純量場在端點處的值相減（與路徑無關）：
> $$
> \int_a^b \nabla T \cdot d\vec{r} = T\left(b\right) - T\left(a\right)
> $$

**在一般正交座標系中的完整證明**（[▶ 50:23](https://youtu.be/yCv_8hdRGWc?t=3023)）：
1. 代入一般正交座標系的 $\nabla T$ 與 $d\vec{r}$：
   $$
   \nabla T \cdot d\vec{r} = \left(\frac{1}{h_1}\frac{\partial T}{\partial q_1}\,\vec{e}_{q_1} + \frac{1}{h_2}\frac{\partial T}{\partial q_2}\,\vec{e}_{q_2} + \frac{1}{h_3}\frac{\partial T}{\partial q_3}\,\vec{e}_{q_3}\right) \cdot \left(h_1\,dq_1\,\vec{e}_{q_1} + h_2\,dq_2\,\vec{e}_{q_2} + h_3\,dq_3\,\vec{e}_{q_3}\right)
   $$
2. 利用歸一正交性消去所有交叉項，分子分母的 $h_1, h_2, h_3$ 剛好兩兩消去，還原為 $T$ 的**全微分（exact differential）** $dT$：
   $$
   \nabla T \cdot d\vec{r} = \frac{\partial T}{\partial q_1}\,dq_1 + \frac{\partial T}{\partial q_2}\,dq_2 + \frac{\partial T}{\partial q_3}\,dq_3 = dT
   $$
3. 微分與積分互為反運算，積分即得端點值相減：
   $$
   \int_a^b \nabla T \cdot d\vec{r} = \int_a^b dT = T\left(b\right) - T\left(a\right) \qquad \square
   $$

**直覺定位**（[▶ 51:56](https://youtu.be/yCv_8hdRGWc?t=3116)）：大一微積分學過的一元函數**微積分基本定理** $\int_a^b \frac{df}{dx}\,dx = f\left(b\right) - f\left(a\right)$ 說穿了就是微分與積分互為反運算；**梯度定理正是微積分基本定理推廣到三元純量函數的版本**。（散度定理與旋度定理留待下週第 10 集講解。）

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步／注意事項 |
|---|---|---|
| **Laplacian 定義** | $\nabla^2 T \equiv \nabla \cdot \left(\nabla T\right)$ | 純量場 → 梯度 → 散度 → 純量場（凍結時間 $t$） |
| **一般正交座標 $\nabla^2 T$** | $\dfrac{1}{h_1 h_2 h_3}\left[\dfrac{\partial}{\partial q_1}\left(\dfrac{h_2 h_3}{h_1}\dfrac{\partial T}{\partial q_1}\right) + \dfrac{\partial}{\partial q_2}\left(\dfrac{h_3 h_1}{h_2}\dfrac{\partial T}{\partial q_2}\right) + \dfrac{\partial}{\partial q_3}\left(\dfrac{h_1 h_2}{h_3}\dfrac{\partial T}{\partial q_3}\right)\right]$ | 直接把 $\left(\nabla T\right)_i = \frac{1}{h_i}\frac{\partial T}{\partial q_i}$ 代入散度通式 |
| **直角座標 $\nabla^2 T$** | $\left(\dfrac{\partial^2}{\partial x^2} + \dfrac{\partial^2}{\partial y^2} + \dfrac{\partial^2}{\partial z^2}\right)T$ | $h_x = h_y = h_z = 1$ |
| **球座標 $\nabla^2 T$** | $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial T}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial T}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 T}{\partial \phi^2}$ | 對 $r$ 提 $\sin\theta$ 約分；對 $\phi$ 提 $1/\sin\theta$ 合併成 $\sin^2\theta$ |
| **積分實務要領** | 線積分 $\int$（1D，注意路徑上下限方向）；面積分 $\iint$（2D，封閉面取外法線）；體積分 $\iiint$（3D，非矩形區注意耦合上下限） | 三角柱 $x+y=1$ 須設 $x\in\left[0,1-y\right]$，不可寫 $\left[0,1\right]$ |
| **梯度定理** | $\displaystyle\int_a^b \nabla T \cdot d\vec{r} = T\left(b\right) - T\left(a\right)$ | 一般正交座標展開 $\nabla T\cdot d\vec{r} = dT$，微分與積分互為反運算 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 正立方體六面面積分（Ex. 1.7）與梯度定理 | 第 010 集（4-1 散度定理與旋度定理，直接拿本集 Ex. 1.7 驗證散度定理） |
| 球座標 Laplacian 標準式（與徑向等價改寫） | 第 034–044 集（Poisson 方程、Laplace 方程與球座標分離變數解） |
| 梯度定理（路徑無關性與端點差） | 第 019–021 集（靜電場保守性 $\vec{E} = -\nabla V$ 與電位差 $\Delta V = -\int_a^b \vec{E}\cdot d\vec{r}$） |

---

## 附：本集一句話總結

> **Laplacian $\nabla^2 T = \nabla\cdot\left(\nabla T\right)$ 串起梯度與散度成為電磁學偏微分方程的核心算符，而線、面、體積分的實務關鍵在於微元方向與耦合上下限，並由梯度定理揭開三大向量微積分基本定理的序幕。**

---

## ⚠️ 待確認清單

1. [▶ 14:43](https://youtu.be/yCv_8hdRGWc?t=883) 球座標 Laplacian 第一項的課堂習題改寫式在逐字稿中未口頭唸出，依標準物理教學推測為 $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial T}{\partial r}\right) = \dfrac{1}{r}\dfrac{\partial^2\left(r T\right)}{\partial r^2}$，需核對板書畫面確認。

---

*筆記依據中興大學物理系「電磁學（一）」3-3 錄影逐字稿（whisper large-v3-turbo，53:03）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.7、§1.3.1–1.3.3、Appendix A §A.6 整理。*
