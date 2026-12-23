---
course: 理論力學（一）（中興大學物理系，林立）
episode: 25
lecture: 8-3（格林函數）
date: —
video: https://youtu.be/A3p68MJwqCw
notes: 課本 `Thornton & Marion` Ch. 3 §3.9 Eqs. (3.116)–(3.118) (p. 136)；物理方程「源／機制／場」架構、跨領域格林函數推廣、對稱性補遺與相位差曲線斜率為課堂核心補充
---

# 第 25 集 · 8-3：格林函數概念、物理方程統一觀點與第三章收尾 [▶ 影片](https://youtu.be/A3p68MJwqCw)

← 上一集：[24 任意的外在驅迫力與因果律](24-arbitrary-driving-force-and-causality.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[26](26-concept-of-functional.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 25 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（48:06，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.9, p. 136
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「格林函數」聽成「何林函／格林坦樹」、「算符」聽成「算數／算幅」、「因果律」聽成「因果率」、「源／場」聽成「圓／草／長」、「馬克斯威爾方程」聽成「馬斯威爾方程」、「冷次定律」聽成「等次定律」、「磁荷／磁流」聽成「磁鶴」、「Poisson 方程」聽成「Personal 方程」、「Laplace 方程」聽成「Laprass 方程」、「Delta 函數」聽成「調查函數／表達函數／標塔函數／表查函數」、「線性疊加」聽成「現性疊渣」、「聯心力」聽成「連心力」、「各向同性」聽成「各項同性」、「時間平移不變」聽成「時間平易不變」、「角動量守恆」聽成「攪動量受騰／找重量受控」、「$\tan^{-1}$」聽成「octangent／Aptangin」、「斜率」聽成「邪律」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `08:50–09:27`、`21:00–23:20`、`36:30–38:03` 與 `44:35–45:11` 為擦黑板與寫板書空檔，字幕出現雜訊幻覺，略過。

> 本集是第三章《一維簡諧振子》的最終回，重點不在繁複代數而在建立貫穿整個物理學的**格林函數（Green's function）核心觀念**：先從上一集的任意外力積分式把因果律吸收進 $G\left(t \mid t'\right)$，接著拉高視角用「**源（因／輸入）$\to$ 線性物理機制（黑盒子算符）$\to$ 場（果／輸出）**」統一解讀 Maxwell 方程組、Poisson 方程、波動方程、熱傳導方程與簡諧振子方程；再藉恆等式 $a\left(t\right) = \int_{-\infty}^{+\infty} dt'\,a\left(t'\right)\delta\left(t - t'\right)$ 給出格林函數的普適定義——**線性算符對單位強度點源 $\delta$ 的響應**，並釐清普通窄脈衝與 $\delta$ 函數脈衝的本質差別；最後補齊第五講對稱性與守恆律的提醒、兩處前期板書勘誤，以及共振相位差曲線 $\phi\left(\omega\right)$ 在 $\omega = \omega_0$ 處斜率為 $1/\beta$ 的繪圖要領。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 從任意外力積分解指認格林函數](#1-從任意外力積分解指認格林函數)
- [2. 物理學家的視角：場、算符（黑盒子）與源](#2-物理學家的視角場算符黑盒子與源)
  - [2.1 為何物理方程計較「誰放左邊、誰放右邊」？](#21-為何物理方程計較誰放左邊誰放右邊)
  - [2.2 各領域線性物理方程的統一對照](#22-各領域線性物理方程的統一對照)
- [3. 格林函數的普適定義與點源疊加](#3-格林函數的普適定義與點源疊加)
  - [3.1 單位強度點源與線性算符的格林函數](#31-單位強度點源與線性算符的格林函數)
  - [3.2 普通窄脈衝與 Delta 函數脈衝的差別](#32-普通窄脈衝與-delta-函數脈衝的差別)
- [4. 補遺與前期板書勘誤](#4-補遺與前期板書勘誤)
  - [4.1 點粒子系統三大對稱性與守恆律總補遺](#41-點粒子系統三大對稱性與守恆律總補遺)
  - [4.2 前期影片兩處板書筆誤勘誤](#42-前期影片兩處板書筆誤勘誤)
- [5. 補講：共振相位差曲線的繪圖要領與斜率](#5-補講共振相位差曲線的繪圖要領與斜率)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 將因果律吸收進 $G\left(t \mid t'\right)$、從積分解指認格林函數 | [▶ 00:00](https://youtu.be/A3p68MJwqCw?t=0) | §3.9 Eqs. (3.116)–(3.118) (p. 136) |
| 物理方程統一架構：線性算符（機制）$\times$ 場（果）$=$ 源（因） | [▶ 05:11](https://youtu.be/A3p68MJwqCw?t=311) | 【口頭】跨領域觀念總覽 |
| 格林函數的普適定義（點源 $\delta$ 的解）與靜電／波動對照 | [▶ 23:22](https://youtu.be/A3p68MJwqCw?t=1402) | 課堂深入補充 |
| 普通窄脈衝 vs. Dirac $\delta$ 函數脈衝 | [▶ 32:19](https://youtu.be/A3p68MJwqCw?t=1939) | §3.9 p. 133 註腳 |
| 第 5 講對稱性與守恆律補遺、前期板書筆誤勘誤 | [▶ 36:01](https://youtu.be/A3p68MJwqCw?t=2161) | 對應第 14、15、20、21 集 |
| 相位差曲線 $\phi\left(\omega\right)$ 的四個端點值與斜率 $\frac{1}{\beta}$ | [▶ 45:42](https://youtu.be/A3p68MJwqCw?t=2742) | 對應第 22 集（7-3）圖二 |

---

## 1. 從任意外力積分解指認格林函數

[▶ 00:00](https://youtu.be/A3p68MJwqCw?t=0)

承接上一集（8-2）推得的次阻尼簡諧振子在任意外力 $a\left(t\right) \equiv \frac{F\left(t\right)}{m}$ 下的定解：

$$
x\left(t\right) = \int_{-\infty}^{t} dt'\,\frac{a\left(t'\right)}{\omega_1}e^{-\beta\left(t - t'\right)}\sin\omega_1\left(t - t'\right)
$$

刻意把積分上限由 $t$ 改寫成 $+\infty$，讓「因果律（$t < t'$ 時無貢獻）」直接吸收進被積核函數 $G\left(t \mid t'\right)$ 中：

$$
x\left(t\right) = \int_{-\infty}^{+\infty} dt'\,G\left(t \mid t'\right)\,a\left(t'\right)
$$

兩式對照即可直接讀出 $G\left(t \mid t'\right)$ 的完整分段定義：

$$
\boxed{G\left(t \mid t'\right) = \begin{cases}
0, & t < t', \\[6pt]
\dfrac{1}{\omega_1}e^{-\beta\left(t - t'\right)}\sin\omega_1\left(t - t'\right), & t > t'.
\end{cases}}
$$

- **精準數學用語**：$G\left(t \mid t'\right)$ 是**線性微分算符** $\left(\frac{d^2}{dt^2} + 2\beta\frac{d}{dt} + \omega_0^2\right)$ 所對應的**格林函數（Green's function）**（註：Green 是英國數學家 George Green 的姓氏，切勿直譯為「綠函數」）。

> 【課本補充】`Thornton & Marion` §3.9 Eqs. (3.116)–(3.118) (p. 136) 將格林函數寫作 $G\left(t, t'\right) = \frac{1}{m\omega_1}e^{-\beta\left(t-t'\right)}\sin\omega_1\left(t-t'\right)$（$t \ge t'$），多了一個 $\frac{1}{m}$，因為課本的積分對象是外力 $F\left(t'\right)$ 而非 $a\left(t'\right) = F\left(t'\right)/m$，兩者完全等價。

---

## 2. 物理學家的視角：場、算符（黑盒子）與源

[▶ 05:11](https://youtu.be/A3p68MJwqCw?t=311)

### 2.1 為何物理方程計較「誰放左邊、誰放右邊」？

【口頭】在純數學裡 $A = B$ 與 $B = A$ 毫無差別；但物理學家看待運動方程或場方程時，習慣依因果結構擺放左右兩邊：

$$
\underbrace{\left(\text{線性物理機制／算符}\right)}_{\text{黑盒子}}\,\underbrace{\left(\text{場／果／輸出}\right)}_{\text{等號左邊}} = \underbrace{\left(\text{源／因／輸入}\right)}_{\text{等號右邊}}
$$

把系統想像成一個**黑盒子**：我們向黑盒子輸入一個「源（因）」，經由盒子內部的物理機制（算符）運作，便吐出對應的「場（果／輸出）」。

因此，老師建議同學把簡諧振子方程寫成**算符向右作用於函數**的形式（[▶ 13:37](https://youtu.be/A3p68MJwqCw?t=817)）：

$$
\left(\frac{d^2}{dt^2} + 2\beta\frac{d}{dt} + \omega_0^2\right) x\left(t\right) = a\left(t\right)
$$

這在數學上與 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = a\left(t\right)$ 完全相同，但卻能清楚凸顯左邊的**線性算符**（物理機制）作用在輸出 $x\left(t\right)$ 上，由右邊的輸入 $a\left(t\right)$ 驅動。

### 2.2 各領域線性物理方程的統一對照

[▶ 07:19](https://youtu.be/A3p68MJwqCw?t=439)–[▶ 19:28](https://youtu.be/A3p68MJwqCw?t=1168)

| 物理方程 | 算符（線性物理機制） | 場（果／輸出） | 源（因／輸入） |
|---|---|---|---|
| 一維阻尼簡諧振子 | $\frac{d^2}{dt^2} + 2\beta\frac{d}{dt} + \omega_0^2$ | $x\left(t\right)$ | $a\left(t\right)$ |
| 靜電 Gauss 定律 | $\vec{\nabla}\cdot$ | $\vec{E}\left(\vec{r}\right)$ | $\frac{\rho\left(\vec{r}\right)}{\varepsilon_0}$ |
| 靜電 Poisson／Laplace 方程 | $\nabla^2$ | $V\left(\vec{r}\right)$ | $-\frac{\rho\left(\vec{r}\right)}{\varepsilon_0}$（無源為 $0$） |
| Faraday 與 Ampère-Maxwell 定律 | $\vec{\nabla}\times$ 與 $\frac{\partial}{\partial t}$ 組合 | $\vec{E}, \vec{B}$ | 無磁流（$0$）與電流密度 $\vec{J}$ |
| 波動方程（物數二三大 PDE 之一） | $\nabla^2 - \frac{1}{v^2}\frac{\partial^2}{\partial t^2}$ | $\psi\left(\vec{r}, t\right)$ | $f\left(\vec{r}, t\right)$（無源為 $0$） |
| 熱傳導／擴散方程（三大 PDE 之一） | $D\nabla^2 - \frac{\partial}{\partial t}$ | $\psi\left(\vec{r}, t\right)$ | $f\left(\vec{r}, t\right)$（無源為 $0$） |

（【Q&A】[▶ 19:28](https://youtu.be/A3p68MJwqCw?t=1168) 同學問物理機制是否常被移到等號右邊；老師回應：未來用 Laplace 變換或格林函數求解線性方程時，解的形式會寫成一個積分算子作用在右邊的「源」上直接得出「場」，正是這套因果思維的展現。）

---

## 3. 格林函數的普適定義與點源疊加

[▶ 23:22](https://youtu.be/A3p68MJwqCw?t=1402)

### 3.1 單位強度點源與線性算符的格林函數

由 Dirac delta 函數的基本篩選性質，任意外力 $a\left(t\right)$ 都可寫成一個看似平淡卻極為關鍵的恆等式：

$$
a\left(t\right) = \int_{-\infty}^{+\infty} dt'\,a\left(t'\right)\delta\left(t - t'\right)
$$

「積分就是連續求和」：此式將任意源 $a\left(t\right)$ 拆解成無窮多個**單位強度之點源（unit-strength point source）** $\delta\left(t - t'\right)$（只在時間點 $t = t'$ 有作用、且前面係數為 $1$）以權重 $a\left(t'\right)dt'$ 做線性疊加！

> **格林函數的普適定義**：對任意線性微分算符 $\mathcal{L}$，其對應的**格林函數**就是「當等號右邊的源取為單位強度點源 $\delta$ 時，方程的解」！

- **一維簡諧振子算符的格林函數定義**：
  $$
  \left(\frac{d^2}{dt^2} + 2\beta\frac{d}{dt} + \omega_0^2\right) G\left(t \mid t'\right) \equiv \delta\left(t - t'\right)
  $$
- **跨領域實例——靜電學 Laplace 算符 $\nabla^2$**（[▶ 28:32](https://youtu.be/A3p68MJwqCw?t=1712)）：在電磁學一第一章其實已經見過第一個格林函數：
  $$
  \nabla^2 G\left(\vec{r} \mid \vec{r}'\right) \equiv \delta\left(\vec{r} - \vec{r}'\right)
  \quad\Longrightarrow\quad
  G\left(\vec{r} \mid \vec{r}'\right) = -\frac{1}{4\pi\left|\vec{r} - \vec{r}'\right|}
  $$
  （同理，波動算符 $\nabla^2 - \frac{1}{v^2}\frac{\partial^2}{\partial t^2}$ 與擴散算符 $D\nabla^2 - \frac{\partial}{\partial t}$ 各自都有對應的格林函數。）

一旦求出點源的解 $G\left(t \mid t'\right)$，憑藉方程的**線性疊加性**，對任意源 $a\left(t\right) = \int dt'\,a\left(t'\right)\delta\left(t - t'\right)$ 的解直接就是將各點源的解以相同權重疊加：

$$
x\left(t\right) = \int_{-\infty}^{+\infty} dt'\,G\left(t \mid t'\right)\,a\left(t'\right)
$$

這就從更高的觀念層次完美解釋了第 23–24 集四步推導所得積分式的結構！

### 3.2 普通窄脈衝與 Delta 函數脈衝的差別

[▶ 32:19](https://youtu.be/A3p68MJwqCw?t=1939)

| 類型 | 寬度 $\Delta t$ | 高度 $a$ | 面積（衝量 $a\Delta t$） | 物理效果 |
|---|---|---|---|---|
| 普通窄脈衝（第 23 集） | $\Delta t \to 0^+$ | 維持有限常數 $a$ | $a\Delta t \to 0$ | 隨脈衝變窄響應趨近 $0$，須靠大量脈衝累積成積分 |
| **$\delta$ 函數脈衝** | $\Delta t \to 0^+$ | 同步拉高至 $+\infty$ | **恆定維持 $a\Delta t = 1$** | 單一脈衝即可產生有限非零響應 $G\left(t \mid t'\right)$ |

---

## 4. 補遺與前期板書勘誤

[▶ 36:01](https://youtu.be/A3p68MJwqCw?t=2161)

### 4.1 點粒子系統三大對稱性與守恆律總補遺

老師回顧第五講（第 14–15 集，點粒子系統）時發現當時推導已實際完成全部三條「對稱性 $\Rightarrow$ 守恆律」的證明，特此補齊提醒：

| 推導中所用的對稱性條件 | 數學表達 | 導出的孤立系統守恆律 |
|---|---|---|
| **空間平移不變（空間均勻性）** | $U_{\alpha\beta}\left(\vec{r}_\alpha, \vec{r}_\beta\right) = U_{\alpha\beta}\left(\vec{r}_\alpha - \vec{r}_\beta\right)$ | 總動量守恆（$\vec{F}_{\text{外}} = \vec{0}$） |
| **時間平移不變（時間均勻性）** | $U = \sum_{\alpha<\beta}U_{\alpha\beta}$ **不是時間 $t$ 的顯函數** | 總能量守恆（$P_{\text{外}} = 0$） |
| **空間轉動不變（空間各向同性）** | $U_{\alpha\beta} = U_{\alpha\beta}\left(\lvert\vec{r}_\alpha - \vec{r}_\beta\rvert\right)$（內力為聯心力） | 總角動量守恆（$\vec{\tau}_{\text{外}} = \vec{0}$） |

### 4.2 前期影片兩處板書筆誤勘誤

[▶ 42:45](https://youtu.be/A3p68MJwqCw?t=2565)

1. **5-1（第 14 集）**：寫 $U = \sum_{\alpha<\beta} U_{\alpha\beta}$ 時漏寫一次下標 $\alpha\beta$；展開 $\mathrm{KE}_{\text{tot}}$ 的交叉項 $2\cdot\frac{1}{2}\sum_\alpha m_\alpha \dot{\vec{r}}_\alpha{}'\cdot\dot{\vec{R}}_{\text{CM}}$ 時漏點了一個時間微分點（第 14 集筆記已寫為正確形式）。
2. **7-2（第 21 集）開場「錯誤更正的錯誤更正」**：在更正 7-1 分母微分 $\frac{d}{d\omega}\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2\right]$ 時，雖將係數 $2$ 改回 $4$，卻不小心在 $\left(\omega_0^2 - \omega^2\right)$ 右上角留了一個多餘的二次方，正確結果應去掉平方：$4\omega\left(\omega^2 - \omega_0^2\right) + 8\omega\beta^2$（第 20 集筆記已寫為正確形式）。

---

## 5. 補講：共振相位差曲線的繪圖要領與斜率

[▶ 45:42](https://youtu.be/A3p68MJwqCw?t=2742)

最後補上繪製第 22 集圖二——相位差曲線 $\phi\left(\omega\right) = \tan^{-1}\!\left(\frac{2\omega\beta}{\omega_0^2 - \omega^2}\right)$（取值於 $\left(0, \pi\right)$）——的定量分析步驟：

1. **先抓四個關鍵點的函數值**：
   - $\omega \to 0^+$：$\phi \to 0^+$；
   - $\omega \to \omega_0^-$ 與 $\omega \to \omega_0^+$：$\phi \to \frac{\pi}{2}$（在 $\omega = \omega_0$ 連續通過 $\frac{\pi}{2}$）；
   - $\omega \to +\infty$：$\phi \to \pi^-$。
2. **再算斜率 $\frac{d\phi}{d\omega}$ 在三個關鍵位置的數值**（用到 $\frac{d}{du}\tan^{-1}u = \frac{1}{1+u^2}$）：
   - 特別是過中心點 **$\omega = \omega_0$ 時的斜率**：
     $$
     \left.\frac{d\phi}{d\omega}\right|_{\omega = \omega_0} = \frac{1}{\beta}
     $$
   - 由此定量證實：阻尼 $\beta$ 越小，斜率 $\frac{1}{\beta}$ 越大，相位差曲線在 $\omega = \omega_0$ 附近轉折越**陡峭**（$\beta \to 0^+$ 時趨近階梯跳變）。

> 以下**不是逐字稿內容**，是依反函數微分補齊的完整斜率計算：
> $$
> \frac{d\phi}{d\omega}
> = \frac{1}{1 + \dfrac{4\omega^2\beta^2}{\left(\omega_0^2 - \omega^2\right)^2}} \cdot \frac{2\beta\left(\omega_0^2 - \omega^2\right) + 4\omega^2\beta}{\left(\omega_0^2 - \omega^2\right)^2}
> = \frac{2\beta\left(\omega_0^2 + \omega^2\right)}{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}
> $$
> 代入三個位置：$\omega = 0$ 時斜率為 $\frac{2\beta}{\omega_0^2}$；$\omega = \omega_0$ 時為 $\frac{4\beta\omega_0^2}{4\omega_0^2\beta^2} = \frac{1}{\beta}$；$\omega \to +\infty$ 時以 $\frac{2\beta}{\omega^2} \to 0^+$ 趨近水平漸近線 $\pi$。

---

## 6. 一頁速查表

| 概念 / 公式 | 表達式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 物理方程統一觀點 | $\left(\text{線性算符}\right)\left(\text{場／果}\right) = \left(\text{源／因}\right)$ | 簡諧振子、Maxwell、Poisson、波動、熱傳導方程皆適用 |
| 格林函數普適定義 | $\mathcal{L}\,G\left(t \mid t'\right) \equiv \delta\left(t - t'\right)$ | 單位強度點源 $\delta$（寬度 $\to 0^+$、面積恆為 $1$）激發的響應 |
| 次阻尼振子格林函數 | $G\left(t \mid t'\right) = \frac{1}{\omega_1}e^{-\beta\left(t-t'\right)}\sin\omega_1\left(t-t'\right)$（$t > t'$）；$0$（$t < t'$） | 課本 Eq. (3.116) 另含 $\frac{1}{m}$；$x\left(t\right) = \int_{-\infty}^{+\infty} dt'\,G\left(t \mid t'\right)a\left(t'\right)$ |
| 靜電 Laplace 格林函數 | $\nabla^2 G\left(\vec{r} \mid \vec{r}'\right) = \delta\left(\vec{r}-\vec{r}'\right) \Rightarrow G = -\frac{1}{4\pi\lvert\vec{r}-\vec{r}'\rvert}$ | 電磁學一第一章已遇過的首個格林函數 |
| 三大對稱性 $\Rightarrow$ 守恆律 | 時間平移 $\to E$；空間平移 $\to \vec{P}$；空間轉動 $\to \vec{L}$ | 第 5 講點粒子系統推導中均已實質完成證明 |
| 相位差中心斜率 | $\left.\frac{d\phi}{d\omega}\right\rvert_{\omega=\omega_0} = \frac{1}{\beta}$ | $\beta$ 越小斜率越大，曲線在 $\omega = \omega_0$ 越陡 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 第三章《一維簡諧振子》全部收官 | 第 26 集（9-1）：正式邁入本學期後半重頭戲——第六章《變分法》與泛函概念 |
| 三大對稱性 $\Rightarrow$ 守恆律的系統架構 | 第 46 集（15-3）：分析力學架構下重新證明對稱性與守恆律 |

---

## 附：本集一句話總結

> **格林函數就是線性物理算符對單位強度點源 $\delta$ 的響應，憑藉線性疊加即可把任意源的解寫成 $x\left(t\right) = \int_{-\infty}^{+\infty} dt'\,G\left(t \mid t'\right)a\left(t'\right)$——這套「源 $\to$ 黑盒子算符 $\to$ 場」的觀念橫跨力學、電磁與波動物理，為第三章劃下完美句點。**

---

*筆記依據林立教授「理論力學（一）」8-3 錄影逐字稿（whisper large-v3-turbo，48:06）、黑板影格與 `Thornton & Marion`（5th ed.）§3.9 整理。*
