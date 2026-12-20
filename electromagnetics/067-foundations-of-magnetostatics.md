---
course: 電磁學（二）（中興大學物理系）
episode: 67
lecture: 電磁學（二）6-3 靜磁學的理論基礎
date: 2021-04-12（YouTube 上傳日）
video: https://youtu.be/F9x_5e1QRkQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2–§5.3.2（pp. 223–233）、Problem 4.37（p. 207）
---

# 第 67 集 · 電磁學（二）6-3：靜磁學理論基礎——第一種說法（畢奧—沙伐定律）與第二種說法（$\nabla\cdot\vec{B}=0$ 與 $\nabla\times\vec{B}=\mu_0\vec{J}$ 之推導）[▶ 影片](https://youtu.be/F9x_5e1QRkQ)

← 上一集：[066（點電荷在外加電磁場中的運動）](066-charged-particle-motion-in-em-fields.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[068（靜磁學的理論基礎(續)）](068-foundations-of-magnetostatics-2.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 67 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（45:56，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2–§5.3.2（SI 單位制）

---

## 本集概要

1. **靜磁學理論基礎的五種等價說法與邏輯地位**：闡明靜磁學理論基礎共有五種相互等價（若且唯若）的表述；在靜磁學範圍內皆為無法純靠理論推導的經驗公設（即使取自馬克士威方程特例，後者亦為經驗定律）。從「說法一走到說法二」旨在展現等價性而非證明公設。
2. **第一種說法：畢奧—沙伐定律（Biot-Savart Law）與穩恒電流警告**：寫出體電流形式 $\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$（隱含線性疊加）；嚴正警告**必須附上 $\nabla'\cdot\vec{J} = 0$（穩恒電流）條件**，將單一運動點電荷直接代入嚴格上是錯的（僅於 $\left|\vec{v}\right|\ll c$ 時近似成立）；並由體積元擠壓推出線電流形式。
3. **第二種說法：靜磁場的散度與旋度（由說法一走到說法二）**：
   - 先完整證明 **$\nabla\cdot\vec{B} = 0$**（磁高斯定律，對時變場亦成立；證明過程甚至無須用到穩恒條件）；
   - 再展開 **$\nabla\times\vec{B}$**（利用外積旋度乘積法則得到兩非零項），立即藉 $\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = 4\pi\,\delta^3\left(\vec{r}-\vec{r}'\right)$ 算出第二項等於 $\mu_0\vec{J}\left(\vec{r}\right)$，餘下第一項為零之證明（須用 $\nabla'\cdot\vec{J} = 0$）留待第 68 集接續。
4. **補充討論課習題**：指派 Griffiths 第四章 **Problem 4.37**（介質球球心擺放理想電偶極 $\vec{p}$），並請學生檢驗課本所附答案是否有小錯誤。

---

## 1. 靜磁學理論基礎的邏輯架構

[▶ 00:00](https://youtu.be/F9x_5e1QRkQ?t=0) [▶ 13:16](https://youtu.be/F9x_5e1QRkQ?t=796) 承襲上學期靜電學策略，先將真空背景靜磁學的理論基礎一口氣講完，再進入大量例題。靜磁學理論基礎共有**五種說法**，兩兩之間在邏輯上為**等價關係（「若且唯若」，雙向通道）**：

- **經驗定律（公設）地位**：在靜磁學內部無法憑空推導出這五種說法，皆源自大量實驗歸納之經驗定律。
- **與馬克士威方程組之關係**：整個電磁學的公理是四條馬克士威方程式加上羅倫茲力公式；雖可從馬克士威方程式取靜磁特例得出畢奧—沙伐定律，但因馬克士威方程式本身亦為經驗定律，追根究柢仍非純數學推導。
- **「說法一 $\to$ 說法二」之意義** [▶ 17:21](https://youtu.be/F9x_5e1QRkQ?t=1041)：本集將由第一種說法走到第二種說法（反向「由二回一」留作思考題），此舉僅在展示兩者**等價**，絕非「從公理推導出定理」——兩者地位同等，皆為靜磁學之基本公設。

---

## 2. 第一種說法：畢奧—沙伐定律（Biot-Savart Law）

[▶ 00:30](https://youtu.be/F9x_5e1QRkQ?t=30) 對應 Griffiths §5.2.2（pp. 224–226）。

### 2.1 體電流表達式與座標符號

$$\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right) \times \vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r', \qquad \text{且 } \nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0 \text{（穩恒電流）}$$

- 積分即求和，故靜磁學理論**可線性疊加**已自然隱含於積分式中。
- **符號意義** [▶ 06:40](https://youtu.be/F9x_5e1QRkQ?t=400)：
  - **場點 $\vec{r}$**：實驗者擺放量測儀器以測得磁場之位置（無撇）；
  - **源點 $\vec{r}'$**：產生磁場的電流所在位置（帶撇）；
  - **相對位置向量**：$\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}'$，$\mathscr{r} = \left|\vec{r} - \vec{r}'\right|$，$\vec{e}_{\mathscr{r}} \equiv \frac{\vec{\mathscr{r}}}{\mathscr{r}}$。

### 2.2 重要警告：「引誘犯罪」的非穩恒電流誤用

[▶ 01:55](https://youtu.be/F9x_5e1QRkQ?t=115) 單看畢奧—沙伐積分式本身，表面看不出 $\vec{J}$ 必須是穩恒電流，極易「引誘犯罪」：
- **嚴格限制**：唯有當 $\vec{J}$ 為**穩恒電流**（$\nabla'\cdot\vec{J} = 0$）時，算出的 $\vec{B}$ 才完全正確、理論自洽；代入非穩恒電流所得之 $\vec{B}$ 與實驗量測值不符！
- **單一運動點電荷的反例** [▶ 04:38](https://youtu.be/F9x_5e1QRkQ?t=278)：空間中僅有一個帶電量 $q$、瞬時速度 $\vec{v}$ 的點電荷運動，其電流絕非穩恒電流。若逕自套用公式寫下：
  $$\vec{B} \stackrel{\text{嚴格錯誤}}{=} \frac{\mu_0}{4\pi}\frac{q\vec{v}\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$$
  此等號在嚴格意義下是**錯的**；不過實驗（及未來狹義相對論課程的嚴格推導）表明，當電荷運動速率**遠低於光速**（$\left|\vec{v}\right| \ll c$）時，上式誤差很小，可作為一個**近似等號**使用。

### 2.3 體電流退化為線電流形式

[▶ 08:13](https://youtu.be/F9x_5e1QRkQ?t=493) 取沿 $\vec{J}$ 方向排列的微小長方體積元 $d^3 r' = da_\perp \left|d\vec{r}'\right|$（其中 $da_\perp$ 垂直於 $\vec{J}$，$d\vec{r}'$ 為源點沿電流曲線方向之微位移向量）：
- 將橫截面 $da_\perp$ 擠壓至 $\left(0^+\right)^2$ 而不讓電流外漏，此時體電流密度 $\left|\vec{J}\right|$ 發散（面電流密度亦發散），但乘積 $\vec{J}\,da_\perp$ 保持為有限線電流 $\vec{I}$；
- 對穩恒線電流，電流大小 $I$ 沿導線處處為常數，故 $\vec{J}\left(\vec{r}'\right)\,d^3 r' \to \vec{I}\left|d\vec{r}'\right| = I\,d\vec{r}'$，得線電流形式：
  $$\vec{B}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi}\int \frac{d\vec{r}' \times \vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$$

---

## 3. 第二種說法：靜磁場的散度與旋度（由說法一走到說法二）

[▶ 21:14](https://youtu.be/F9x_5e1QRkQ?t=1274) 對應 Griffiths §5.3.2（pp. 230–233）。第二種說法由兩條微分方程式組成：

$$\nabla\cdot\vec{B} = 0 \quad \text{（磁高斯定律）}, \qquad \nabla\times\vec{B} = \mu_0 \vec{J} \quad \text{（靜磁安培定律微分形式）}$$

- **說明**：$\nabla\cdot\vec{B} = 0$ 因自然界找不到磁荷，不僅在靜磁學成立，在**時變場亦永遠成立**。
- **穩恒電流的自洽性驗證** [▶ 22:16](https://youtu.be/F9x_5e1QRkQ?t=1336)：對 $\nabla\times\vec{B} = \mu_0\vec{J}$ 兩邊取散度，因任意向量場旋度的散度恆為零（$\nabla\cdot\left(\nabla\times\vec{B}\right) \equiv 0$），立刻迫使 $\nabla\cdot\vec{J} = 0$——由此反證畢奧—沙伐定律中的 $\vec{J}$ 必為穩恒電流，否則理論不自洽！

### 3.1 證明 $\nabla\cdot\vec{B} = 0$

[▶ 26:04](https://youtu.be/F9x_5e1QRkQ?t=1564)

1. **交換微分與積分順序**：散度 $\nabla$ 係對**場點 $\vec{r}$** 之分量取一階偏導，積分係對有限範圍內之**源點 $\vec{r}'$** 進行（不發散），兩運算可互換順序：
   $$\nabla\cdot\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \nabla\cdot\left(\vec{J}\left(\vec{r}'\right) \times \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) d^3 r'$$
2. **套用上學期外積散度公式** $\nabla\cdot\left(\vec{A}\times\vec{C}\right) = \vec{C}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{C}\right)$：
   $$\nabla\cdot\left(\vec{J}\left(\vec{r}'\right) \times \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\cdot\left[\nabla\times\vec{J}\left(\vec{r}'\right)\right] - \vec{J}\left(\vec{r}'\right)\cdot\left[\nabla\times\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)\right]$$
3. **逐項歸零**：
   - **第一項**：$\vec{J}\left(\vec{r}'\right)$ 僅是源點 $\vec{r}'$ 的函數、與場點 $\vec{r}$ 無關，故 $\nabla\times\vec{J}\left(\vec{r}'\right) = \vec{0}$；
   - **第二項**：在積分號內暫視 $\vec{r}'$ 為常向量，因 $\vec{\mathscr{r}} = \vec{r} - \vec{r}'$，對 $\vec{r}$ 分量取偏導等同於對 $\vec{\mathscr{r}}$ 分量取偏導（$\nabla_{\vec{r}} = \nabla_{\vec{\mathscr{r}}}$）。轉換視角將原點平移至 $\vec{r}'$，向量場 $\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$ 純粹呈徑向發散、毫無打轉成分（亦可直接代入球座標旋度公式驗算），故 $\nabla\times\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = \vec{0}$。
4. 由此得 $\nabla\cdot\vec{B} = 0$。講者特別提醒：**上述證明全程未用到「$\vec{J}$ 為穩恒電流」之條件！**

### 3.2 推導 $\nabla\times\vec{B} = \mu_0\vec{J}$（前半，下集續完）

[▶ 37:13](https://youtu.be/F9x_5e1QRkQ?t=2233)

1. 互換 $\nabla\times$ 與有限體積分順序，套用上學期數學工具之**外積旋度乘積法則**：
   $$\nabla\times\left(\vec{A}\times\vec{C}\right) = \left(\vec{C}\cdot\nabla\right)\vec{A} - \left(\vec{A}\cdot\nabla\right)\vec{C} + \vec{A}\left(\nabla\cdot\vec{C}\right) - \vec{C}\left(\nabla\cdot\vec{A}\right)$$
   令 $\vec{A} = \vec{J}\left(\vec{r}'\right)$、$\vec{C} = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$，展開得四項。
2. **消去與 $\vec{r}$ 無關的兩項** [▶ 38:44](https://youtu.be/F9x_5e1QRkQ?t=2324)：
   - $\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\cdot\nabla\right)\vec{J}\left(\vec{r}'\right) = \vec{0}$；
   - $\nabla\cdot\vec{J}\left(\vec{r}'\right) = 0$。
   > **關鍵辨析**：此處 $\nabla\cdot\vec{J}\left(\vec{r}'\right) = 0$ **並非**因為 $\vec{J}$ 是穩恒電流（穩恒條件應寫為 $\nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0$），而純粹是因為 $\nabla$ 對**場點 $\vec{r}$** 求偏導、而 $\vec{J}\left(\vec{r}'\right)$ 僅依賴**源點 $\vec{r}'$**！
3. **保留其餘兩項**：
   $$\nabla\times\vec{B}\left(\vec{r}\right) = -\frac{\mu_0}{4\pi}\int \left[\vec{J}\left(\vec{r}'\right)\cdot\nabla\right]\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) d^3 r' + \frac{\mu_0}{4\pi}\int \vec{J}\left(\vec{r}'\right)\left[\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)\right] d^3 r'$$
4. **立即算出第二項** [▶ 40:49](https://youtu.be/F9x_5e1QRkQ?t=2449)：
   利用 $\nabla_{\vec{r}} = \nabla_{\vec{\mathscr{r}}}$ 與上學期三維 Delta 函數核心恆等式 $\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = 4\pi\,\delta^3\left(\vec{\mathscr{r}}\right) = 4\pi\,\delta^3\left(\vec{r} - \vec{r}'\right)$：
   $$\frac{\mu_0}{4\pi}\int \vec{J}\left(\vec{r}'\right)\,4\pi\,\delta^3\left(\vec{r} - \vec{r}'\right) d^3 r' = \mu_0 \vec{J}\left(\vec{r}\right)$$
5. **第一項留待下集**：講者預告下集開頭將證明第一項 $-\frac{\mu_0}{4\pi}\int \left[\vec{J}\left(\vec{r}'\right)\cdot\nabla\right]\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) d^3 r' = \vec{0}$（屆時將會真正用到穩恒條件 $\nabla'\cdot\vec{J}\left(\vec{r}'\right) = 0$），從而完整收束 $\nabla\times\vec{B} = \mu_0\vec{J}$！

---

## 4. 討論課補充習題（Griffiths Problem 4.37）

[▶ 44:00](https://youtu.be/F9x_5e1QRkQ?t=2640) 講者補派一道第四章壓軸習題（Griffiths 4th Ed. **Problem 4.37**，p. 207）：
- 將一個理想電偶極 $\vec{p}$ 放置於原本電中性、半徑為 $R$ 的線性均勻各向同性絕緣介質正圓球球心（原點取球心、$+z$ 軸沿 $\vec{p}$ 方向），求極化平衡後空間各點的總靜電勢 $V\left(\vec{r}\right)$。
- 講者鼓勵學生「有兩個關鍵點想通了答案就出來」，並請學生順手核對課本題目下方所附答案是否存在小錯誤。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 說法一：畢奧—沙伐定律 | $\vec{B}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$，須配 $\nabla'\cdot\vec{J} = 0$ | 單一運動點電荷不屬穩恒電流，僅在 $\left|\vec{v}\right|\ll c$ 時近似成立 |
| 說法二：散度與旋度 | $\nabla\cdot\vec{B} = 0$，$\nabla\times\vec{B} = \mu_0\vec{J}$ | 五種說法兩兩等價、同屬經驗公設；取散度反證 $\nabla\cdot\vec{J} = 0$ |
| 旋度推導進度 | 第二項藉 $4\pi\,\delta^3\left(\vec{r}-\vec{r}'\right)$ 得 $\mu_0\vec{J}\left(\vec{r}\right)$ | $\nabla\cdot\vec{J}\left(\vec{r}'\right) = 0$ 係因 $\nabla$ 對 $\vec{r}$ 微分；第一項為零待第 68 集證畢 |
