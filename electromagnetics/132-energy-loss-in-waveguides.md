---
course: 電磁學（三）（中興大學物理系）
episode: 132
lecture: 電磁學（三）11-2 波導管內的能量損耗
date: 2021-12-16（YouTube 上傳日）
video: https://youtu.be/SPlWl43PDr8
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1（pp. 412–414，良導體中的電磁波、穿透深度）、§9.4.2（p. 417，理想導體表面無面電流的論證、註腳）；波導管損耗本身課本未處理（PDF pp. 431–436）
---

# 第 132 集 · 電磁學（三）11-2：波導管內的能量損耗——長方形 TM/TE 傳輸功率正比截面積、損耗的三個來源（低於最低截止頻率、管內材質有導電性、管壁是良導體）、介質損耗使 $k_z$ 有虛部、良導體管壁不能用理想導體解直接算、「賴皮」估算法：$\vec{H}_\parallel$ 連續、$\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_\parallel\right|^2$、TM 模的 $\left|\partial E_z/\partial n\right|^2$ [▶ 影片](https://youtu.be/SPlWl43PDr8)

← 上一集：[131（波導管內的能量傳輸）](131-energy-transport-in-waveguides.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[133（波導管內的能量損耗（續））](133-energy-loss-in-waveguides-2.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 132 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（53:58，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`03:32` 句尾至 `05:13`（「感谢观看 以上／不得好」）、`11:18` 句尾至 `13:21`、`23:06` 句尾、`37:14` 句尾至 `42:00`（「请不吝点赞…／中文字幕志愿者 李宗盛／V clearer前方」）、`45:42` 句尾至 `47:20`（「谢谢大家／210分钟」）、`50:22` 句尾至 `51:13`。這些時段講者在寫板書，沒有內容可還原；`44:07`–`45:12` 與 `51:43`–`53:30` 的板書式子字幕只念了一部分，第 3、5 節依前後文補出並標明。其餘：「群速度」→ 全速度；「相速度」→ 上速度；「TM」→ TN；「TE」→ T1；「橫截面」→ 恒结面／横界面／横接面；「長方形」→ 朝方形（推定）；「這一票」→ 这一票次；「傳輸」→ 传辅／串输；「正比」→ 证比；「正圓形」→ 正元形；「膜」→ 模；「角頻率」→ 脚频率；「絕緣介質」→ 绝缘戒指；「虛部」→ 虚布／虚步；「$\tilde{\epsilon}$、$\tilde{\beta}$」→ epsilon推头／Epsilon Trito／Beta Trito；「實部」→ 实变（推定）；「良導體」→ 量导体／两导体／粮导体；「真實世界」→ 真是世界；「頭痛」→ 头冲；「共振腔」→ 共振枪（推定）；「管壁」→ 管闭／管地面（推定）；「滲」→ 凑（推定）；「波導管」→ 波导管号／波刀管；「實部」同前；「反射折射」→ 固反折射；「相位角」→ 向位角；「坡印亭向量」→ 波硬停向量／Pointing向量／波音平向量；「平行於」→ 平行与；「外積」→ 外机／外及；「時間平均」→ 时间品质；「縱向」→ 中向；「$H_T$」→ H7；「取絕對值」→ 取决对值；「$\epsilon^2$」→ y平方；「$\partial/\partial n$」→ Parsal partial n；「取值」→ 去值。

> 先把上集（第 131 集）的傳輸功率公式套到長方形：TM 模 $\overline{P} = \frac{\omega k_z\epsilon}{8k_T^2}\left|A_3\right|^2ab$，TE 模同樣正比於截面積 $ab$（$B_z \to H_z = B_z/\mu$ 要小心多一個 $1/\mu^2$）；圓形牽涉 Bessel 函數的面積分，不好做，留作練習。接著談**能量損耗**，來源不外三個：① 角頻率低於最低截止頻率 $\omega_{c,\min}$——這是糊塗、「不可原諒的錯誤」；② 管內材質不是完全絕緣，$\tilde{\epsilon} = \epsilon + i\frac{\sigma}{\omega}$，$k_z$ 有虛部 $\tilde{\beta}$，$\left\langle S\right\rangle \propto e^{-2\tilde{\beta}z}$；③ 管壁是良導體不是理想導體，電磁波滲進管壁一點點。②③ 不能避免。③ 要小心觀念：之前的 TM、TE 解都是**理想導體管壁**的解，直接用它算 $\vec{E}_\parallel\times\vec{H}_\parallel$ 一定得零；良導體管壁的解又很難（「硬要我解，我就寫程式跑電腦」）。於是**賴皮**：良導體內 $\vec{\alpha} \parallel \vec{\beta} \parallel \vec{n}$、$\alpha \approx \beta$、$\vec{H}$ 落後 $\vec{E}$ 約 45°，得 $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_{0\parallel}\right|^2$；良導體滿足 Ohm 定律、表面無傳導面電流，$\vec{H}_\parallel$ 連續，而理想導體解的 $\vec{H}_\parallel$ 在管壁**不是零**，就用它代入。TM 模 $\vec{n}\times\vec{H}_T = \frac{i\omega\epsilon}{k_T^2}\frac{\partial E_z}{\partial n}\vec{e}_z$，得 $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega^3\epsilon^2}{4\alpha k_T^4}\left|\frac{\partial E_z}{\partial n}\right|^2$。下集續。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 長方形波導管的傳輸功率](#1-長方形波導管的傳輸功率)
- [2. 能量損耗的三個來源](#2-能量損耗的三個來源)
- [3. 來源二：管內材質有一點導電性](#3-來源二管內材質有一點導電性)
- [4. 來源三：為什麼不能直接用理想導體的解](#4-來源三為什麼不能直接用理想導體的解)
- [5. 賴皮估算：良導體表面的坡印亭向量](#5-賴皮估算良導體表面的坡印亭向量)
- [6. TM 模：代入理想導體解的 H∥](#6-tm-模代入理想導體解的-h)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 長方形傳輸功率 | [▶ 00:00](https://youtu.be/SPlWl43PDr8?t=0) | Prob. 9.30（p. 431）相關 |
| 損耗的三個來源 | [▶ 05:43](https://youtu.be/SPlWl43PDr8?t=343) | — |
| 介質損耗 | [▶ 14:25](https://youtu.be/SPlWl43PDr8?t=865) | §9.4.1（pp. 412–414） |
| 管壁損耗的觀念 | [▶ 15:27](https://youtu.be/SPlWl43PDr8?t=927) | §9.4.2（p. 417） |
| 良導體表面 $\left\langle S\right\rangle$ | [▶ 42:30](https://youtu.be/SPlWl43PDr8?t=2550) | Eqs. 9.126–9.137（pp. 412–414） |
| TM 模代入 | [▶ 47:50](https://youtu.be/SPlWl43PDr8?t=2870) | — |

---

## 1. 長方形波導管的傳輸功率

[▶ 00:00](https://youtu.be/SPlWl43PDr8?t=0)

上集證明了波導管內沿軸線方向的能量傳輸速度是群速度，不可以超光速；相速度超光速無所謂（[▶ 00:00](https://youtu.be/SPlWl43PDr8?t=0)）。上集的通用公式（第 131 集）：

$$
\overline{P} = \frac{\omega k_z}{2k_T^2}\begin{pmatrix}\epsilon \\ \mu\end{pmatrix}\int_S\left|W\right|^2da_T,\qquad
\begin{cases}\text{TM：取 }\epsilon,\ W = E_z \\ \text{TE：取 }\mu,\ W = H_z\end{cases}
$$

**TM 模**（[▶ 00:30](https://youtu.be/SPlWl43PDr8?t=30)–[▶ 01:32](https://youtu.be/SPlWl43PDr8?t=92)）：代入第 126 集的 $E_z = A_3\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}$（$A_3$ 要等初始條件給定才能決定，到現在都還沒談）：

$$
\int_0^a\!\!\int_0^b\sin^2\frac{m\pi x}{a}\sin^2\frac{n\pi y}{b}\,dx\,dy = \frac{ab}{4}
\quad\Rightarrow\quad
\overline{P}_{\mathrm{TM}} = \frac{\omega k_z\epsilon}{8k_T^2}\left|A_3\right|^2ab
$$

$ab$ 是橫截面面積——證明了 TM 模傳輸功率正比於橫截面面積，很合理。

**TE 模**（[▶ 01:32](https://youtu.be/SPlWl43PDr8?t=92)–[▶ 03:02](https://youtu.be/SPlWl43PDr8?t=182)）：代 $\mu$ 與 $H_z$。注意上次解出來的是 $B_z = C_3\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b}$，不是 $H_z$；$H_z = \frac{1}{\mu}B_z$，平方後多一個 $\frac{1}{\mu^2}$，要小心。$C_3$ 也還不知道。積分結果同樣是 $\frac{1}{2}\times\frac{1}{4} = \frac{1}{8}$ 的形式，一樣跟面積成正比：

$$
\overline{P}_{\mathrm{TE}} = \frac{\omega k_z}{8\mu k_T^2}\left|C_3\right|^2ab\qquad\left(m, n \ge 1\right)
$$

> 以下**不是逐字稿內容**，是依積分推論的：若 $m$、$n$ 其中一個為零（如 TE₁₀），$\int\cos^2\cdot 1 = \frac{ab}{2}$，係數變成 $\frac{1}{4}$ 而不是 $\frac{1}{8}$；仍正比於 $ab$。

**練習**（[▶ 03:02](https://youtu.be/SPlWl43PDr8?t=182)）：正圓形橫截面（第 128、129 集解過）套公式試試看——牽涉 Bessel 函數的面積分，好像就不太好做了。能量傳輸暫時介紹到這。

---

## 2. 能量損耗的三個來源

[▶ 05:43](https://youtu.be/SPlWl43PDr8?t=343)

電磁行波在軸線型波導管內沿軸線方向傳播，能量損耗的來源歸納起來不外三種（[▶ 06:14](https://youtu.be/SPlWl43PDr8?t=374)–[▶ 09:46](https://youtu.be/SPlWl43PDr8?t=586)）：

1. **角頻率太低**：低於最低截止頻率 $\omega_{c,\min}$（min：minimal，最低、最小；各模式的截止頻率總有一個最低的）。傳不過去，從能量的觀點就是能量在傳播過程中都損耗掉了。
2. **管內材質**：中空波導管或之後要介紹的同軸電纜，裡面是真空或放絕緣介質。介質的 $\epsilon$ 可能有虛部：理論上總有**輻射阻尼**而使 $\epsilon$ 有虛部（前面講過），但實際上效應很小可忽略；更實際的原因是絕緣體不完全絕緣，還有一點點導電性——姑且稱為不良導體、非常非常不良的導體：$\tilde{\epsilon} = \epsilon + i\frac{\sigma}{\omega}$。
3. **管壁不是理想導體**：理想導體在真實世界中不存在，只能用良導體做管壁；電磁波碰到牆壁會穿透進去一點點，對沿 $z$ 方向的能量傳輸而言就是損耗。

【口頭】**原因 1 太冤枉**（[▶ 09:46](https://youtu.be/SPlWl43PDr8?t=586)–[▶ 10:48](https://youtu.be/SPlWl43PDr8?t=648)）：做實驗的人當初的單頻電磁行波是你用共振腔選出來的，頻率多少你知道；波導管也是你選的，各模式的截止頻率你應該知道。怎麼會糊里糊塗輸進去比最低截止頻率還低的角頻率呢？「糊塗啊，這是不可原諒的錯誤。」

**2、3 不能避免**（[▶ 10:48](https://youtu.be/SPlWl43PDr8?t=648)）：要避免 2，可以讓裡面是真空——但怎麼維持真空是技術上很頭痛的問題。

---

## 3. 來源二：管內材質有一點導電性

[▶ 14:25](https://youtu.be/SPlWl43PDr8?t=865)

**Step 1：$k_z$ 有虛部**（[▶ 14:25](https://youtu.be/SPlWl43PDr8?t=865)–[▶ 14:57](https://youtu.be/SPlWl43PDr8?t=897)）：材質還有一點殘餘導電性，$\sigma > 0$，色散關係中的 $\epsilon$ 換成 $\tilde{\epsilon}$：

$$
\tilde{k}_z = \sqrt{\omega^2\tilde{\epsilon}\mu - k_T^2},\qquad \tilde{\epsilon} = \epsilon + i\frac{\sigma}{\omega}
$$

不良導體，$\frac{\sigma}{\epsilon\omega}$ 是小參數，展開到一階項就夠了。$\tilde{k}_z$ 有虛部，叫 $\tilde{\beta}$。

> 以下**不是逐字稿內容**，是依一階展開推論的（板書未念出）：$\tilde{k}_z \approx k_z + i\tilde{\beta}$，$\tilde{\beta} = \frac{\omega\mu\sigma}{2k_z}$（$k_z = \sqrt{\omega^2\epsilon\mu - k_T^2}$）。

**Step 2：衰減**（[▶ 14:57](https://youtu.be/SPlWl43PDr8?t=897)–[▶ 15:27](https://youtu.be/SPlWl43PDr8?t=927)）：電場、磁場的實部沿 $z$ 方向本來是 $\cos\left(k_zz - \omega t + \cdots\right)$，現在仍是振盪型、沿 $z$ 傳播，但多了衰減：

$$
e^{i\left(\tilde{k}_zz - \omega t\right)} = e^{-\tilde{\beta}z}e^{i\left(k_zz - \omega t\right)},\qquad \left\langle S\right\rangle \propto e^{-2\tilde{\beta}z}
$$

沿 $z$ 方向的能量越來越少，一路耗散。

---

## 4. 來源三：為什麼不能直接用理想導體的解

[▶ 15:27](https://youtu.be/SPlWl43PDr8?t=927)

**觀念要清楚**（[▶ 15:58](https://youtu.be/SPlWl43PDr8?t=958)–[▶ 17:29](https://youtu.be/SPlWl43PDr8?t=1049)）：兩三個禮拜以前得到的中空軸線型波導管 TM、TE 解，都是**管壁是理想導體**情況下的解。現在要估計管壁是良導體時一個週期時間平均損失多少能量，但我們沒有推導出良導體管壁的 TM、TE 解——這是要小心的地方。

**設定**（[▶ 18:05](https://youtu.be/SPlWl43PDr8?t=1085)–[▶ 19:37](https://youtu.be/SPlWl43PDr8?t=1177)）：畫一個軸線型波導管，斜線部分是管壁（良導體），軸線方向 $z$；橫截面暫時任意，只是中空型。管壁材質的 $\epsilon_2$（有實部與虛部）、$\mu_2$ 給定；良導體 $\sigma_c \gg \epsilon_2\omega$。

**良導體內的波**（[▶ 20:13](https://youtu.be/SPlWl43PDr8?t=1213)–[▶ 23:06](https://youtu.be/SPlWl43PDr8?t=1386)）：第 118 集分析過，傳進良導體的波 $\vec{\beta}$ 必定垂直界面；$\sigma$ 很大時 $\vec{\alpha}$ 與 $\vec{\beta}$ 夾角本來就很小——「我賴皮，夾角是零」，兩者都沿垂直管壁、指進管壁的方向。以前講界面反射折射時這個方向叫 $z$，但現在 $z$ 被軸線方向占用了，改叫 $n$ 方向，單位向量 $\vec{n}$、座標 $n$：

$$
\vec{E}, \vec{B} \propto e^{-\beta n}e^{i\left(\alpha n - \omega t\right)}
$$

$e^{-\beta n}$ 是衰減。良導體 $\alpha \approx \beta$，$\vec{B}$ 與 $\vec{E}$ 的相對相位角接近 45°。

**邊界條件複習**（[▶ 23:50](https://youtu.be/SPlWl43PDr8?t=1430)–[▶ 25:32](https://youtu.be/SPlWl43PDr8?t=1532)）：
- 理想導體：$\vec{E}_\parallel = 0$ 在界面上；良導體：$\vec{E}_\parallel$ 在界面上**微微不等於零**。
- 良導體 $\sigma_c$ 很大但有限，課本的論證成立：滿足 Ohm 定律的導體表面**傳導面電流密度 $\vec{K}_f = 0$**，所以 **$\vec{H}_\parallel$ 在界面上連續**。

**要算什麼**（[▶ 26:12](https://youtu.be/SPlWl43PDr8?t=1572)–[▶ 30:26](https://youtu.be/SPlWl43PDr8?t=1826)）：能量損耗是因為有能量流進管壁，所以要算界面上坡印亭向量（能流密度）一個週期時間平均垂直管壁的分量 $\vec{n}\cdot\left\langle\vec{S}\right\rangle$：

$$
\left\langle\vec{S}\right\rangle = \frac{1}{2}\mathrm{Re}\left(\vec{E}\times\vec{H}^*\right)
$$

要它平行 $\vec{n}$ 的分量，所以 $\vec{E}$、$\vec{H}$ 都只要**平行管壁**的分量，外積才會跑到 $\vec{n}$ 方向。只要**界面上**的值：能量一旦傳進去就是損失掉了，在管壁裡怎麼傳已經不是興趣所在。

**直接代入一定得零**（[▶ 30:26](https://youtu.be/SPlWl43PDr8?t=1826)–[▶ 34:08](https://youtu.be/SPlWl43PDr8?t=2048)）：一種算法是把管內解出來的 $\vec{E}$、$\vec{H}$（縱向、橫向分量）中平行管壁的分量找來代入。但那些解都滿足理想導體邊界條件 $\vec{E}_\parallel = 0$，所以 $\vec{n}\cdot\left\langle\vec{S}\right\rangle = 0$、能量損耗也是零——等於回到理想導體情況，沒辦法估算。良導體管壁的解為什麼難？之前求解相對容易是因為邊界條件簡單（$E_z = 0$、$\partial B_z/\partial n = 0$），那是理想導體才有的；良導體不能代這種邊界條件，解就複雜了。【口頭】「我一時之間也不會解，你硬是要我解的話，好，寫個程式跑電腦。」

**賴皮的想法**（[▶ 34:08](https://youtu.be/SPlWl43PDr8?t=2048)–[▶ 37:14](https://youtu.be/SPlWl43PDr8?t=2234)）：
- 良導體內 $\vec{E}_\parallel$ 微微不為零，且 $\vec{E}_\parallel$ 連續，所以管內貼近管壁的 $\vec{E}_\parallel$ 也微微不為零；但它和理想導體解（在管壁上為零）很接近——只要公式裡出現它，結果就是零。所以不能這樣玩。
- 改用 $\vec{H}$：$\vec{H}_\parallel$ 在界面上連續，而且**理想導體的邊界條件只要求 $B_\perp = 0$，沒有要求 $\vec{H}_\parallel = 0$**。良導體情況的 $\vec{H}_\parallel$ 和理想導體解的 $\vec{H}_\parallel$ 非常接近，所以套公式時只用 $\vec{H}_\parallel$，再代入理想導體解的結果做估算。

---

## 5. 賴皮估算：良導體表面的坡印亭向量

[▶ 42:30](https://youtu.be/SPlWl43PDr8?t=2550)

**Step 1：設定**（[▶ 42:30](https://youtu.be/SPlWl43PDr8?t=2550)–[▶ 43:36](https://youtu.be/SPlWl43PDr8?t=2616)）：管壁材質良導體，$\tilde{\epsilon}_2$ 的虛部、$\mu_2$ 給定（不要和管內材質的 $\epsilon$、$\mu$ 搞混）。做近似：$\vec{\alpha}$、$\vec{\beta}$ 都垂直墙壁面、沿 $\vec{n}$ 指進去。橫波條件使 $\vec{E}_0$、$\vec{H}_0$ **均平行界面**，只剩平行界面的分量。

**Step 2：$\vec{H}_0$ 與 $\vec{E}_0$ 的關係**（[▶ 43:36](https://youtu.be/SPlWl43PDr8?t=2616)）：套 $\vec{B}_0 = \frac{\tilde{k}}{\omega}\vec{n}\times\vec{E}_0$，所以

$$
\vec{H}_0 = \frac{\tilde{k}}{\mu_2\omega}\vec{n}\times\vec{E}_0,\qquad \tilde{k} = \alpha + i\beta \approx \sqrt{2}\,\beta\,e^{i\pi/4}
$$

良導體 $\alpha \approx \beta$，相對相位角 45°。

**Step 3：界面上的 $\left\langle\vec{S}\right\rangle\cdot\vec{n}$**（[▶ 44:07](https://youtu.be/SPlWl43PDr8?t=2647)–[▶ 45:42](https://youtu.be/SPlWl43PDr8?t=2742)）：套用緊靠界面右側（良導體內部）的表達式，把 $\vec{E}_0$ 用 $\vec{H}_0$ 表示、代入大小關係，得

$$
\boxed{\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_{0\parallel}\right|^2},\qquad \delta = \frac{1}{\beta} \approx \frac{1}{\alpha}
$$

$\delta$ 是穿透深度，與 $\beta$ 成反比；良導體 $\alpha \approx \beta$，所以 $\delta$ 也等於 $\frac{1}{\alpha}$。$\vec{H}_0$ 已經是平行界面的分量。「我利用這個式子來玩遊戲，有點賴皮。」

> 以下**不是逐字稿內容**，是依良導體近似補出的推導（板書只念出結論的結構）：
> $\vec{E}_0 = \frac{\mu_2\omega}{\tilde{k}}\vec{H}_0\times\vec{n}$，所以 $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{1}{2}\mathrm{Re}\left[\left(\vec{E}_0\times\vec{H}_0^*\right)\cdot\vec{n}\right] = \frac{1}{2}\mathrm{Re}\left(\frac{\mu_2\omega}{\tilde{k}}\right)\left|\vec{H}_0\right|^2$。
> $\frac{1}{\tilde{k}} = \frac{e^{-i\pi/4}}{\sqrt{2}\beta}$，$\mathrm{Re} = \frac{1}{\sqrt{2}\beta}\cdot\frac{1}{\sqrt{2}} = \frac{1}{2\beta}$，所以 $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega}{4\beta}\left|\vec{H}_0\right|^2 = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_0\right|^2$。

【課本補充】Griffiths §9.4.1（pp. 412–414）：良導體 $\sigma \gg \epsilon\omega$ 時 $\kappa \approx k \approx \sqrt{\sigma\mu\omega/2}$（課本的 $k$、$\kappa$ 即本課的 $\alpha$、$\beta$），穿透深度 $d = 1/\kappa$，磁場相位落後電場 $45°$（Eq. 9.135 起的討論）。§9.4.2（p. 417）的註腳說明 Ohm 定律導體表面不能有自由面電流（第 118 集）。

---

## 6. TM 模：代入理想導體解的 H∥

[▶ 47:50](https://youtu.be/SPlWl43PDr8?t=2870)

**Step 1：改用管內的 $\vec{H}_\parallel$**（[▶ 47:50](https://youtu.be/SPlWl43PDr8?t=2870)–[▶ 49:51](https://youtu.be/SPlWl43PDr8?t=2991)）：界面上 $\vec{K}_f = 0$，$\vec{H}_\parallel$ 連續；緊挨界面兩側，右側是良導體、左側是管內材質。本來 $\left\langle\vec{S}\right\rangle\cdot\vec{n}$ 是用良導體內部的 $\vec{H}_\parallel$ 表示，現在改用波導管內部貼近界面的 $\vec{H}_\parallel$。怎麼取平行分量？把 $\vec{H}$ 拿來和 $\vec{n}$ 取外積：

$$
\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{n}\times\vec{H}\right|^2_{\text{管壁}}
$$

**Step 2：TM 的 $\vec{H}$**（[▶ 49:51](https://youtu.be/SPlWl43PDr8?t=2991)–[▶ 52:14](https://youtu.be/SPlWl43PDr8?t=3134)）：TM 的特色 $H_z = 0$，所以 $\vec{H}$ 只有橫向分量。代入第 124 集的式子（$\vec{H}_T = \vec{B}_T/\mu$）：

$$
\vec{H}_T = \frac{i\omega\epsilon}{k_T^2}\vec{e}_z\times\nabla_TE_z
$$

這個 $\vec{H}_T$ 是理想導體管壁的解沒錯——但現在這樣估算不會得出零。

**Step 3：展開**（[▶ 52:14](https://youtu.be/SPlWl43PDr8?t=3134)–[▶ 53:30](https://youtu.be/SPlWl43PDr8?t=3210)）：$\vec{n}$ 和 $z$ 方向垂直，所以

$$
\vec{n}\times\left(\vec{e}_z\times\nabla_TE_z\right) = \vec{e}_z\left(\vec{n}\cdot\nabla_TE_z\right) - \nabla_TE_z\left(\vec{n}\cdot\vec{e}_z\right) = \frac{\partial E_z}{\partial n}\vec{e}_z
$$

取絕對值平方，把 $\epsilon^2$、$\omega^2$、$k_T^4$ 都拿出來，$\delta = 1/\alpha$：

$$
\boxed{\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega^3\epsilon^2}{4\alpha k_T^4}\left|\frac{\partial E_z}{\partial n}\right|^2_{\text{管壁}}}\qquad\left(\text{TM}\right)
$$

這節課超過時間了，先下課休息（下集續）。

> 以下**不是逐字稿內容**，是推論的補充：板書「$4\alpha k_T^4$」與「$\epsilon^2$」字幕可辨，$\omega^3$ 由 $\frac{\mu_2\omega\delta}{4}\cdot\frac{\omega^2\epsilon^2}{k_T^4}$ 推得。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 長方形 TM 功率 | $\overline{P} = \frac{\omega k_z\epsilon}{8k_T^2}\left|A_3\right|^2ab$ | $\int\sin^2\sin^2 = ab/4$ |
| 長方形 TE 功率 | $\overline{P} = \frac{\omega k_z}{8\mu k_T^2}\left|C_3\right|^2ab$ | $H_z = B_z/\mu$ |
| 損耗來源 | ① $\omega < \omega_{c,\min}$ ② 管內 $\tilde{\epsilon}$ ③ 管壁良導體 | ① 不可原諒，②③ 不能避免 |
| 介質損耗 | $\tilde{\epsilon} = \epsilon + i\sigma/\omega$ ⇒ $\left\langle S\right\rangle \propto e^{-2\tilde{\beta}z}$ | 小參數展開一階 |
| 不能直接代 | 理想導體解 $\vec{E}_\parallel = 0$ ⇒ 損耗為零 | 必須避開 $\vec{E}_\parallel$ |
| $\vec{H}_\parallel$ 連續 | Ohm 導體表面 $\vec{K}_f = 0$ | 理想導體解 $\vec{H}_\parallel \ne 0$ |
| 良導體表面能流 | $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_\parallel\right|^2$ | $\alpha \approx \beta$，相位差 45° |
| TM 模 | $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega^3\epsilon^2}{4\alpha k_T^4}\left|\frac{\partial E_z}{\partial n}\right|^2$ | $\vec{n}\times\left(\vec{e}_z\times\nabla_TE_z\right) = \frac{\partial E_z}{\partial n}\vec{e}_z$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| TE 模的 $\left|\vec{n}\times\vec{H}\right|^2$；沿管壁積分得單位長度損耗、衰減常數 | 第 133 集（波導管內的能量損耗（續）） |
| 同軸電纜 | 之後介紹 |

---

## 附：本集一句話總結

> **長方形波導管的 TM、TE 傳輸功率都正比於截面積；能量損耗來自低於最低截止頻率（不可原諒）、管內材質的導電性（$k_z$ 有虛部）與管壁不是理想導體——後者不能直接用理想導體解（$\vec{E}_\parallel = 0$ 會給零），而是「賴皮」利用 $\vec{H}_\parallel$ 連續且理想導體解的 $\vec{H}_\parallel$ 不為零，代入良導體表面的 $\left\langle\vec{S}\right\rangle\cdot\vec{n} = \frac{\mu_2\omega\delta}{4}\left|\vec{H}_\parallel\right|^2$，TM 模得 $\frac{\mu_2\omega^3\epsilon^2}{4\alpha k_T^4}\left|\partial E_z/\partial n\right|^2$。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。另註：講者於 [第 133 集](133-energy-loss-in-waveguides-2.md) 開頭 `00:00–03:06` 回顧指出，本集尾段板書展開 $\left|\vec{n}\times\vec{H}_T\right|^2$ 的中間步驟曾多處漏寫平方，經課堂學生更正；本筆記末段已直接呈現含完整平方之正確結果。）

---

*筆記依據中興大學物理系「電磁學（三）」11-2 錄影逐字稿（whisper large-v3-turbo，53:58）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4 整理。*
