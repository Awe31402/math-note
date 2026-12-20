---
course: 電磁學（二）（中興大學物理系）
episode: 68
lecture: 電磁學（二）7-1 靜磁學的理論基礎(續)
date: 2021-04-15（YouTube 上傳日）
video: https://youtu.be/WU2dL5b-qo0
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.2–§5.3.3（pp. 232–234）
---

# 第 68 集 · 電磁學（二）7-1：完成 $\nabla\times\vec{B}=\mu_0\vec{J}$ 證明、穩恒互洽與馬克士威修正項線索、另類泊松式與第三種說法（積分形式）[▶ 影片](https://youtu.be/WU2dL5b-qo0)

← 上一集：[067（靜磁學的理論基礎）](067-foundations-of-magnetostatics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[069（靜磁學的理論基礎(再續)）](069-foundations-of-magnetostatics-3.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 68 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（56:10，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.2–§5.3.3（SI 單位制）

---

## 本集概要

1. **勘誤修正（第 67 集線電流畢奧—沙伐式）**：修正第 67 集 09:00–13:00 板書漏寫線電流向量箭號之處，補上 $\vec{I}\left|d\vec{r}'\right| = I\,d\vec{r}'$ 的方向轉移步驟。
2. **完成「說法一 $\to$ 說法二」：嚴格證明 $\nabla\times\vec{B} = \mu_0\vec{J}$ 的第一項積分為零**：將積分區域自電流分布區 $\Omega$ 擴充至嚴格包含它的區域 $\bar{\Omega}$（使邊界 $\partial\bar{\Omega}$ 上 $\vec{J}=\vec{0}$）；於直角座標系下換成對源點偏導 $\nabla'$、逆用乘積法則（「化簡反成化繁」）、靠穩恒條件 $\nabla'\cdot\vec{J} = 0$ 消去三項，再以散度定理化為 $\partial\bar{\Omega}$ 上之面積分而精確歸零。
3. **說法二深入剖析：穩恒互洽性與馬克士威修正項（位移電流）的線索**：闡明 $\nabla\times\vec{B} = \mu_0\vec{J}$（及畢奧—沙伐定律）與 $\nabla\cdot\vec{J} = 0$ 互洽；若 $\vec{J}$ 非穩恒（$\nabla\cdot\vec{J} \neq 0$），等號右側**必然**須補入修正項以恢復散度為零——這正是馬克士威歷史性貢獻與電磁波預測的起點。
4. **附錄（另類方程式）**：對 $\nabla\times\vec{B} = \mu_0\vec{J}$ 再取旋度並用 $\nabla\cdot\vec{B} = 0$ 得 $\nabla^2\vec{B} = -\mu_0\left(\nabla\times\vec{J}\right)$；純由直角分量與泊松方程的數學同構得出另類積分式 $\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\nabla'\times\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$，留作習題驗證與畢奧—沙伐定律等價。
5. **第三種說法（積分形式）**：透過散度定理與旋度定理（斯托克斯定理），快速推導磁高斯定律與安培定律的積分形式 $\oint_{\partial\Omega}\vec{B}\cdot d\vec{a} = 0$ 與 $\oint_L \vec{B}\cdot d\vec{\ell} = \mu_0 I_S$（$S$ 與 $L$ 方向由右手定則聯繫），並示範抓緊「區域／曲面任意」完成反向推回。

---

## 1. 勘誤修正（第 67 集線電流畢奧—沙伐定律）

[▶ 00:00](https://youtu.be/WU2dL5b-qo0?t=0) 修正第 67 集（教學影片 6-3，09:00–13:00）板書由體電流退化為線電流時遺漏向量箭號之筆誤：
$$\vec{J}\left(\vec{r}'\right)\,d^3 r' = \left(\vec{J}\,da_\perp\right)\left|d\vec{r}'\right| = \vec{I}\left|d\vec{r}'\right| = I\,d\vec{r}'$$
關鍵在於線電流處處沿導線切線流動，故 $\vec{I}$ 與微位移向量 $d\vec{r}'$ 方向處處一致，可將向量箭號由 $\vec{I}$ 轉移至 $d\vec{r}'$，再將穩恒常數強度 $I$ 提出積分外。

---

## 2. 完成 $\nabla\times\vec{B} = \mu_0\vec{J}$ 之推導（證明第一項積分為零）

[▶ 02:06](https://youtu.be/WU2dL5b-qo0?t=126) 承接第 67 集結果，我們已將 $\nabla\times\vec{B}\left(\vec{r}\right)$ 化為：

$$\nabla\times\vec{B}\left(\vec{r}\right) = -\frac{\mu_0}{4\pi}\int_{\Omega} \left[\vec{J}\left(\vec{r}'\right)\cdot\nabla\right]\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) d^3 r' + \mu_0\vec{J}\left(\vec{r}\right)$$

其中 $\Omega$ 為有電流分布的有限空間區域。現證明第一項積分嚴格為零：

1. **後見之明第一步：擴充積分區域 $\Omega \to \bar{\Omega}$** [▶ 03:07](https://youtu.be/WU2dL5b-qo0?t=187)：
   選取一嚴格包含 $\Omega$ 的較大區域 $\bar{\Omega}$（亦可取全三維空間，但只需嚴格大於 $\Omega$ 即可），使得在 $\bar{\Omega}$ 邊界 $\partial\bar{\Omega}$ 上處處沒有電流（$\vec{J}|_{\partial\bar{\Omega}} = \vec{0}$）。因 $\bar{\Omega}\setminus\Omega$ 中處處 $\vec{J} = \vec{0}$，擴充區域不改變積分值。
2. **將對場點微分 $\nabla$ 轉為對源點微分 $-\nabla'$** [▶ 08:09](https://youtu.be/WU2dL5b-qo0?t=489)：
   因 $\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2} = \frac{\vec{r}-\vec{r}'}{\mathscr{r}^3}$ 僅透過差值 $\vec{r} - \vec{r}'$ 依賴 $\vec{r}$ 與 $\vec{r}'$，故 $\nabla = -\nabla'$，負號與原式前方的負號相消：
   $$-\left[\vec{J}\left(\vec{r}'\right)\cdot\nabla\right]\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = +\left[\vec{J}\left(\vec{r}'\right)\cdot\nabla'\right]\left(\frac{\vec{r}-\vec{r}'}{\mathscr{r}^3}\right)$$
3. **於直角座標系展開分量** [▶ 10:21](https://youtu.be/WU2dL5b-qo0?t=621)：
   （再次強調：$\left(\vec{J}\cdot\nabla'\right)\vec{C}$ 這種運算僅於直角座標系直接按分量展開，且 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 為常向量場不受偏微分影響！）
   取 $x$ 分量為代表（$y, z$ 分量結構完全相同）：
   $$\left[\vec{J}\left(\vec{r}'\right)\cdot\nabla'\right]\left(\frac{x-x'}{\mathscr{r}^3}\right) = J_x\frac{\partial}{\partial x'}\left(\frac{x-x'}{\mathscr{r}^3}\right) + J_y\frac{\partial}{\partial y'}\left(\frac{x-x'}{\mathscr{r}^3}\right) + J_z\frac{\partial}{\partial z'}\left(\frac{x-x'}{\mathscr{r}^3}\right)$$
4. **逆用乘積法則並套用穩恒電流條件 $\nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0$** [▶ 15:32](https://youtu.be/WU2dL5b-qo0?t=932)：
   將上式每一項改寫為「全項偏微減去另一項」（「化簡反成化繁」）：
   $$\begin{aligned} \left[\vec{J}\cdot\nabla'\right]\left(\frac{x-x'}{\mathscr{r}^3}\right) &= \left[\frac{\partial}{\partial x'}\left(J_x\frac{x-x'}{\mathscr{r}^3}\right) + \frac{\partial}{\partial y'}\left(J_y\frac{x-x'}{\mathscr{r}^3}\right) + \frac{\partial}{\partial z'}\left(J_z\frac{x-x'}{\mathscr{r}^3}\right)\right] \\ &\quad - \frac{x-x'}{\mathscr{r}^3}\underbrace{\left(\frac{\partial J_x}{\partial x'} + \frac{\partial J_y}{\partial y'} + \frac{\partial J_z}{\partial z'}\right)}_{\nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0} \\ &= \nabla'\cdot\left[\frac{x-x'}{\mathscr{r}^3}\vec{J}\left(\vec{r}'\right)\right] \end{aligned}$$
   **關鍵點**：此處正式且無可替代地用到了穩恒電流條件 $\nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0$！
5. **套用散度定理並利用 $\partial\bar{\Omega}$ 上 $\vec{J} = \vec{0}$** [▶ 22:21](https://youtu.be/WU2dL5b-qo0?t=1341)：
   將常向量 $\vec{e}_x$ 提出積分外，對 $\bar{\Omega}$ 套用散度定理：
   $$\int_{\bar{\Omega}} \nabla'\cdot\left[\frac{x-x'}{\mathscr{r}^3}\vec{J}\left(\vec{r}'\right)\right] d^3 r' = \oint_{\partial\bar{\Omega}} \frac{x-x'}{\mathscr{r}^3}\vec{J}\left(\vec{r}'\right)\cdot d\vec{a}' = 0$$
   因邊界 $\partial\bar{\Omega}$ 位於電流分布區 $\Omega$ 之外，處處有 $\vec{J}\left(\vec{r}'\right) = \vec{0}$！同理 $y, z$ 分量積分皆為零，故整項為 $\vec{0}$，最終證得：
   $$\nabla\times\vec{B}\left(\vec{r}\right) = \mu_0\vec{J}\left(\vec{r}\right)$$

---

## 3. 第二種說法的物理意涵：互洽性與馬克士威修正項

[▶ 28:46](https://youtu.be/WU2dL5b-qo0?t=1726) 靜磁學理論基礎第二種說法：
$$\nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{B} = \mu_0\vec{J}$$
（習題：試證明由第二種說法反推回第一種說法畢奧—沙伐定律，以完成雙向等價性！）

1. **線性結構**：$\nabla\cdot$ 與 $\nabla\times$ 皆為線性微分算符，故靜磁學理論的可線性疊加性已隱含於兩式中（無須另行申明）。
2. **磁高斯定律之普適性**：$\nabla\cdot\vec{B}\left(\vec{r}, t\right) = 0$ 為馬克士威方程第二式，在時變場下亦永遠成立。
3. **互洽性（Mutual Consistency）** [▶ 31:23](https://youtu.be/WU2dL5b-qo0?t=1883)：
   $\nabla\times\vec{B} = \mu_0\vec{J}$（以及等價的畢奧—沙伐定律）與 $\nabla\cdot\vec{J} = 0$ **互洽**。若將非穩恒電流硬代入畢奧—沙伐定律，所得之 $\vec{B}$ 必與實驗量測不符。
4. **窺見馬克士威的偉大貢獻（位移電流線索）** [▶ 35:45](https://youtu.be/WU2dL5b-qo0?t=2145)：
   當 $\vec{J}\left(\vec{r}, t\right)$ 為非穩恒電流（$\nabla\cdot\vec{J} \neq 0$）時，所產生的必為時變磁場（連帶電場亦時變）。此時原式 $\nabla\times\vec{B} = \mu_0\vec{J}$ 左側散度恆為零、右側散度不為零，**絕不可能成立**！
   因此必須在右側補上一項時變向量場修正項：
   $$\nabla\times\vec{B}\left(\vec{r}, t\right) = \mu_0\vec{J}\left(\vec{r}, t\right) + \mu_0\left(?\right)$$
   使右側兩項相加後的總散度重新歸零。這一項正是當年馬克士威的關鍵貢獻——補上此項方能推導出電磁波波動方程式並於理論上預言電磁波的存在。

---

## 4. 附錄（另類方程式）：$\nabla^2\vec{B} = -\mu_0\left(\nabla\times\vec{J}\right)$

[▶ 39:48](https://youtu.be/WU2dL5b-qo0?t=2388) 對 $\nabla\times\vec{B} = \mu_0\vec{J}$ 兩邊再取一次旋度（注意：穩恒電流僅要求 $\nabla\cdot\vec{J} = 0$，並未說 $\nabla\times\vec{J} = \vec{0}$！）：

$$\nabla\times\left(\nabla\times\vec{B}\right) = \nabla\left(\nabla\cdot\vec{B}\right) - \nabla^2\vec{B} = \mu_0\left(\nabla\times\vec{J}\right)$$

代入 $\nabla\cdot\vec{B} = 0$，得直角座標系下之向量泊松方程式：

$$\nabla^2\vec{B} = -\mu_0\left(\nabla\times\vec{J}\right)$$

- **純數學形式同構套用** [▶ 44:41](https://youtu.be/WU2dL5b-qo0?t=2681)：
  在直角座標系中，$B_x, B_y, B_z$ 三個分量各自滿足與靜電學泊松方程式 $\nabla^2 V = -\frac{\rho}{\epsilon_0}$ 完全相同的數學形式（解方程只看數學不問物理，如同 $1 + 1 = 2$ 通吃蘋果與橘子）。直接套用泊松方程無窮空間解並合成向量，得另類磁場積分表達式：
  $$\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\nabla'\times\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$$
- **課後習題** [▶ 47:48](https://youtu.be/WU2dL5b-qo0?t=2868)：此式與畢奧—沙伐定律 $\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$ 外觀不同，究竟孰對孰錯，還是兩者實質等價可以互相化約？留待討論課探討！

---

## 5. 第三種說法：積分形式（磁高斯定律與安培定律）

[▶ 50:18](https://youtu.be/WU2dL5b-qo0?t=3018) 對應 Griffiths §5.3.3（pp. 233–234）。由第二種說法（微分形式）出發，純用數學積分定理即得第三種說法：

1. **磁高斯定律積分形式**：對任意空間區域 $\Omega$ 取體積分並套用散度定理（$\partial\Omega$ 為包圍 $\Omega$ 的**封閉曲面**）：
   $$\oint_{\partial\Omega} \vec{B}\cdot d\vec{a} = 0$$
   - **反向推回（三 $\to$ 二）**：先以散度定理轉回體積分，再抓緊「$\Omega$ 任意」將體積縮至 $\left(0^+\right)^3$ 包圍任一點，即得 $\nabla\cdot\vec{B} = 0$（時變場亦成立）。

2. **靜磁安培定律積分形式（磁場環路積分）**：對任意曲面 $S$（邊界為封閉曲線 $L = \partial S$）取面積分，左側套用旋度定理（斯托克斯定理），右側由 $I_S = \int_S \vec{J}\cdot d\vec{a}$ 化為穿過 $S$ 的總電流：
   $$\oint_L \vec{B}\cdot d\vec{\ell} = \mu_0 \int_S \vec{J}\cdot d\vec{a} = \mu_0 I_S$$
   - **方向約定**：曲面 $S$ 的法向量方向與封閉邊界曲線 $L$ 的線積分方向由**右手定則**聯繫（右手四指沿 $L$ 繞行，大拇指即為 $S$ 的正向法向量）。
   - **反向推回（三 $\to$ 二）**：套用旋度定理後抓緊「曲面 $S$ 任意」即可推回 $\nabla\times\vec{B} = \mu_0\vec{J}$。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 完成 $\nabla\times\vec{B}=\mu_0\vec{J}$ | 擴充至 $\bar{\Omega}$，用 $\nabla'\cdot\vec{J} = 0$ 與散度定理消去第一項 | 逆用乘積法則＋邊界 $\partial\bar{\Omega}$ 上 $\vec{J} = \vec{0}$ |
| 互洽與馬克士威修正項 | 非穩恒時 $\nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\left(?\right)$ | 須使等號右側總散度歸零；電磁波預測之源 |
| 另類泊松式與積分式 | $\nabla^2\vec{B} = -\mu_0\left(\nabla\times\vec{J}\right) \implies \vec{B} = \frac{\mu_0}{4\pi}\int \frac{\nabla'\times\vec{J}}{\mathscr{r}}\,d^3 r'$ | 直角分量與靜電泊松方程同構；與畢奧—沙伐等價性留待習題 |
| 說法三：積分形式 | $\oint_{\partial\Omega}\vec{B}\cdot d\vec{a} = 0$，$\oint_L \vec{B}\cdot d\vec{\ell} = \mu_0 I_S$ | 靠「$\Omega, S$ 任意」雙向互推；$L, S$ 方向依右手定則 |
