---
course: 電磁學（二）（中興大學物理系）
episode: 71
lecture: 電磁學（二）8-1 靜磁學的例題一二
date: 2021-04-22（YouTube 上傳日）
video: https://youtu.be/A2rEN9c5OPA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2.2 Examples 5.5–5.6（pp. 224–226）、Problems 5.27–5.28（p. 253）
---

# 第 71 集 · 電磁學（二）8-1：說法四五補遺（Prob. 5.27/5.28）、例題一（有限與無限長直導線）與例題二（圓形迴路軸上磁場與純代數陷阱）[▶ 影片](https://youtu.be/A2rEN9c5OPA)

← 上一集：[070（靜磁學的理論基礎(完續)）](070-foundations-of-magnetostatics-4.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[072（靜磁學的例題三四）](072-magnetostatics-examples-3-4.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 71 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（59:00，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2.2、§5.4（SI 單位制）

---

## 本集概要

1. **靜磁學理論基礎（說法四、五）小尾巴與習題 5.27、5.28**：說明穩恒電流下 $\vec{A} = \frac{\mu_0}{4\pi}\int \frac{\vec{J}}{\mathscr{r}}\,d^3 r'$ 必滿足 $\nabla\cdot\vec{A} = 0$ 的兩種證法（直接驗證 Problem 5.28 vs. 泊松方程形式對比）；介紹均勻磁場之向量勢 $\vec{A} = -\frac{1}{2}\left(\vec{r}\times\vec{B}\right)$（Problem 5.27），並示範誤將亥姆霍茲簡化式套用於均勻磁場會得出 $B\vec{e}_z = \vec{0}$ 的荒謬矛盾。
2. **例題一（有限長與全無限長載流直導線，Griffiths Example 5.5）**：以圓柱座標套用畢奧—沙伐定律與變數變換 $z' = s\tan\theta$，推得有限長直導線磁場 $\vec{B} = \frac{\mu_0 I}{4\pi s}\left(\sin\theta_2 - \sin\theta_1\right)\vec{e}_\phi$；特別強調 $\theta$ 為具正負方向之**廣義角**（$\theta_1 < 0$），取全無限長極限得 $\vec{B} = \frac{\mu_0 I}{2\pi s}\vec{e}_\phi$，並留習題預判用積分式求無限長導線 $\vec{A}$ 會遇何困難。
3. **例題二（圓形載流迴路對稱軸上磁場，Griffiths Example 5.6）**：先以**純幾何法**（補全投影因子 $\cos\theta = \frac{a}{\sqrt{a^2+z^2}}$）求得 $\vec{B}\left(0, 0, z\right) = \frac{\mu_0 I a^2}{2\left(a^2+z^2\right)^{3/2}}\vec{e}_z$；再示範**純代數法**並刻意於下課前設下懸念——為何直接將 $\vec{e}_s$ 當常數積出來會多出一項非零的 $\vec{e}_s$ 分量？（待第 72 集揭曉：$\vec{e}_s$ 隨 $\phi'$ 轉動而非常向量！）

---

## 1. 說法四、五補遺：Problem 5.28、Problem 5.27 與亥姆霍茲誤用警示

[▶ 00:00](https://youtu.be/A2rEN9c5OPA?t=0) 正式進入 11 道靜磁學經典例題前，先補齊上週理論基礎最後的小尾巴：

1. **無規範項之體積分向量勢必滿足 $\nabla\cdot\vec{A} = 0$（兩種證法）**：
   當 $\vec{J}$ 為穩恒電流且滿足無窮遠快速衰減條件時，$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$ 之散度必為零：
   - **證法一（直接驗證，Griffiths Problem 5.28）**：直接對此積分式取散度驗證 $\nabla\cdot\vec{A} = 0$，並同時驗證其與 $\nabla^2\vec{A} = -\mu_0\vec{J}$ 及畢奧—沙伐定律互洽（留作討論課習題）。
   - **證法二（間接數學形式對比）** [▶ 04:29](https://youtu.be/A2rEN9c5OPA?t=269)：當 $\nabla\cdot\vec{A} = 0$ 時，$\vec{A}$ 滿足之直角分量式 $\nabla^2\vec{A} = -\mu_0\vec{J}$ 與靜電學泊松方程 $\nabla^2 V = -\frac{\rho}{\epsilon_0}$ 數學形式完全同構，連同無窮遠快速衰減條件一併對比，即得解為 $\frac{\mu_0}{4\pi}\int \frac{\vec{J}}{\mathscr{r}}\,d^3 r'$。

2. **均勻磁場之磁向量勢（Griffiths Problem 5.27）** [▶ 07:26](https://youtu.be/A2rEN9c5OPA?t=446)：
   對空間均勻磁場 $\vec{B}$（不論靜磁或均勻時變磁場皆適用！），可取：
   $$\vec{A}\left(\vec{r}\right) = -\frac{1}{2}\left(\vec{r} \times \vec{B}\right)$$
   留作習題直接驗算 $\nabla\times\vec{A} = \vec{B}$ 且 $\nabla\cdot\vec{A} = 0$。

3. **誤用亥姆霍茲簡化式的荒唐後果** [▶ 10:40](https://youtu.be/A2rEN9c5OPA?t=640)：
   對均勻靜磁場 $\vec{B} = B\vec{e}_z$（$B > 0$ 常數），其在無窮遠強度維持 $B$ 並未衰減至零。若盲目套用亥姆霍茲簡化式，因 $\nabla\cdot\vec{B} = 0$ 且 $\nabla\times\vec{B} = \vec{0}$，竟會算出「$B\vec{e}_z = \vec{0} + \vec{0} = \vec{0}$」的荒謬矛盾！再次印證套用公式前必先檢核前提條件。

---

## 2. 例題一：有限長與全無限長載流直導線

[▶ 14:36](https://youtu.be/A2rEN9c5OPA?t=876) 對應 Griffiths 4th Ed. **Example 5.5**（pp. 224–226，Fig. 5.18）。（前五個例題皆以畢奧—沙伐定律直接積分求解。）

### 2.1 座標設定與畢奧—沙伐積分

- 一段沿 $z$ 軸由 $z_1$ 延伸至 $z_2$ 的有限長直導線，通有沿 $+z$ 方向之穩恒電流 $I$；場點距離導線垂直距離為 $s$。
- 利用系統具軸對稱（圓柱對稱），取原點於場點向導線所作垂線之垂足，採三維圓柱座標 $\left(s, \phi, z\right)$：
  $$\vec{r}' = z'\vec{e}_z, \qquad d\vec{r}' = dz'\,\vec{e}_z, \qquad \vec{r} = s\vec{e}_s$$
  $$\vec{\mathscr{r}} = \vec{r} - \vec{r}' = s\vec{e}_s - z'\vec{e}_z, \qquad \mathscr{r} = \sqrt{s^2 + z'^2}$$
- 計算外積（$\vec{e}_z\times\vec{e}_s = \vec{e}_\phi$，$\vec{e}_z\times\vec{e}_z = \vec{0}$）：
  $$d\vec{r}' \times \vec{\mathscr{r}} = s\,dz'\,\vec{e}_\phi$$
  積分過程中僅 $z'$ 變動，故 $s$ 與單位向量 $\vec{e}_\phi$ 皆為常數（常向量），可直接提出積分外：
  $$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi}\int_{z_1}^{z_2} \frac{d\vec{r}' \times \vec{\mathscr{r}}}{\mathscr{r}^3} = \frac{\mu_0 I s}{4\pi}\left[\int_{z_1}^{z_2} \frac{dz'}{\left(s^2 + z'^2\right)^{3/2}}\right]\vec{e}_\phi$$

### 2.2 變數變換、廣義角提醒與全無限長極限

[▶ 28:51](https://youtu.be/A2rEN9c5OPA?t=1731) 令 $z' = s\tan\theta$，則 $dz' = s\sec^2\theta\,d\theta$，$\left(s^2 + z'^2\right)^{3/2} = s^3\sec^3\theta$：

$$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I s}{4\pi}\left[\int_{\theta_1}^{\theta_2} \frac{s\sec^2\theta\,d\theta}{s^3\sec^3\theta}\right]\vec{e}_\phi = \frac{\mu_0 I}{4\pi s}\left(\int_{\theta_1}^{\theta_2} \cos\theta\,d\theta\right)\vec{e}_\phi = \frac{\mu_0 I}{4\pi s}\left(\sin\theta_2 - \sin\theta_1\right)\vec{e}_\phi$$

- **重要細節：$\theta$ 為有正負號的廣義角** [▶ 32:32](https://youtu.be/A2rEN9c5OPA?t=1952)：
  由 $z' = s\tan\theta$ 且 $s \ge 0$，位於原點負 $z'$ 側的端點 $z_1 < 0$ 對應 $\theta_1 < 0$（以垂線為基準，逆時針為正、順時針為負），故 $\theta_1 = -\left|\theta_1\right|$，上式亦可寫成：
  $$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi s}\left(\sin\theta_2 + \sin\left|\theta_1\right|\right)\vec{e}_\phi$$
- **全無限長直導線極限**（往 $\pm z'$ 兩端無限延伸：$\theta_2 \to +\frac{\pi}{2}$，$\theta_1 \to -\frac{\pi}{2}$）[▶ 35:37](https://youtu.be/A2rEN9c5OPA?t=2137)：
  $$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi s}\left[1 - \left(-1\right)\right]\vec{e}_\phi = \frac{\mu_0 I}{2\pi s}\vec{e}_\phi$$
- **課後習題** [▶ 37:30](https://youtu.be/A2rEN9c5OPA?t=2250)：試用 $\vec{A}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi}\int \frac{d\vec{r}'}{\mathscr{r}}$ 計算有限長與全無限長直導線之磁向量勢，並先預判「全無限長」時會遭遇什麼麻煩！（因 $\frac{1}{\mathscr{r}}$ 積分呈對數發散！）

---

## 3. 例題二：圓形載流迴路在對稱軸上的磁場

[▶ 39:52](https://youtu.be/A2rEN9c5OPA?t=2392) 對應 Griffiths 4th Ed. **Example 5.6**（p. 226，Fig. 5.21）。

### 3.1 幾何設定

置於 $xy$ 平面內、圓心在原點、半徑為 $a$ 的正圓形封閉迴路通有穩恒電流 $I$（沿 $+\vec{e}_\phi$ 方向），求通過圓心且垂直平面的對稱軸（$z$ 軸）上任一點 $\vec{r} = z\vec{e}_z$ 的靜磁場。採圓柱座標：
$$\vec{r}' = a\vec{e}_s, \qquad d\vec{r}' = a\,d\phi'\,\vec{e}_\phi, \qquad \vec{r} = z\vec{e}_z$$
$$\vec{\mathscr{r}} = \vec{r} - \vec{r}' = z\vec{e}_z - a\vec{e}_s, \qquad \mathscr{r} = \sqrt{a^2 + z^2}$$

### 3.2 方法一：純幾何法

[▶ 45:00](https://youtu.be/A2rEN9c5OPA?t=2700)
- $d\vec{r}'$ 與 $\vec{\mathscr{r}}$ 夾角恆為 $90^\circ$，單一微段產生的微磁場 $d\vec{B}$ 大小為 $\frac{\mu_0 I}{4\pi}\frac{a\,d\phi'}{a^2 + z^2}$，斜向指向與 $+z$ 軸成 $\theta$ 角之方向。
- 由繞 $z$ 軸的軸對稱性，積滿一圈時平行於 $xy$ 平面之水平分量兩兩抵消，僅 $z$ 分量存活，須乘上投影因子 $\cos\theta = \frac{a}{\sqrt{a^2 + z^2}}$（講者課堂即時自行驗出並補回漏寫的 $\cos\theta$ 與因子 $a$）：
  $$\vec{B}\left(0, 0, z\right) = \frac{\mu_0 I}{4\pi}\int_0^{2\pi} \frac{a\,d\phi'}{a^2 + z^2}\cdot\frac{a}{\sqrt{a^2 + z^2}}\,\vec{e}_z = \frac{\mu_0 I a^2}{4\pi\left(a^2 + z^2\right)^{3/2}}\left(2\pi\right)\vec{e}_z = \frac{\mu_0 I a^2}{2\left(a^2 + z^2\right)^{3/2}}\vec{e}_z$$

### 3.3 方法二：純代數法與課末懸念（陷阱）

[▶ 53:45](https://youtu.be/A2rEN9c5OPA?t=3225) 不依賴幾何直觀，直接計算外積（$\vec{e}_\phi\times\vec{e}_z = \vec{e}_s$，$\vec{e}_\phi\times\vec{e}_s = -\vec{e}_z$）：
$$d\vec{r}' \times \vec{\mathscr{r}} = \left(a\,d\phi'\,\vec{e}_\phi\right) \times \left(z\vec{e}_z - a\vec{e}_s\right) = a z\,d\phi'\,\vec{e}_s + a^2\,d\phi'\,\vec{e}_z$$

拆成兩項積分：
$$\vec{B}\left(0, 0, z\right) = \frac{\mu_0 I a z}{4\pi\left(a^2 + z^2\right)^{3/2}}\int_0^{2\pi} \vec{e}_s\,d\phi' + \frac{\mu_0 I a^2}{4\pi\left(a^2 + z^2\right)^{3/2}}\int_0^{2\pi} \vec{e}_z\,d\phi'$$

- **下課懸念（刻意設下的陷阱）** [▶ 58:14](https://youtu.be/A2rEN9c5OPA?t=3494)：講者故意頭腦不清醒地把兩項都直接積出 $2\pi$，得出除了正確的 $\vec{e}_z$ 項之外還**多出一項** $\frac{\mu_0 I a z}{2\left(a^2+z^2\right)^{3/2}}\vec{e}_s$，與純幾何法矛盾！留給學生課間思考錯在哪裡（將於第 72 集揭曉）。

> 以下**不是逐字稿內容**，是依圓柱座標基向量性質補記的解答提示：$\vec{e}_z$ 是常向量可提出積分外，但 $\vec{e}_s\left(\phi'\right) = \cos\phi'\,\vec{e}_x + \sin\phi'\,\vec{e}_y$ 隨積分變數 $\phi'$ 旋轉，**絕非常向量**不可提出積分號外，實際積分 $\int_0^{2\pi}\vec{e}_s\left(\phi'\right) d\phi' = \vec{0}$！

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 說法四五補遺 | 均勻場 $\vec{A} = -\frac{1}{2}\left(\vec{r}\times\vec{B}\right)$（Prob. 5.27） | 誤將亥姆霍茲簡化式套用於均勻場會得出 $B\vec{e}_z = \vec{0}$ 矛盾 |
| 例題一（直導線） | 有限長 $\frac{\mu_0 I}{4\pi s}\left(\sin\theta_2 - \sin\theta_1\right)\vec{e}_\phi$；全無限長 $\frac{\mu_0 I}{2\pi s}\vec{e}_\phi$ | $\theta$ 為具方向之廣義角（$\theta_1 < 0$）；預判無限長導線 $\vec{A}$ 積分發散 |
| 例題二（圓形迴路軸上） | $\vec{B}\left(0, 0, z\right) = \frac{\mu_0 I a^2}{2\left(a^2 + z^2\right)^{3/2}}\vec{e}_z$ | 純代數法切忌將隨 $\phi'$ 變動之 $\vec{e}_s$ 當常向量提出積分外 |
