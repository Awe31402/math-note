---
course: 電磁學（三）（中興大學物理系）
episode: 129
lecture: 電磁學（三）10-2 中空圓柱形波導管（續）
date: 2021-12-07（YouTube 上傳日）
video: https://youtu.be/JnZ2uyTVI3w
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5 延伸（中空圓柱形波導管 $\mathrm{TM}_{n\ell}$ 與 $\mathrm{TE}_{n\ell}$ 模完整場解、貝索函數及其導數之零點 $x_{n\ell}, y_{n\ell}$ 與邊界條件自洽檢驗）
---

# 第 129 集 · 電磁學（三）10-2：中空圓柱形波導管（續）——$\mathrm{TM}_{n\ell}$ 與 $\mathrm{TE}_{n\ell}$ 模完整極座標場解、$J_n\left(x\right)$ 與 $J'_n\left(y\right)$ 零點、管壁邊界條件驗證與總整理 [▶ 影片](https://youtu.be/JnZ2uyTVI3w)

← 上一集：[128（中空圓柱形波導管）](128-hollow-circular-waveguide.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[130（截止頻率與相速率群速率）](130-cutoff-frequency-phase-group-velocity.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 129 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（54:35，whisper large-v3-turbo，SI 單位制；課本 Griffiths 未收錄圓柱形波導管）
> **標記說明**：
> - `【口頭】` 講者口頭補充（懶人微分記號 $J'_n$ 提醒、係數記號互換說明）
> - `【課堂討論】` 學生指正板書筆誤（依慣例省略學生姓名）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集有多段安靜板書空檔出現 whisper 幻覺字幕（`12:39–17:05`、`20:24–20:50`、`22:20–24:10`、`30:18–34:40`、`39:05–43:30`、`47:21–51:50` 出現「谢谢观看／感谢观看」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「字幕志愿者 杨栋梁」「中文字幕——YK」「黄斗半一个大根／第一桃小三一个鸡」「Hoşçakalın」等），正文略過。另 `09:02` 提及學生姓名，依隱私慣例省略。其餘聽錯：「徑向／切向」→ 镜下／切线、「平面極座標」→ 平面级坐标、「梯度」→ 七度／T柱、「連鎖律」→ 连锁率、「$\mathrm{TM}_{n\ell}$／$\mathrm{TE}_{n\ell}$ 模」→ TMNL／TNNL／TENL／T1NL模、「零點」→ DL个0点、「管壁」→ 波刀罐、「$\varepsilon\mu$」→ Yμ、「截止頻率」→ 节值频率／接质频率／节制频率、「大括弧取實部」→ 大瓜糊取十步／去试补。

---

## 本集概要

延續[第 128 集](128-hollow-circular-waveguide.md)半徑為 $b$ 的中空圓柱形理想導體波導管，本集以平面極座標 $\left(s, \phi\right)$ 完整解出 **$\mathrm{TM}_{n\ell}$ 模**與 **$\mathrm{TE}_{n\ell}$ 模**的六個場分量並檢驗全部管壁邊界條件：
1. **$\mathrm{TM}_{n\ell}$ 模完整場解**：由主邊界條件 $J_n\left(k_T b\right) = 0$ 定出 $k_T = \frac{x_{n\ell}}{b}$（$x_{n\ell}$ 為 $n$ 階第一類貝索函數 $J_n\left(x\right)$ 之第 $\ell$ 個正零點；$n = 0, 1, 2, \dots$，$\ell = 1, 2, 3, \dots$）；運用極座標梯度與連鎖律（引入導數記號 $J'_n$）算出 $E_s, E_\phi, B_s, B_\phi$，並驗證在管壁 $s = b$ 處自動滿足 $E_\phi = 0$ 與 $B_s = 0$。
2. **$\mathrm{TE}_{n\ell}$ 模完整場解**：由主邊界條件 $\left.\frac{\partial B_z}{\partial n}\right|_{s=b} = \left.\frac{\partial B_z}{\partial s}\right|_{s=b} = 0$（$\vec{n} = \vec{e}_s$）與 $k_T \neq 0$ 定出 $J'_n\left(k_T b\right) = 0 \implies k_T = \frac{y_{n\ell}}{b}$（$y_{n\ell}$ 為導函數 $J'_n\left(y\right)$ 之第 $\ell$ 個正零點，注意同樣有無窮多個正零點且與 $x_{n\ell}$ 含義不同！）；算出 $B_s, B_\phi, E_s, E_\phi$，並驗證管壁處 $E_\phi = 0$ 與 $B_s = 0$。
3. **色散關係與截止頻率**：兩種模態皆服從 $\omega^2\varepsilon\mu = k_z^2 + k_T^2$，要求行波解 $k_z > 0$ 為正實數，同樣引出各模態之截止頻率（詳見下集第 130 集）。

---

## 1. $\mathrm{TM}_{n\ell}$ 模完整場解與邊界驗證

[▶ 00:00](https://youtu.be/JnZ2uyTVI3w?t=0)

承[第 128 集](128-hollow-circular-waveguide.md)，半徑為 $b$ 之中空圓柱波導管，由第一部曲與主邊界條件 $\left.E_z\right|_{s=b} = 0$ 解得：
$$k_T = \frac{x_{n\ell}}{b}, \qquad J_n\left(x_{n\ell}\right) = 0 \qquad \left(n = 0, 1, 2, \dots;\;\; \ell = 1, 2, 3, \dots\right)$$
其中 $x_{n\ell}$ 是 $n$ 階貝索函數 $J_n\left(x\right)$ 的第 $\ell$ 個正零點，色散關係為：
$$\omega^2\varepsilon\mu = k_z^2 + k_T^2 = k_z^2 + \left(\frac{x_{n\ell}}{b}\right)^2$$
（行波解要求 $k_z > 0$ 為正實數，不允許純虛數以免衰減，且 $k_T > 0$ 不可為零。）

### 1.1 第二部曲：平面極座標橫向場計算

[▶ 03:20](https://youtu.be/JnZ2uyTVI3w?t=200) 平面極座標中橫向梯度為 $\nabla_T = \vec{e}_s\frac{\partial}{\partial s} + \vec{e}_\phi\frac{1}{s}\frac{\partial}{\partial\phi}$，且 $\vec{e}_z\times\vec{e}_s = \vec{e}_\phi$、$\vec{e}_z\times\vec{e}_\phi = -\vec{e}_s$。
- 【口頭】**懶人記號提醒** [▶ 05:25](https://youtu.be/JnZ2uyTVI3w?t=325)：對 $J_n\left(k_T s\right)$ 作 $\frac{d}{ds}$ 時用連鎖律 $\frac{d}{ds}J_n\left(k_T s\right) = k_T\,J'_n\left(k_T s\right)$，其中 $J'_n\left(u\right) \equiv \frac{d J_n\left(u\right)}{du}$ 代表對**括號內整個無量綱自變數**取一次微分，連鎖律帶出的因子 $k_T$ 恰好與分母 $k_T^2$ 消去一次方！

代入 $\vec{E}_T = \frac{i k_z}{k_T^2}\nabla_T E_z$ 與 $\vec{B}_T = \frac{i\omega\varepsilon\mu}{k_T^2}\left(\vec{e}_z\times\nabla_T E_z\right)$，得 **$\mathrm{TM}_{n\ell}$ 模完整複數場**（常數 $G$ 由初始條件決定；物理場須在最外層取實部 $\mathrm{Re}\left[\cdot\right]$）[▶ 43:35](https://youtu.be/JnZ2uyTVI3w?t=2615)：

$$\begin{aligned}
E_z &= G\,J_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}, & B_z &= 0 \\[6pt]
E_s &= \frac{i k_z}{k_T}\,G\,J'_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}, & E_\phi &= -\frac{i k_z n}{k_T^2 s}\,G\,J_n\left(k_T s\right)\sin\left(n\phi\right)e^{i\left(k_z z - \omega t\right)} \\[6pt]
B_s &= \frac{i\omega\varepsilon\mu n}{k_T^2 s}\,G\,J_n\left(k_T s\right)\sin\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}, & B_\phi &= \frac{i\omega\varepsilon\mu}{k_T}\,G\,J'_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}
\end{aligned}$$
（註：當 $n = 0$ 時，$E_\phi \equiv 0$ 且 $B_s \equiv 0$；計算 $B_s$ 時兩負號相消得正號。）

### 1.2 其餘邊界條件自洽檢驗

[▶ 09:33](https://youtu.be/JnZ2uyTVI3w?t=573) 在管壁 $s = b$ 處，$J_n\left(k_T b\right) = J_n\left(x_{n\ell}\right) = 0$：
- 磁場法向分量：$B_s\left(b, \phi\right) \propto J_n\left(x_{n\ell}\right) = 0$ ✅；
- 電場切向另一分量：$E_\phi\left(b, \phi\right) \propto J_n\left(x_{n\ell}\right) = 0$ ✅（連同已滿足的 $E_z\left(b, \phi\right) = 0$，所有邊界條件全數過關！）。

---

## 2. $\mathrm{TE}_{n\ell}$ 模完整場解與邊界驗證

[▶ 17:09](https://youtu.be/JnZ2uyTVI3w?t=1029)

### 2.1 第一與第三部曲：主邊界條件定出 $J'_n\left(k_T b\right) = 0$

- 第一部曲比照辦理得 $B_z\left(s, \phi\right) = D\,J_n\left(k_T s\right)\cos\left(n\phi\right)$（【課堂討論】`18:20` 學生抓包板書將自變數 $k_T s$ 誤寫成 $k_T x$，當場更正；另 `52:08` 講者笑稱整理表把 TM 與 TE 常數記號 $G, D$ 互換，無傷大雅）。
- **主邊界條件** $\left.\frac{\partial B_z}{\partial n}\right|_{s=b} = 0$：圓柱管壁法向單位向量即 $\vec{n} = \vec{e}_s$（因等號右側為 $0$，取外法向或內法向均無妨），故 $\vec{n}\cdot\nabla_T B_z = \frac{\partial B_z}{\partial s}$；以連鎖律微分得：
  $$k_T\,D\,J'_n\left(k_T b\right)\cos\left(n\phi\right) = 0 \quad \left(\forall\,\phi\right)$$
- 因 $D \neq 0$ 且橫向場分母要求 $k_T \neq 0$，必有 [▶ 24:16](https://youtu.be/JnZ2uyTVI3w?t=1456)：
  $$J'_n\left(k_T b\right) = 0 \implies k_T = \frac{y_{n\ell}}{b}, \qquad J'_n\left(y_{n\ell}\right) = 0 \qquad \left(n = 0, 1, 2, \dots;\;\; \ell = 1, 2, 3, \dots\right)$$
  - $J_n\left(y\right)$ 為振幅衰減的振盪函數，其導函數 $J'_n\left(y\right)$ 亦沿正實軸作振幅衰減振盪、有無窮多個正零點 $y_{n\ell}$；
  - 務必區分：$\mathrm{TM}_{n\ell}$ 之 $\ell$ 指 $J_n$ 的第 $\ell$ 個正零點 $x_{n\ell}$，而 **$\mathrm{TE}_{n\ell}$ 之 $\ell$ 指導函數 $J'_n$ 的第 $\ell$ 個正零點 $y_{n\ell}$**！
  - 色散關係：$\omega^2\varepsilon\mu = k_z^2 + \left(\frac{y_{n\ell}}{b}\right)^2$。

### 2.2 第二部曲：$\mathrm{TE}_{n\ell}$ 模完整複數場與邊界驗證

[▶ 34:42](https://youtu.be/JnZ2uyTVI3w?t=2082), [▶ 51:18](https://youtu.be/JnZ2uyTVI3w?t=3078) 代入 $\vec{B}_T = \frac{i k_z}{k_T^2}\nabla_T B_z$ 與 $\vec{E}_T = -\frac{i\omega}{k_T^2}\left(\vec{e}_z\times\nabla_T B_z\right)$（物理場最外層取實部 $\mathrm{Re}\left[\cdot\right]$）：

$$\begin{aligned}
E_z &= 0, & B_z &= D\,J_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)} \\[6pt]
E_s &= -\frac{i\omega n}{k_T^2 s}\,D\,J_n\left(k_T s\right)\sin\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}, & E_\phi &= -\frac{i\omega}{k_T}\,D\,J'_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)} \\[6pt]
B_s &= \frac{i k_z}{k_T}\,D\,J'_n\left(k_T s\right)\cos\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}, & B_\phi &= -\frac{i k_z n}{k_T^2 s}\,D\,J_n\left(k_T s\right)\sin\left(n\phi\right)e^{i\left(k_z z - \omega t\right)}
\end{aligned}$$

- **其餘邊界條件檢驗（$s = b$ 處 $J'_n\left(k_T b\right) = J'_n\left(y_{n\ell}\right) = 0$）** [▶ 36:15](https://youtu.be/JnZ2uyTVI3w?t=2175)：
  - 電場切向分量：$E_z \equiv 0$ 自動滿足，且 $E_\phi\left(b, \phi\right) \propto J'_n\left(y_{n\ell}\right) = 0$ ✅；
  - 磁場法向分量：$B_s\left(b, \phi\right) \propto J'_n\left(y_{n\ell}\right) = 0$ ✅。

（下集第 130 集將統一分析長方形與圓柱形中空波導管之**截止頻率、相速率與群速率**！）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」10-2 錄影逐字稿（whisper large-v3-turbo，54:35）整理。*
