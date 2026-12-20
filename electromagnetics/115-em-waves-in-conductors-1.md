---
course: 電磁學（三）（中興大學物理系）
episode: 115
lecture: 電磁學（三）5-3 電磁波在導體中的傳播
date: 2021-11-01（YouTube 上傳日）
video: https://youtu.be/79e2jKSlavg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1 Electromagnetic Waves in Conductors（pp. 412–414，Eqs. 9.117–9.126，自由電荷鬆弛衰減、導體波動方程與複波向量）（PDF pp. 431–433）
---

# 第 115 集 · 電磁學（三）5-3：電磁波在導體中的傳播（自由電荷指數衰減過渡態、導體波動方程與時間不可逆耗散、複介電常數 $\tilde{\varepsilon}$、複波向量 $\vec{k} = \vec{\alpha} + i\vec{\beta}$ 與「二方程三未知數」懸念）[▶ 影片](https://youtu.be/79e2jKSlavg)

← 上一集：[114（全反射（續））](114-total-internal-reflection-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[116（電磁波在導體中的傳播（續））](116-em-waves-in-conductors-2.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 115 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（52:56，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（靜電平衡過渡直觀、熱傳導倒放比喻、絕緣體 vs. 導體耗散機制）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集有多段安靜板書／學生提問空檔出現 whisper 幻覺字幕（`14:17–15:15`、`31:50–34:50`、`38:39–41:35`、`45:32–46:00`、`48:50–49:45` 出現「中文字幕 李宗盛」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「谢谢观看」「以上で終わります」「中热／舞蹈」等），正文略過。其餘聽錯：「自由電荷 $\rho_f$」→ Role F／Rule F、「電導率 $\sigma_c$」→ 电导律 SigmaC、「複介電常數 $\tilde{\varepsilon}$」→ ipsilon twitto／epsilon推透／イプチュート／y推头、「暫態／穩定態」→ 站态／稳定态、「時間反演不對稱」→ 时间反射不对称、「一階偏微」→ 一次片尾／篇围、「絕緣介質」→ 绝缘戒指、「假微觀」→ 假为观、「良導體」→ 量导体、「複數值向量」→ 负数值向量、「兩倍」→ 量倍。

---

## 本集概要

1. **補交代靜電平衡的「中間過渡過程」**：在線性、均勻、各向同性且滿足歐姆定律（$\vec{J}_f = \sigma_c\vec{E}$）的最簡單導體中，聯立高斯定律、歐姆定律與自由電荷守恆，導得導體內部自由電荷隨時間呈指數衰減 $\rho_f\left(\vec{r}, t\right) = \rho_f\left(\vec{r}, 0\right)e^{-\frac{\sigma_c}{\varepsilon}t}$；一般金屬 $\frac{\sigma_c}{\varepsilon} \sim 10^{17}\,\mathrm{s}^{-1}$，故僅約 $10^{-17}\,\mathrm{s}$ 即迅速退至表面、進入 $\rho_f = 0$ 的穩定態。同時澄清此處正實數 $\varepsilon$ 是複介電常數 $\tilde{\varepsilon}$ 的實部。
2. **導體內部波動方程、時間不可逆與耗散物理機制**：推導出多出一階時間偏微項 $-\mu\sigma_c\frac{\partial}{\partial t}$ 的波動方程。點出該項破壞**時間反演對稱**，代表**時間不可逆的耗散過程**（類比熱傳導方程）；從微觀直觀對比絕緣體（束縛電子無法吸收能量）與導體（自由導電電荷受電場做正功吸收電磁波能量，再碰撞轉為歐姆熱）。
3. **單頻波與導體複介電常數 $\tilde{\varepsilon}$**：代入 $e^{-i\omega t}$ 自然整合出複介電常數 $\tilde{\varepsilon} = \varepsilon + i\frac{\sigma_c}{\omega}$，虛部正比於導電能力（絕緣體為 $0$，理想導體趨 $+\infty$）。
4. **複數波向量 $\vec{k} = \vec{\alpha} + i\vec{\beta}$ 與結尾懸念**：代入單頻平面波得 $\vec{k}\cdot\vec{k} = \omega^2\mu\tilde{\varepsilon}$；將一般複向量拆成兩個實向量 $\vec{\alpha} + i\vec{\beta}$（不預先假設同向，夾角設為 $\theta$），比對實部與虛部竟得「**兩條方程解三個未知數（$\left|\vec{\alpha}\right|, \left|\vec{\beta}\right|, \theta$）**」，留作懸念待下集揭曉！

---

## 1. 靜電平衡「中間過渡過程」：導體內部自由電荷指數衰減

[▶ 00:00](https://youtu.be/79e2jKSlavg?t=0)

回顧電磁學（一）靜電平衡時僅從結果論斷「人為置於導體內的自由電荷最終全跑到表面」，當時稱中間為「亂七八糟的時變過程」；現在針對**最簡單導體**（線性、均勻、各向同性且滿足歐姆定律）可精確解出！

### 1.1 數學推導與物理直觀

[▶ 03:41](https://youtu.be/79e2jKSlavg?t=221) 設 $t = 0$ 時在導體內部任意處人為放置初始自由電荷分佈 $\rho_f\left(\vec{r}, 0\right)$，聯立三式：
1. 高斯定律：$\nabla\cdot\vec{E} = \dfrac{\rho_f}{\varepsilon}$；
2. 歐姆定律：$\vec{J}_f = \sigma_c\vec{E} \implies \nabla\cdot\vec{J}_f = \sigma_c\nabla\cdot\vec{E} = \dfrac{\sigma_c}{\varepsilon}\rho_f$；
3. 自由電荷局域守恆：$\nabla\cdot\vec{J}_f = -\dfrac{\partial\rho_f}{\partial t}$。

合併得只對時間偏微（$\vec{r}$ 僅為旁觀參數）的一階方程（其中的**負號**來自電荷守恆，至關重要！）：
$$\frac{\partial\rho_f\left(\vec{r}, t\right)}{\partial t} = -\frac{\sigma_c}{\varepsilon}\rho_f\left(\vec{r}, t\right) \implies \rho_f\left(\vec{r}, t\right) = \rho_f\left(\vec{r}, 0\right)\,e^{-\frac{\sigma_c}{\varepsilon}t}$$

- **物理意義**：因 $\sigma_c > 0,\; \varepsilon > 0$，無論最初如何擺放，導體內部任意處之 $\rho_f$ 皆隨時間指數衰減至零；由自由電荷守恆知電荷不可能憑空消失，**只能全數跑到導體表面**！
- 【口頭】**直觀圖像** [▶ 08:59](https://youtu.be/79e2jKSlavg?t=539)：於導體內部放置正電荷 $\to$ 高斯定律生向外輻射之 $\vec{E}$ $\to$ 歐姆定律 $\vec{J}_f = \sigma_c\vec{E}$ 立即產生同向向外之傳導電流將正電荷帶走 $\to$ 處處接力往外驅趕，直到抵達表面無路可退為止。
- **記號澄清（為何此處 $\varepsilon > 0$ 是實數？）** [▶ 12:05](https://youtu.be/79e2jKSlavg?t=725)：先前多次預告「導體的 $\varepsilon$ 有虛部」，其實帶虛部的是後文將導出的**複介電常數 $\tilde{\varepsilon}$**（講者稱 epsilon tilde）；而此處的 $\varepsilon > 0$ 是 $\tilde{\varepsilon}$ 的**實部**，兩者毫無矛盾！
- **一般金屬的驚人衰減速率** [▶ 15:17](https://youtu.be/79e2jKSlavg?t=917)：一般金屬（如銅、鋁）的 $\frac{\sigma_c}{\varepsilon} \sim 10^{17}\,\mathrm{s}^{-1}$，意即只需 $t \sim 10^{-17}\,\mathrm{s}$ 就已將內部自由電荷衰減至 $e^{-1}$ 倍；等個 1 秒早已徹底進入穩定態！

---

## 2. 導體內部波動方程、時間不可逆與耗散機制

[▶ 17:58](https://youtu.be/79e2jKSlavg?t=1078)

### 2.1 穩定態無自由體電荷之波動方程

進入穩定態後，不失一般性可令導體內部 $\rho_f = 0$（暫不管遙遠邊界），四條麥克斯韋方程為（安培定律代入 $\vec{J}_f = \sigma_c\vec{E}$）：
$$\nabla\cdot\vec{E} = 0, \qquad \nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \nabla\times\vec{B} - \mu\varepsilon\frac{\partial\vec{E}}{\partial t} = \mu\sigma_c\vec{E}$$

對法拉第定律兩側取旋度、代入 $\nabla\cdot\vec{E} = 0$ 與安培定律（磁場同理），得**導體波動方程**：
$$\left(\nabla^2 - \mu\varepsilon\frac{\partial^2}{\partial t^2} - \mu\sigma_c\frac{\partial}{\partial t}\right)\begin{pmatrix}\vec{E}\left(\vec{r}, t\right) \\ \vec{B}\left(\vec{r}, t\right)\end{pmatrix} = \vec{0}$$
（註：此式亦通用於絕緣介質與真空，只需代入 $\sigma_c = 0$ 即還原無耗散波動方程！）

### 2.2 一階時間偏微、時間不可逆與微觀耗散圖像

[▶ 21:34](https://youtu.be/79e2jKSlavg?t=1294)

- **時間反演對稱破缺 $\implies$ 不可逆耗散**：
  - 真空／絕緣介質波動方程僅含二階時間偏微 $\frac{\partial^2}{\partial t^2}$，具**時間反演對稱**，無能量耗散；
  - 導體多出一階時間偏微項 $-\mu\sigma_c\frac{\partial}{\partial t}$，破壞時間反演對稱，對應熱力學第二定律意義下的**時間不可逆耗散過程**！
  - 【口頭】類比熱傳導／擴散方程 $\frac{\partial T}{\partial t} = D\nabla^2 T$（$D > 0$）：自然界只見熱從高溫流向低溫，若拿 V8 攝影機錄下再倒放，絕不會在自然界看到熱從低溫流向高溫——數學根源正是一階時間偏微！
- **微觀直觀對比（為何絕緣體不耗散、導體會耗散？）** [▶ 26:46](https://youtu.be/79e2jKSlavg?t=1606)：
  - **絕緣介質**：僅有受原子核束縛的束縛電子，無法遠離原子核跑動，先天上無能力吸收電磁波能量，故電磁波在絕緣體中無耗散；
  - **導體**：富含可在導體內自由移動的導電電荷，電磁波之電場對其做正功增加其動能（能量由電磁波流出而耗散；導電電荷隨即碰撞晶格轉化為歐姆熱）。在古典「假微觀」層面上，即以現象項 $-\mu\sigma_c\frac{\partial}{\partial t}$ 描述。

---

## 3. 單頻波與導體複介電常數 $\tilde{\varepsilon}$

[▶ 31:00](https://youtu.be/79e2jKSlavg?t=1860)

採用複數表示法，考慮同頻之單頻電磁波 $\vec{E}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}\right)e^{-i\omega t}$、$\vec{B}\left(\vec{r}, t\right) = \vec{B}\left(\vec{r}\right)e^{-i\omega t}$（$\frac{\partial}{\partial t} \to -i\omega,\; \frac{\partial^2}{\partial t^2} \to -\omega^2$），代入導體波動方程並消去 $e^{-i\omega t}$：
$$\left(\nabla^2 + \omega^2\mu\varepsilon + i\omega\mu\sigma_c\right)\begin{pmatrix}\vec{E}\left(\vec{r}\right) \\ \vec{B}\left(\vec{r}\right)\end{pmatrix} = \vec{0}$$

刻意提出公因式 $\omega^2\mu$，將括號內整合定義為**導體的複介電常數 $\tilde{\varepsilon}$** [▶ 35:53](https://youtu.be/79e2jKSlavg?t=2153)：
$$\left(\nabla^2 + \omega^2\mu\tilde{\varepsilon}\right)\begin{pmatrix}\vec{E}\left(\vec{r}\right) \\ \vec{B}\left(\vec{r}\right)\end{pmatrix} = \vec{0}, \qquad \tilde{\varepsilon} \equiv \varepsilon + i\frac{\sigma_c}{\omega}$$

- **$\tilde{\varepsilon}$ 的物理意義**：
  - 實部 $\varepsilon > 0$（一般介電常數）；虛部 $\frac{\sigma_c}{\omega} > 0$ 正比於導電能力 $\sigma_c$；
  - 絕緣介質（$\sigma_c = 0$）：虛部為 $0$，$\tilde{\varepsilon} = \varepsilon$ 還原為實數；
  - 良導體（$\sigma_c$ 很大）至**理想導體（$\sigma_c \to +\infty$）**：虛部趨近 $+\infty$，實部 $\varepsilon$ 相對可忽略！

---

## 4. 單頻均勻平面行波、複波向量 $\vec{k} = \vec{\alpha} + i\vec{\beta}$ 與結尾懸念

[▶ 41:39](https://youtu.be/79e2jKSlavg?t=2499)

代入單頻均勻平面行波猜解 $\vec{E}\left(\vec{r}\right) = \vec{E}_0 e^{i\vec{k}\cdot\vec{r}}$（$\nabla^2 \to -\vec{k}\cdot\vec{k}$），消去指數因子與振幅得色散方程：
$$\vec{k}\cdot\vec{k} = \omega^2\mu\tilde{\varepsilon} = \omega^2\mu\varepsilon + i\omega\mu\sigma_c$$

- 等式右側為複數 $\implies$ 波向量 $\vec{k}$ 必為**複數值向量**（其虛部將在 $e^{i\vec{k}\cdot\vec{r}}$ 中製造指數衰減，正好反映導體內之能量耗散！）。
- **最一般複數波向量拆解** [▶ 46:02](https://youtu.be/79e2jKSlavg?t=2762)：將 $\vec{k}$ 的三個複數分量之實部與虛部分開，寫成兩個**實數值向量** $\vec{\alpha}$ 與 $\vec{\beta}$ 之組合：
  $$\vec{k} = \vec{\alpha} + i\vec{\beta}$$
  - **極重要提醒**：一般而言**沒有任何先驗理由假設 $\vec{\alpha}$ 與 $\vec{\beta}$ 同方向**！設兩實向量夾角為 $\theta$。
- **代入展開並比對實部與虛部** [▶ 50:51](https://youtu.be/79e2jKSlavg?t=3051)：
  $$\vec{k}\cdot\vec{k} = \left(\left|\vec{\alpha}\right|^2 - \left|\vec{\beta}\right|^2\right) + 2i\left(\vec{\alpha}\cdot\vec{\beta}\right) = \omega^2\mu\varepsilon + i\omega\mu\sigma_c$$
  比對實部與虛部得兩條實數方程：
  $$\begin{cases} \left|\vec{\alpha}\right|^2 - \left|\vec{\beta}\right|^2 = \omega^2\mu\varepsilon \\[6pt] 2\left|\vec{\alpha}\right|\left|\vec{\beta}\right|\cos\theta = \omega\mu\sigma_c \end{cases}$$
- **本集結尾懸念** [▶ 51:52](https://youtu.be/79e2jKSlavg?t=3112)：單頻波角頻率 $\omega$ 與導體參數 $\varepsilon, \mu, \sigma_c$ 皆為已知，但未知數共有**三個**（$\left|\vec{\alpha}\right|$、$\left|\vec{\beta}\right|$ 與夾角 $\theta$），方程卻只有**兩條**！兩個方程怎麼解三個未知數？留待下集（[第 116 集](116-em-waves-in-conductors-2.md)）詳解！

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」5-3 錄影逐字稿（whisper large-v3-turbo，52:56）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4.1 整理。*
