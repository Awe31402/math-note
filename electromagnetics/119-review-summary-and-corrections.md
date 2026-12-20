---
course: 電磁學（三）（中興大學物理系）
episode: 119
lecture: 電磁學（三）7-1 複習整理與補充修正
date: 2021-11-04（YouTube 上傳日）
video: https://youtu.be/9J97UEDrcmU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1–§9.4.2（pp. 412–417，導體中電磁波、表面無自由面電流論證、高／低頻趨膚深度對比與理想導體邊界條件）（PDF pp. 431–436）
---

# 第 119 集 · 電磁學（三）7-1：複習整理與補充修正（歐姆導體表面 $\vec{K}_f = \vec{0}$ 論證、推翻並修正第 117 集「高頻損耗較小」誤論、良導體小參數展開、羅必達法則證理想導體內 $\vec{B} = \vec{0}$）[▶ 影片](https://youtu.be/9J97UEDrcmU)

← 上一集：[118（電磁波向導體入射）](118-em-wave-incident-on-conductor.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[120（電磁波對介質的極化）](120-em-wave-polarization-of-media.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 119 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:06:49，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1–§9.4.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充、自省修正與伏筆提醒
> - `【課本補充】` 課本對應論證與數值細節核對
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集數段安靜板書／學生發問空檔出現 whisper 幻覺字幕（`25:30–26:15`、`28:43–29:35`、`31:20–33:35`、`41:20–41:35`、`1:06:45` 出現「中文字幕志愿者 李宗盛」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「谢谢观看」「寶貝」「鏡頭也會變得太爽了」等），正文略過。另 `29:40` 講者請攝影同學移動鏡頭更正板書筆誤時呼喚了學生暱稱／姓名，正文依慣例省略。其餘聽錯：「不良導體／良導體」→ 不良导体／两导体／量导体／粮导体、「複介電常數 $\tilde{\varepsilon}_2$」→ Y2推头、「倒數」→ 导数、「羅必達法則」→ Lopita法则、「死翹翹」→ 撕翘翘、「無窮大」→ 任务重大／郑无穷大、「漏講」→ 漏讲（正確）。

---

## 本集概要

本集系統複習第六週（[第 116–118 集](116-em-waves-in-conductors-2.md)）電磁波在導體中傳播與向導體表面入射的三大區段（一般導體 $\to$ 良導體 $\to$ 理想導體），並做出**五項極關鍵的補充與勘誤**：
1. **補充一（對[第 118 集](118-em-wave-incident-on-conductor.md) `26:40–27:40`）**：補證「滿足歐姆定律且電導率 $\sigma_c$ 有限的導體表面，傳導面電流密度必為 $\vec{K}_f = \vec{0}$」，從而合法化 $\vec{H}_\parallel$ 連續；但特別強調此論證**不適用於理想導體（$\sigma_c \to +\infty$）**！
2. **勘誤一（對[第 117 集](117-em-waves-in-conductors-3.md) `03:45–04:00`）**：修正介質內光速 $\frac{c}{n} = \frac{1}{\sqrt{\varepsilon_2\mu_2}}$（先前漏了 $\mu_2 / \mu_0$）。
3. **重大勘誤二（推翻並修正[第 117 集](117-em-waves-in-conductors-3.md) `06:00–10:00`「高頻電磁波損耗較小」誤論！）**：指出 $\frac{\sigma_c}{\omega\varepsilon_2}$ 雖呈現相對性，但衰減常數 $\beta$ 前方還乘了一個額外的 $\omega$ 因子！以特徵角頻率 $\omega_0 \equiv \frac{\sigma_c}{\varepsilon_2}$ 實算超低頻（$10^{-6}\omega_0$）、普通頻（$\omega_0$）、超高頻（$10^{+6}\omega_0$）之 $\beta$，徹底證明**對固定良導體而言，高頻電磁波的 $\beta$ 更大、穿透深度更淺、衰減與損耗反而更大**！
4. **補充二（對[第 118 集](118-em-wave-incident-on-conductor.md) `26:40–29:30`）**：規範示範良導體反射振幅比之小參數（$\frac{\omega\varepsilon_2}{\sigma_c}$）逐階展開，不再草率跳步。
5. **理想導體深層辨析（羅必達法則證 $\vec{B} = \vec{0}$）**：化解「良導體內 $\left|\vec{B}\right|/\left|\vec{E}\right| \propto \sqrt{\sigma_c} \to +\infty$，為何理想導體內磁場仍歸零？」之疑問——因磁場乘上指數衰減因子 $e^{-\beta z}$，於 $z > 0$ 時呈現 $\infty\times 0$，由羅必達法則知指數衰減徹底壓倒根號成長，故 $\vec{B}$ 亦歸零！最後完整整理理想導體表面四條邊界條件。

---

## 1. 第一黑板：一般導體複習與兩項關鍵補充

[▶ 00:00](https://youtu.be/9J97UEDrcmU?t=0)

### 1.1 一般導體（$\sigma_c > 0$ 任意，固定 $\omega$）重點回顧

- 外部介質 1 為絕緣介質或真空，右側介質 2 為一般導體（$+z$ 軸垂直界面指向導體內部）；
- 導體複介電常數 $\tilde{\varepsilon}_2 = \varepsilon_2 + i\frac{\sigma_c}{\omega}$，複波向量 $\vec{k}'' = \vec{\alpha} + i\vec{\beta}$，由界面連接條件證得 $\vec{\beta} = \beta\vec{e}_z$ 必垂直界面，故 $\vec{\alpha}$ 與 $\vec{\beta}$ 之夾角即折射角 $\theta_2$；
- 空間因子化為 $e^{-\beta z}e^{i\left(\vec{\alpha}\cdot\vec{r} - \omega t\right)}$（沿 $\vec{\alpha}$ 簡諧傳播、沿 $+z$ 指數衰減，穿透深度 $\delta = \frac{1}{\beta}$）；
- 穩定態 $\rho_f = 0 \implies$ 橫波條件 $\vec{k}''\cdot\vec{E}_0 = 0$ 與 $\vec{k}''\cdot\vec{B}_0 = 0$（補提醒上週漏強調）；法拉第定律給出電、磁相對相位角（若 $\vec{\alpha} \nparallel \vec{\beta}$ 則各分量間相對相位角非常複雜）。
- 【口頭】**伏筆敲腦袋** [▶ 05:45](https://youtu.be/9J97UEDrcmU?t=345)：別以為只要 $\vec{k}\cdot\vec{k}$ 是實數就天下太平！**萬一 $\vec{k}\cdot\vec{k}$ 是負實數**，$\vec{k}$ 就會成為純虛數向量，照樣出現怪現象（為後續電漿頻率／波導管截止現象埋伏筆）！

### 1.2 補充一（對[第 118 集](118-em-wave-incident-on-conductor.md) `26:40–27:40`）：為何滿足歐姆定律之導體表面 $\vec{K}_f = \vec{0}$？

[▶ 11:29](https://youtu.be/9J97UEDrcmU?t=689)（對應 Griffiths §9.4.2 p. 416）

推導向導體入射的反射振幅比時，同時使用了 $\vec{E}_\parallel$ 連續與 $\vec{H}_\parallel$ 連續——但後者成立的前提是導體表面**沒有傳導面電流密度（$\vec{K}_f = \vec{0}$）**！為何如此？

- **反證法論證** [▶ 14:04](https://youtu.be/9J97UEDrcmU?t=844)：
  1. 若導體表面存在有限強度的傳導面電流 $\vec{K}_f \neq \vec{0}$，則將其視為極薄表層中的體電流密度 $\vec{J}_f$ 時，$\vec{J}_f$ 在表面必然**發散**；
  2. 對滿足歐姆定律 $\vec{J}_f = \sigma_c\vec{E}$ 且電導率 $\sigma_c$ 為**有限正實數**的導體，這將逼出表面電場 $\vec{E} = \frac{\vec{J}_f}{\sigma_c}$ 發散——違反「物理量強度不得發散」的基本原則！
  3. 因此 $\vec{J}_f$ 必有限，對應於零厚度幾何表面上的面電流必為 **$\vec{K}_f = \vec{0}$**，故 $\vec{H}_\parallel$ 跨界面連續完全合法！
- **重要例外（不適用於理想導體！）** [▶ 16:40](https://youtu.be/9J97UEDrcmU?t=1000)：對**理想導體（$\sigma_c \to +\infty$）**，有限不發散的電場乘上無窮大電導率仍可產生發散的 $\vec{J}_f$、亦即有限的面電流 $\vec{K}_f \neq \vec{0}$，因此理想導體表面**允許存在傳導面電流**！

---

## 2. 第二黑板：良導體複習與兩項重要勘誤＋小參數展開補充

[▶ 18:15](https://youtu.be/9J97UEDrcmU?t=1095)

- **良導體複習**：固定 $\omega$、取 $\sigma_c$ 很大 $\implies$ 折射角 $\theta_2 \to 0^+$，故可近似視 $\vec{\alpha} \parallel \vec{\beta} \parallel \vec{e}_z$（順便補充：即使是一般導體，若為**垂直入射 $\theta_1 = 0$**，則 $\theta_2 = 0$，同樣精確有 $\vec{\alpha} \parallel \vec{\beta}$！）；$\alpha \approx \beta \approx \sqrt{\frac{\omega\mu_2\sigma_c}{2}}$，電與磁相對相位角趨近 $45^\circ$，穿透深度 $\delta = \frac{1}{\beta}$ 很短。
  - （註：`29:40` 講者當場更正板書將「$\sigma_c$ 很大」誤寫成「很小」之筆誤。）

### 2.1 勘誤一（對[第 117 集](117-em-waves-in-conductors-3.md) `03:45–04:00`）：介質內光速表達式

[▶ 26:17](https://youtu.be/9J97UEDrcmU?t=1577) 更正上週筆誤：折射率為 $n = \sqrt{\frac{\varepsilon_2\mu_2}{\varepsilon_0\mu_0}}$（不可遺漏 $\mu_2 / \mu_0$），故良導體內參考光速應寫為：
$$\frac{c}{n} = \frac{1}{\sqrt{\varepsilon_2\mu_2}}$$

### 2.2 重大勘誤二（推翻並修正[第 117 集](117-em-waves-in-conductors-3.md) `06:00–10:00`「高頻損耗較小」誤論！）

[▶ 33:39](https://youtu.be/9J97UEDrcmU?t=2019)–[▶ 50:23](https://youtu.be/9J97UEDrcmU?t=3023)

- **先前錯誤何在？** 第 117 集因看到 $\tilde{\varepsilon}_2 = \varepsilon_2 + i\frac{\sigma_c}{\omega}$ 虛部僅含比值 $\frac{\sigma_c}{\omega}$，過度無限上綱宣稱「固定導體時，高頻電磁波等價於弱導電，因此**損耗較小**」。
- **正確判準**：電磁波在導體內傳播的衰減與損耗快慢，最重要指標是**衰減常數 $\beta$**（或其倒數**穿透深度 $\delta = \frac{1}{\beta}$**）：
  $$\beta = \frac{\omega\sqrt{\varepsilon_2\mu_2}}{\sqrt{2}}\sqrt{-1 + \sqrt{1 + \left(\frac{\sigma_c}{\omega\varepsilon_2\cos\theta_2}\right)^2}}$$
  關鍵在於根號前方還**額外乘了一個 $\omega$ 因子**，它並未與 $\sigma_c$ 構成比值，打破了單純的 $\sigma_c / \omega$ 相對性！
- **定量打臉檢驗（固定良導體 $\sigma_c$，取垂直入射或良導體 $\cos\theta_2 \approx 1$）** [▶ 38:51](https://youtu.be/9J97UEDrcmU?t=2331)：
  令特徵角頻率 $\omega_0 \equiv \frac{\sigma_c}{\varepsilon_2}$（量綱為時間倒數），代入三個跨 12 個數量級的頻率計算 $\beta$：

| 頻率區段 | 角頻率 $\omega$ | $\beta$ 近似值（單位：$\omega_0\sqrt{\varepsilon_2\mu_2}$） | 穿透深度 $\delta = 1/\beta$ 與衰減特徵 |
|---|---|---|---|
| **超低頻** | $\omega = 10^{-6}\omega_0$ | $\beta \approx \dfrac{10^{-3}}{\sqrt{2}}\,\omega_0\sqrt{\varepsilon_2\mu_2}$ | **穿透極深**、衰減極慢（損耗小） |
| **普通頻率** | $\omega = \omega_0$ | $\beta \approx \dfrac{\sqrt{\sqrt{2}-1}}{\sqrt{2}}\,\omega_0\sqrt{\varepsilon_2\mu_2} \approx \dfrac{0.64}{\sqrt{2}}\,\omega_0\sqrt{\varepsilon_2\mu_2}$ | 中等衰減 |
| **超高頻** | $\omega = 10^{+6}\omega_0$ | $\beta \approx \dfrac{1}{2}\,\omega_0\sqrt{\varepsilon_2\mu_2} = \dfrac{\sigma_c}{2}\sqrt{\dfrac{\mu_2}{\varepsilon_2}}$（※） | **穿透極淺**、衰減極快（損耗大，比超低頻大近千倍！） |

> ※ **【課本補充／計算核對】**：逐字稿 `46:45–47:16` 講者口算超高頻時由 $\sqrt{1 + 10^{-12}} - 1 \approx \frac{1}{2}\cdot 10^{-12}$ 開根號得 $\frac{1}{\sqrt{2}}\cdot 10^{-6}$，再乘外頭的 $\frac{1}{\sqrt{2}}$ 應得係數 $\frac{1}{2}$（對應 Griffiths Prob. 9.20(a) 弱導電／高頻極限 $\delta = \frac{2}{\sigma_c}\sqrt{\frac{\varepsilon_2}{\mu_2}}$），口頭誤說成係數 $1$；無論 $\frac{1}{2}$ 或 $1$，超高頻之 $\beta$ 均比超低頻大將近一千倍，完全推翻上週「高頻損耗較小」之誤論！

### 2.3 補充二（對[第 118 集](118-em-wave-incident-on-conductor.md) `26:40–29:30`）：良導體反射振幅比之規範小參數展開

[▶ 50:53](https://youtu.be/9J97UEDrcmU?t=3053)

上週推導 $\vec{E}_{\text{入}} \perp \text{POI}$（$\mu_1 = \mu_2$）良導體反射振幅比時，過快直接把 $\tilde{\varepsilon}_2 = \varepsilon_2 + i\frac{\sigma_c}{\omega}$ 中的 $\varepsilon_2$ 扔掉；規範作法應顯式抽出**小參數** $\eta \equiv \frac{\omega\varepsilon_2}{\sigma_c} \ll 1$ 並分清展開階數：
$$\sqrt{\tilde{\varepsilon}_2} = \sqrt{i\frac{\sigma_c}{\omega}}\sqrt{1 - i\frac{\omega\varepsilon_2}{\sigma_c}} \approx \sqrt{\frac{\sigma_c}{\omega}}\left(\frac{1+i}{\sqrt{2}}\right)\left(1 - \frac{i}{2}\frac{\omega\varepsilon_2}{\sigma_c}\right)$$
分子分母同除以 $\sqrt{\frac{\sigma_c}{\omega}}\left(\frac{1+i}{\sqrt{2}}\right)\cos\theta_2$ 後，即可清晰辨別各項量級順序：
$$1\;\text{（第 0 階）} \;\gg\; \sqrt{\frac{\omega\varepsilon_1}{\sigma_c}}\;\text{（小參數 } 1/2 \text{ 階）} \;\gg\; \frac{\omega\varepsilon_2}{\sigma_c}\;\text{（小參數 1 階）}$$
最粗略近似下反射係數 $R = 1 - \text{（小參數）} \to 1$，絕大部分入射能量皆被良導體反射。

---

## 3. 第三黑板：理想導體（$\sigma_c \to +\infty$）與羅必達法則證 $\vec{B} = \vec{0}$

[▶ 56:39](https://youtu.be/9J97UEDrcmU?t=3399)

- **理想導體畫圖提醒**：在理想導體（$\sigma_c \to +\infty$）內穿透深度 $\delta = \frac{1}{\beta} = 0$，電磁波「一進去就死翹翹」，故示意圖上**不應再畫出導體內部的折射波箭頭**，以免引人誤會。
- **深刻釋疑：既然良導體內 $\left|\vec{B}\right|/\left|\vec{E}\right| \propto \sqrt{\sigma_c} \to +\infty$，為何理想導體內磁場仍然歸零？** [▶ 59:15](https://youtu.be/9J97UEDrcmU?t=3555)
  - 檢視導體內部深度 $z > 0$ 處的磁場強度，它同時包含兩項競爭因子：
    $$\left|\vec{B}\left(z\right)\right| \;\propto\; \underbrace{\sqrt{\frac{\mu\sigma_c}{\omega}}}_{\to\,+\infty} \cdot \underbrace{\exp\left(-\sqrt{\frac{\omega\mu\sigma_c}{2}}\,z\right)}_{\to\,0^+}$$
  - 當 $\sigma_c \to +\infty$（且 $z > 0$）時，呈現「$\infty \times 0$」不定型；由大一微積分**羅必達法則（L'Hôpital's rule）**，指數衰減遠比平方根成長強大，故極限精確為 **$0$**！
  - 因此理想導體內部處處皆有 $\vec{E} = \vec{0},\; \vec{B} = \vec{0},\; \vec{D} = \vec{0},\; \vec{H} = \vec{0}$。
- **理想導體表面的四條邊界條件總整理** [▶ 1:03:31](https://youtu.be/9J97UEDrcmU?t=3811)（介質 1 為外部絕緣體／真空，介質 2 為理想導體，法向單位向量 $+\vec{e}_z$ 由介質 1 **指向理想導體內部**）：
  1. $\vec{E}_{1\parallel} = \vec{0}$（表面切向電場必為零）
  2. $B_{1\perp} = 0$（表面法向磁場必為零）
  3. $D_{1\perp} = -\sigma_f$（由 $D_{2\perp} - D_{1\perp} = \sigma_f$ 且 $D_{2\perp} = 0$ 得；正負號對應 $+\vec{e}_z$ 指向導體內部）
  4. $\vec{H}_{1\parallel} = \vec{e}_z\times\vec{K}_f$（由 $\vec{H}_{2\parallel} - \vec{H}_{1\parallel} = \vec{K}_f\times\vec{e}_z$ 且 $\vec{H}_{2\parallel} = \vec{0}$ 得 $-\vec{H}_{1\parallel} = \vec{K}_f\times\vec{e}_z \implies \vec{H}_{1\parallel} = \vec{e}_z\times\vec{K}_f$）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」7-1 錄影逐字稿（whisper large-v3-turbo，1:06:49）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4.1–§9.4.2 整理。*
