---
course: 電磁學（二）（中興大學物理系）
episode: 85
lecture: 電磁學（二）12-2 反磁現象
date: 2021-05-20（YouTube 上傳日）
video: https://youtu.be/HZinJ7oYbgE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.3（pp. 271–273，Eqs. 6.4–6.8）、Problem 7.52
---

# 第 85 集 · 電磁學（二）12-2：普遍存在的反磁現象——古典電子軌道模型與法拉第定律驗證半徑不變及能量守恆 [▶ 影片](https://youtu.be/HZinJ7oYbgE)

← 上一集：[084（磁偶極在外加非均勻靜磁場中的受力）](084-magnetic-dipole-force-nonuniform-field.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[086（磁化物質所產生的磁向量勢）](086-vector-potential-of-magnetized-object.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 85 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（19:05，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.3（SI 單位制）

---

## 本集概要

1. **古典束縛電子軌道模型解釋反磁現象（Diamagnetism）**：假設電子（電荷 $-e$、質量 $m_e$）繞原子核作半徑 $R$ 之等速率圓周運動；施加沿 $+z$ 的弱外加靜磁場 $\Delta\vec{B}$ 後，向心磁力迫使電子加速 $\Delta v = \frac{e R \Delta B}{2 m_e} > 0$，造成感應磁偶極矩增量 $\Delta\vec{m} = -\frac{e^2 R^2}{4 m_e}\Delta\vec{B}$ 必與 $\Delta\vec{B}$ **反向**；並誠實點出古典模型之兩大缺陷（非正確量子圖像、無法處理電子自旋），另佈置「改帶正電」習題驗證結果與電荷正負無關。
2. **暫離靜場：以法拉第電磁感應定律驗證「半徑不變假設」與「誰在做功？」**：磁力不做功，電子增加之動能係源自開啟 $\Delta\vec{B}$ 過程中磁通量變化感應出的**感應電場 $\vec{E}_{\text{感}}$**；依冷次定律與定量計算證明感應電場所做之正功恰好等於 $\Delta K \approx m_e v\Delta v$，且對應的 $\Delta v$ 精準維持軌道半徑 $R$ 不變！
3. **順磁與反磁之對比總結**：反磁現象普遍存在於所有原子中但強度極弱；若原子總磁偶極矩不為零則順磁效應蓋過反磁，唯有原子總磁偶極矩為零時方顯現反磁現象。

---

## 1. 古典電子軌道模型推導反磁現象

[▶ 00:00](https://youtu.be/HZinJ7oYbgE?t=0) 對應 Griffiths §6.1.3 Eqs. (6.4)–(6.8)（pp. 271–273）。講者開宗明義坦言：電子繞核作等速率圓周運動並非正確的量子物理圖像，但卻極具直觀、足以說明反磁現象的普遍性。

### 1.1 未加外加磁場（原狀態）

- 設束縛電子（帶電量 $-e$，$e > 0$，質量 $m_e$）在水平面內繞原子核作半徑為 $R$、速率為 $v$ 的逆時針等速率圓周運動（$+z$ 軸垂直軌道面向上）。
- **向心力平衡（第一式）**：庫侖靜電吸引力 $F_e$ 提供向心力：
  $$F_e = m_e\frac{v^2}{R} \tag{1}$$
- **軌道磁偶極矩**：電流大小 $I = \frac{e v}{2\pi R}$，因電子帶負電，電流方向與運動方向相反（順時針），故磁偶極矩指向 $-z$：
  $$\vec{m} = -\frac{1}{2} e v R \vec{e}_z$$

### 1.2 施加弱外加磁場 $\Delta\vec{B} = \Delta B\,\vec{e}_z$（$\Delta B > 0$）

[▶ 02:14](https://youtu.be/HZinJ7oYbgE?t=134)
- 緩慢加上沿 $+z$ 方向的弱外加靜磁場 $\Delta\vec{B}$。電子額外受到羅倫茲磁力 $-e\left(\vec{v}\times\Delta\vec{B}\right)$，方向指向**圓心（向心方向）**！
- 先暫設軌道半徑 $R$ 保持不變（將於 §2 以法拉第定律嚴格證明此假設合理！），此時速率變為 $\bar{v} = v + \Delta v$，向心力平衡變為（第二式）：
  $$F_e + e \bar{v} \Delta B = m_e\frac{\bar{v}^2}{R} \tag{2}$$
- **弱場近似（$\left|\Delta v\right| \ll v$）** [▶ 04:18](https://youtu.be/HZinJ7oYbgE?t=258)：
  將 $\bar{v} = v + \Delta v$ 代入式 (2)，略去二階小量 $\left(\Delta v\right)^2$ 與 $\Delta v\Delta B$：
  $$F_e + e v \Delta B \approx m_e\frac{v^2 + 2v\Delta v}{R}$$
  將式 (2) 減去式 (1)，消去 $F_e$ 與 $m_e\frac{v^2}{R}$：
  $$e v \Delta B \approx \frac{2 m_e v \Delta v}{R} \implies \Delta v = \frac{e R \Delta B}{2 m_e} > 0$$
- **感應磁偶極矩增量 $\Delta\vec{m}$** [▶ 06:22](https://youtu.be/HZinJ7oYbgE?t=382)：
  新磁偶極矩為 $\vec{\bar{m}} = -\frac{1}{2}e\bar{v}R\vec{e}_z$，故變化量為：
  $$\Delta\vec{m} = \vec{\bar{m}} - \vec{m} = -\frac{1}{2}e\left(\Delta v\right) R\vec{e}_z = -\frac{e^2 R^2}{4 m_e}\Delta\vec{B}$$
  **結論**：感應出的磁偶極矩變化量 $\Delta\vec{m}$ 永遠與外加磁場 $\Delta\vec{B}$ **方向相反**，這正是**反磁現象（diamagnetism）**！

### 1.3 模型檢討與課後習題

[▶ 08:28](https://youtu.be/HZinJ7oYbgE?t=508)
- **模型兩大缺陷**：（一）古典圓周軌道圖像是錯誤的（真實反磁性屬量子現象）；（二）僅能勉強說明**軌道角動量**貢獻，對**電子自旋**磁偶極矩完全失效。
- **課後習題** [▶ 09:32](https://youtu.be/HZinJ7oYbgE?t=572)：假想繞核打圈的粒子改帶**正電荷 $+e$**，重走上述推導流程，驗證結果依然是**反磁**（$\Delta\vec{m}$ 與 $\Delta\vec{B}$ 反向）——反磁現象與電荷正負號無關，更具普遍性！

---

## 2. 法拉第定律解謎：誰對電子做功？為何半徑 $R$ 不變？

[▶ 11:04](https://youtu.be/HZinJ7oYbgE?t=664) 上述推導遺留兩個深刻疑問：（1）電子速率由 $v$ 增至 $v + \Delta v$，動能增加了，磁力不做功，究竟**誰對電子做正功**？（2）憑什麼假設軌道**半徑 $R$ 不變**？

為此須暫時離開靜磁學，動用時變場的**法拉第電磁感應定律**（對應 Griffiths §6.1.3 註腳 3 與 Problem 7.52）：

1. **開啟磁場感應出電場（冷次定律定方向）** [▶ 12:39](https://youtu.be/HZinJ7oYbgE?t=759)：
   在 $t = 0$ 至 $t = \Delta t$ 期間，外加磁場由 $0$ 增至 $\Delta B\,\vec{e}_z$，穿過電子軌道面的磁通量增加 $\Delta\Phi_m = \pi R^2 \Delta B$。依 $\oint \vec{E}_{\text{感}}\cdot d\vec{\ell} = -\frac{d\Phi_m}{dt}$，感應電場 $\vec{E}_{\text{感}}$ 沿**順時針**方向（阻止磁通量增加）；因電子帶負電（$-e$），所受電場力 $-e\vec{E}_{\text{感}}$ 指向**逆時針**，與電子運動同向，對電子做**正功**！
2. **定量驗證動能增量與半徑不變** [▶ 15:13](https://youtu.be/HZinJ7oYbgE?t=913)：
   由圓周對稱性得感應電場大小：
   $$2\pi R E_{\text{感}} = \pi R^2 \frac{\Delta B}{\Delta t} \implies E_{\text{感}} = \frac{R}{2}\frac{\Delta B}{\Delta t}$$
   在時段 $\Delta t$ 內，感應電場力對電子所做之正功（亦等於切向加速度所生的速度增量）為：
   $$\Delta W_{\text{感}} = \left(e E_{\text{感}}\right)\left(v\Delta t\right) = \frac{1}{2} e R v \Delta B$$
   將 §1.2 求得的 $e R \Delta B = 2 m_e \Delta v$ 代入：
   $$\Delta W_{\text{感}} = m_e v \Delta v \approx \frac{1}{2}m_e\left(v + \Delta v\right)^2 - \frac{1}{2}m_e v^2 = \Delta K$$
   - **結論**：真正對電子做正功的是開啟磁場時產生的**感應電場**（磁力始終不做功！）；而且此感應電場加速電子後達到的新速率 $v + \Delta v$，恰好使 $m_e\frac{\left(v+\Delta v\right)^2}{R} = F_e + e\bar{v}\Delta B$ 精準成立，自動維持軌道半徑 $R$ 保持不變！

---

## 3. 順磁與反磁現象總結對比

[▶ 17:51](https://youtu.be/HZinJ7oYbgE?t=1071)
- **反磁現象**：普遍存在於一切原子中，但強度極弱；
- **順磁物質**：若組成原子的固有總磁偶極矩不為零，外加磁場下的順磁排列效應遠強於反磁，會將反磁現象蓋過去；
- **反磁物質**：唯有當原子固有總磁偶極矩為零（順磁效應缺席）時，這股普遍而微弱的反磁現象才會顯現出來。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 反磁效應（軌道模型） | $\Delta v = \frac{e R \Delta B}{2 m_e}$，$\Delta\vec{m} = -\frac{e^2 R^2}{4 m_e}\Delta\vec{B}$ | $\Delta\vec{m}$ 恆與 $\Delta\vec{B}$ 反向；與電荷正負號無關 |
| 能量與半徑不變之謎 | $E_{\text{感}} = \frac{R}{2}\frac{\Delta B}{\Delta t} \implies \Delta W_{\text{感}} = m_e v\Delta v \approx \Delta K$ | 係開啟磁場時感應電場做功（磁力不做功），恰維持半徑 $R$ 不變 |
| 順磁 vs. 反磁 | 原子總磁偶極矩 $\neq 0 \to$ 順磁主導；$= 0 \to$ 顯現反磁 | 反磁普遍存在但極弱；古典模型無法解釋電子自旋 |
