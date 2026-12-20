---
course: 電磁學（二）（中興大學物理系）
episode: 73
lecture: 電磁學（二）8-3 靜磁學的例題五六
date: 2021-04-22（YouTube 上傳日）
video: https://youtu.be/Yjjwr3mIPFo
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3 Example 5.7（pp. 234–235）、Problem 5.51（p. 263）
---

# 第 73 集 · 電磁學（二）8-3：例題五（平面任意封閉迴路內部磁場與四衍生習題）與例題六（安培定律積分形式之「前置作業」核心道理）[▶ 影片](https://youtu.be/Yjjwr3mIPFo)

← 上一集：[072（靜磁學的例題三四）](072-magnetostatics-examples-3-4.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[074（靜磁學的例題七八）](074-magnetostatics-examples-7-8.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 73 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（46:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3、Problem 5.51（SI 單位制）

---

## 本集概要

1. **例題五（平面任意形狀封閉載流迴路內部任一點磁場，Griffiths Problem 5.51）**：運用關鍵「後見之明」——將極座標原點直接設在**場點**（使 $\vec{r} = \vec{0}$、$\vec{\mathscr{r}} = -\vec{r}'$），利用幾何關係 $\left|d\vec{r}'\right|\sin\phi = r'\,d\theta$ 將畢奧—沙伐積分簡化為 $\vec{B} = \frac{\mu_0 I}{4\pi}\left[\int_0^{2\pi} \frac{d\theta}{r'\left(\theta\right)}\right]\vec{e}_z$；以圓心特例核對無誤後，佈置四道深度衍生習題（近圓心泰勒展開、近邊線直觀判斷、凹折阿米巴原蟲形、迴路外部場點）。
2. **例題六（以安培定律積分形式求解無限長直導線，Griffiths Example 5.7）**：深刻剖析**為何使用安培定律積分形式前必須先做「前置作業」**——安培定律僅提供 $\vec{B}$ 的**旋度資訊**，尚欠**散度資訊**；唯有先「榨乾對稱性」（特別指出電流破壞了靜電學原有的 $z \to -z$ 鏡像對稱，無法靠對稱性消去 $B_z$！）再「榨乾畢奧—沙伐定律」得出 $\vec{B} = B_\phi\left(s\right)\vec{e}_\phi$（自動滿足 $\nabla\cdot\vec{B} = 0$，補齊散度資訊），方能嚴謹套用安培迴路求得 $\vec{B} = \frac{\mu_0 I}{2\pi s}\vec{e}_\phi$。

---

## 1. 例題五：平面任意封閉載流迴路內部磁場（Griffiths Problem 5.51）

[▶ 00:00](https://youtu.be/Yjjwr3mIPFo?t=0) 對應 Griffiths 4th Ed. **Problem 5.51**（前五道畢奧—沙伐法例題的最後一題）。

### 1.1 題目設定與關鍵「後見之明」

- 一條形狀任意的封閉載流迴路**平躺於 $xy$ 平面內**，通有逆時針穩恒電流 $I$（右手座標系 $+z$ 軸垂直黑板射出）。求 $xy$ 平面內、位於迴路**內部**任一場點上的靜磁場。
- **關鍵策略（場點即原點）** [▶ 02:32](https://youtu.be/Yjjwr3mIPFo?t=152)：
  刻意將平面極座標的原點直接設於所求之**場點**上！此時 $\vec{r} = \vec{0}$，故：
  $$\vec{\mathscr{r}} = \vec{r} - \vec{r}' = -\vec{r}', \qquad \mathscr{r} = r'$$

### 1.2 畢奧—沙伐化簡

[▶ 03:32](https://youtu.be/Yjjwr3mIPFo?t=212) 代入線電流畢奧—沙伐定律：
$$\vec{B}\left(\vec{0}\right) = \frac{\mu_0 I}{4\pi}\oint \frac{d\vec{r}' \times \left(-\vec{r}'\right)}{r'^3}$$

觀察外積 $d\vec{r}' \times \vec{r}'$（設 $d\vec{r}'$ 與 $\vec{r}'$ 之夾角為 $\phi$）：
- 方向沿 $-\vec{e}_z$（與原式負號相消變 $+\vec{e}_z$）；
- 大小為 $\left|d\vec{r}'\right| r' \sin\phi$；
- 以場點（原點）為圓心、$r'$ 為半徑作圓弧，可見微段投影 $\left|d\vec{r}'\right|\sin\phi$ 正是極角增量 $d\theta$ 所張之微圓弧長 $r'\,d\theta$！

故 $d\vec{r}' \times \left(-\vec{r}'\right) = +r'^2\,d\theta\,\vec{e}_z$，代入積分（$r'^2 / r'^3 = 1/r'$，繞封閉迴路內點一周 $\theta: 0 \to 2\pi$）：
$$\vec{B}\left(\vec{0}\right) = \frac{\mu_0 I}{4\pi}\left[\int_0^{2\pi} \frac{d\theta}{r'\left(\theta\right)}\right]\vec{e}_z$$
只要迴路形狀給定（即已知極座標方程 $r' = r'\left(\theta\right)$），原則上即可積分求得！

### 1.3 特例驗證與四道衍生習題

- **特例的特例（半徑 $R$ 之正圓迴路＋圓心）** [▶ 11:01](https://youtu.be/Yjjwr3mIPFo?t=661)：場點在圓心時 $r'\left(\theta\right) \equiv R$ 為常數，立得 $\vec{B}\left(\vec{0}\right) = \frac{\mu_0 I}{4\pi R}\left(2\pi\right)\vec{e}_z = \frac{\mu_0 I}{2R}\vec{e}_z$，與例題二特例完全一致。
- **衍生四道課後習題** [▶ 16:43](https://youtu.be/Yjjwr3mIPFo?t=1003)：
  1. **近圓心微擾展開**：半徑 $R$ 正圓迴路，場點距圓心極近（$d \ll R$）。提示：務必把原點設於**場點**（非圓心！）以套用上述公式，結合三角幾何求 $r'\left(\theta\right)$ 並對小參數 $\frac{d}{R}$ 作泰勒展開至首個非零修正項，比較該處場強與圓心場強孰大孰小。
  2. **近導線處直觀判斷**：半徑 $R$ 正圓迴路，場點於平面內極靠近導線邊緣（缺乏小參數展開，重物理思考而非硬算），判斷磁場強度與方向行為。
  3. **高度凹折的「阿米巴原蟲」迴路**：當平面封閉迴路高度凹折（由場點出發的射線可能與迴路相交多次），檢驗公式 $\frac{\mu_0 I}{4\pi}\int_0^{2\pi}\frac{d\theta}{r'\left(\theta\right)}\vec{e}_z$ 是否仍適用，若不適用則修正之。
  4. **迴路外部場點**：場點仍位於 $xy$ 平面內、但在封閉迴路**之外**（原點仍設於場點），檢驗上述公式是否仍適用或推導正確表達式。

---

## 2. 例題六：以安培定律積分形式求無限長直導線磁場

[▶ 22:51](https://youtu.be/Yjjwr3mIPFo?t=1371) 對應 Griffiths 4th Ed. **Example 5.7**（pp. 234–235）。本題重在闡明使用安培定律積分形式前**為何必須做前置作業**。

### 2.1 核心道理：安培定律只給旋度資訊，尚欠散度資訊

- 安培定律積分形式 $\oint_L \vec{B}\cdot d\vec{\ell} = \mu_0 I_S$ 源於 $\nabla\times\vec{B} = \mu_0\vec{J}$，僅輸入了靜磁場的**旋度資訊**。
- 單憑一個線積分值，原則上無法反解被積函數 $\vec{B}$；從向量分析來看，缺少的是**散度資訊**（$\nabla\cdot\vec{B} = 0$）。
- 因此在套用安培定律之前，必須先**榨乾對稱性＋榨乾畢奧—沙伐定律**，將一般形式 $\vec{B}\left(s, \phi, z\right) = B_s\left(s, \phi, z\right)\vec{e}_s + B_\phi\left(s, \phi, z\right)\vec{e}_\phi + B_z\left(s, \phi, z\right)\vec{e}_z$ 簡化至明確滿足 $\nabla\cdot\vec{B} = 0$ 為止！

### 2.2 前置作業（無限長載流直導線沿 $+z$ 軸）

1. **榨乾對稱性** [▶ 33:20](https://youtu.be/Yjjwr3mIPFo?t=2000)：
   - **軸對稱**（繞 $z$ 軸旋轉不變）$\implies$ 各分量與 $\phi$ 無關；
   - **沿 $z$ 軸空間平移不變** $\implies$ 各分量與 $z$ 無關；
   - **與靜電學的重要差異** [▶ 35:55](https://youtu.be/Yjjwr3mIPFo?t=2155)：靜電無限長均勻線電荷具備 $z \to -z$ 鏡像對稱（藉此可消去 $E_z$）；但穩恒電流偏好 $+z$ 方向，**破壞了 $z \to -z$ 對稱性**，故此處**不能**僅靠對稱性宣稱 $B_z = 0$！
2. **榨乾畢奧—沙伐定律** [▶ 37:15](https://youtu.be/Yjjwr3mIPFo?t=2235)：
   - 因 $d\vec{r}' = dz'\,\vec{e}_z$，外積 $d\vec{r}'\times\vec{\mathscr{r}}$ 恆垂直於 $\vec{e}_z \implies B_z = 0$；
   - 利用場點垂足左右兩側對稱微段在畢奧—沙伐積分中之徑向分量抵消（註：講者於 [第 74 集](074-magnetostatics-examples-7-8.md) 開頭勘誤更正——實則不必靠左右對稱，直接展開畢奧—沙伐外積 $d\vec{r}'\times\vec{\mathscr{r}} = s\,dz'\,\vec{e}_\phi$ 即可立見僅剩 $\phi$ 分量，故 $B_s = 0$！）。
3. **確認散度資訊已到位** [▶ 40:49](https://youtu.be/Yjjwr3mIPFo?t=2449)：
   至此簡化為 $\vec{B}\left(\vec{r}\right) = B_\phi\left(s\right)\vec{e}_\phi$。代入圓柱座標散度公式 $\nabla\cdot\vec{B} = \frac{1}{s}\frac{\partial B_\phi\left(s\right)}{\partial\phi} = 0$，散度資訊已自動滿足！

### 2.3 套用安培定律積分形式（輸入旋度資訊）

[▶ 42:51](https://youtu.be/Yjjwr3mIPFo?t=2571) 選取以導線為軸、半徑為 $s$ 的逆時針圓形安培迴路 $L$（$d\vec{\ell} = s\,d\phi\,\vec{e}_\phi$，邊界所張圓盤 $S$ 穿過總電流 $I_S = I$）：
$$\oint_L \vec{B}\cdot d\vec{\ell} = \int_0^{2\pi} B_\phi\left(s\right) s\,d\phi = 2\pi s B_\phi\left(s\right) = \mu_0 I \implies B_\phi\left(s\right) = \frac{\mu_0 I}{2\pi s}$$
故得：
$$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I}{2\pi s}\vec{e}_\phi$$
與例題一全無限長極限完全吻合！

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 例題五（平面任意迴路內點） | $\vec{B} = \frac{\mu_0 I}{4\pi}\left[\int_0^{2\pi}\frac{d\theta}{r'\left(\theta\right)}\right]\vec{e}_z$ | 關鍵在「原點＝場點」；衍生近圓心泰勒展開、凹折、外點四習題 |
| 例題六（安培定律前置作業） | 對稱性＋畢奧—沙伐 $\implies \vec{B} = B_\phi\left(s\right)\vec{e}_\phi$（補齊 $\nabla\cdot\vec{B}=0$） | 電流破壞 $z\to -z$ 對稱，須靠畢奧—沙伐消去 $B_z, B_s$ |
| 無限長直導線安培解法 | $2\pi s B_\phi\left(s\right) = \mu_0 I \implies \vec{B} = \frac{\mu_0 I}{2\pi s}\vec{e}_\phi$ | 旋度＋散度資訊雙雙齊備後方可唯一求解 |
