---
course: 電磁學（三）（中興大學物理系）
episode: 118
lecture: 電磁學（三）6-3 電磁波向導體入射
date: 2021-11-02（YouTube 上傳日）
video: https://youtu.be/jn9iCkqthwY
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1 Eq. 9.128（趨膚深度，p. 414）、§9.4.2（pp. 416–417，Eqs. 9.139–9.148）、Prob. 9.22（p. 417）（PDF pp. 433、435–436）
---

# 第 118 集 · 電磁學（三）6-3：電磁波向導體入射——夾角 θ 就是折射角、導體的折射定律、良導體極限下折射角趨近零、考古題：會不會全反射、良導體反射係數趨近 1、導體殼屏蔽、穿透深度、理想導體表面的連接條件 [▶ 影片](https://youtu.be/jn9iCkqthwY)

← 上一集：[117（電磁波在導體中的傳播（再續））](117-em-waves-in-conductors-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[119（複習整理與補充修正）](119-review-summary-and-corrections.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 118 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（55:15，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**開頭與靜音／板書時段的幻覺字幕**——`00:00` 開頭混入俄文、芬蘭文、葡萄牙文、英文亂字（「чис mitä 百分之磁ência directors 参与三次科目提供查出的結合」）、`08:19`–`11:19`（「中文字幕提供／以上で終わります／谢谢观看／響鐘／杨栋梁／YK／櫃妝」）、`17:13` 句尾「Perez」、`18:24`–`19:24`（「五 二 五 中文字幕提供」）、`24:07`–`25:42`、`28:20` 句尾「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」、`38:38`–`39:08`（「按摩 來吧」）、`48:41`、`52:02`–`52:32`。這些時段講者在寫板書或等學生提問，沒有內容可還原。其餘：「電磁行波」→ 电磁醒波／电磁型波；「直線偏振」→ 直线偏认／直线偏正／直线偏证；「電場」→ 电厂；「複數值」→ 负数值；「實部／虛部」→ 十步／时步／实步／虚步／十部；「論證」→ 认证；「定律」→ 定率；「$\sin\theta_2$」→ 3θ2；「特例」→ 策例；「消掉」→ 小角；「一切恢復正常」→ 一切会不正常；「老弟」→ 老体（推定）；「波向量」→ 波相量；「絕緣介質」→ 绝缘见识／追缘戒指／绝对界值／绝缘戒指／这元体（指玻璃是絕緣體）；「取良導體極限」→ 持粮导体极限；「良導體」→ 粮导体／量导体／两导体／梁导体；「零正 $0^+$」→ 临正／零正；「擦掉」→ 插掉；「近似」→ 地零接近似（推定為「零級近似」）；「理想導體」→ 理想道题／零响导体；「入射」→ 入社／入秀；「$\tilde{\epsilon}_2$」→ ε2推头／Y2trito；「$\frac{\pi}{2}$」→ 2分之π；「$e^{i\pi/4}$」→ exponential pi 四分之拍；「$\frac{1+i}{\sqrt{2}}$」→ 根号二分之一加i 号；「化簡」→ 化解；「分子」→ 从里（推定）；「絕對值平方」→ 绝对是平方；「能量守恆」→ 能量受惑；「透進去」→ 凑进去；「$d$」→ 小低／小D；「導體」→ 导讯；「越厲害」→ 越伟大；「收到」→ 说到；「恰當」→ 差当；「衰減」→ 衰剪；「情形」→ 情绪／形成；「穿透深度」→ 参透深度；「連接條件」→ 点接条件；「高斯定律」→ 茨高斯定律；「趕快跟我講」→ 赶快跟证好（推定）；「更正」→ 跟证。

> 第 117 集證明了透入導體後 $\vec{\beta}$ 必垂直界面；本集接著推論。**夾角 θ 之謎解開**：$\vec{\alpha}$ 扮演原本兩絕緣介質問題中折射波的正常 $\vec{k}$，所以 $\vec{\alpha}$ 和 $\vec{\beta}$ 的夾角 $\theta$ 就是電磁波從外面打進導體時的**折射角** $\theta_2$。照舊推出入射、反射與 $\vec{\alpha}$ 共平面（POI）、反射定律，以及一條比較複雜的**導體折射定律**；$\sigma_c = 0$ 時恢復司乃耳定律。**良導體極限**下 $\sin\theta_2 \to 0^+$，折射角趨近零，$\vec{\alpha}$ 幾乎和 $\vec{\beta}$ 同方向——這就是第 116 集「為什麼 $\theta = 0$」的答案：良導體裡的電磁波一定是從外面傳進來的。**考古題**：從絕緣介質向導體入射會不會發生全反射？要討論 $n_1$、$n_2$ 大小與是否良導體。**反射**：$\vec{E}_{\text{入}} \perp \text{POI}$、$\mu_1 = \mu_2$，良導體 $\tilde{\epsilon}_2 \approx i\frac{\sigma_c}{\omega}$、$\sqrt{i} = \frac{1 + i}{\sqrt{2}}$，反射係數等於 1 減一個很小的數，理想導體時趨近 1——這**不是全反射**，是普通反射。**應用**：躲進良導體殼裡，振幅衰減 $e^{-\beta d}$，要讓 $\beta d$ 夠大；車殼則會讓手機收不到訊號（還好車有玻璃）。**穿透深度** $\delta = \frac{1}{\beta}$，理想導體（$\omega$ 固定、$\sigma_c \to \infty$）時 $\delta \to 0$，「一進去就死掉」。**理想導體表面的連接條件**：導體內 $\vec{E}$、$\vec{B}$ 都為零，所以外側 $\vec{E}_\parallel = 0$、$\vec{B}_\perp = 0$；但 $\vec{H}_\parallel$、$\vec{D}_\perp$ 未必為零，因為表面可能有傳導面電流與自由面電荷。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 夾角 θ 就是折射角](#1-夾角-θ-就是折射角)
- [2. 反射定律與導體的折射定律](#2-反射定律與導體的折射定律)
- [3. 良導體極限：折射角趨近零](#3-良導體極限折射角趨近零)
- [4. 考古題：向導體入射會不會全反射？](#4-考古題向導體入射會不會全反射)
- [5. 良導體的反射係數趨近 1（不是全反射）](#5-良導體的反射係數趨近-1不是全反射)
- [6. 應用：躲進導體殼](#6-應用躲進導體殼)
- [7. 四堂課回顧與穿透深度](#7-四堂課回顧與穿透深度)
- [8. 理想導體表面的連接條件](#8-理想導體表面的連接條件)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| $\theta$ = 折射角 | [▶ 00:30](https://youtu.be/jn9iCkqthwY?t=30) | —（課本只處理垂直入射） |
| 導體折射定律 | [▶ 05:10](https://youtu.be/jn9iCkqthwY?t=310) | — |
| 良導體 $\theta_2 \to 0$ | [▶ 11:52](https://youtu.be/jn9iCkqthwY?t=712) | — |
| 反射係數 → 1 | [▶ 26:46](https://youtu.be/jn9iCkqthwY?t=1606) | Eqs. 9.146–9.148（p. 417）、Prob. 9.22 |
| 穿透深度 | [▶ 45:06](https://youtu.be/jn9iCkqthwY?t=2706) | Eq. 9.128（p. 414） |
| 理想導體連接條件 | [▶ 47:43](https://youtu.be/jn9iCkqthwY?t=2863) | Eq. 9.139（p. 416） |

---

## 1. 夾角 θ 就是折射角

[▶ 00:30](https://youtu.be/jn9iCkqthwY?t=30)

**複習第 117 集**（[▶ 00:30](https://youtu.be/jn9iCkqthwY?t=30)–[▶ 02:04](https://youtu.be/jn9iCkqthwY?t=124)）：直線偏振單頻均勻平面行波從真空或絕緣介質向導體入射，導體表面一樣要滿足連接條件。用第一條——電場平行界面的分量連續，在界面任一點、任一時刻都要成立：
- 任一時刻 ⇒ 入射、反射、折射後角頻率都不變；
- 界面上原點可任意選取，所以對任意 $x$、$y$ 都要成立 ⇒ 取 $z = 0$ 後，衰減因子中 $\vec{\beta}$ 的 $x$、$y$ 分量必須為零，衰減因子等於 1，剩下三個振盪因子，連接條件才有希望成立（必要條件）。

所以電磁波一旦透入導體，複數 $\vec{k}$ 的虛部向量 $\vec{\beta}$ **一定垂直於界面**。

**Step：$\theta$ 是折射角**（[▶ 02:04](https://youtu.be/jn9iCkqthwY?t=124)–[▶ 04:10](https://youtu.be/jn9iCkqthwY?t=250)）：實部向量 $\vec{\alpha}$ 扮演以前兩絕緣介質入反折射問題中折射波的正常 $\vec{k}$。所以 $\vec{\alpha}$ 和 $\vec{\beta}$（界面法線方向）的夾角 $\theta$，就是電磁波從絕緣介質打到導體表面時的**折射角** $\theta_2$。「我們終於知道為什麼 $\theta$ 要取那個值了——當初這個電磁波從外面闖進來，在界面上的折射角，就是 $\vec{\alpha}$ 和 $\vec{\beta}$ 之間的夾角。」

$z$ 軸取成垂直界面、從界面指進導體內部，$\vec{\beta} = \beta\,\vec{e}_z$，衰減因子 $e^{-\vec{\beta}\cdot\vec{r}} = e^{-\beta z}$。第 116 集的 $\alpha$、$\beta$ 一般式照用，只是 $\theta$ 確定是 $\theta_2$：

$$
\alpha = \omega\sqrt{\frac{\epsilon_2\mu_2}{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon_2\omega\cos\theta_2}\right)^2} + 1\right]^{1/2},\qquad
\beta = \omega\sqrt{\frac{\epsilon_2\mu_2}{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon_2\omega\cos\theta_2}\right)^2} - 1\right]^{1/2}
$$

【課堂討論】（[▶ 04:10](https://youtu.be/jn9iCkqthwY?t=250)、[▶ 04:40](https://youtu.be/jn9iCkqthwY?t=280)）學生指出板書的錯誤（推定是 $\theta$ 沒改寫成 $\theta_2$）：「非常好，一不小心就被你找到錯誤，有專心聽講。」

---

## 2. 反射定律與導體的折射定律

[▶ 05:10](https://youtu.be/jn9iCkqthwY?t=310)

一切跟以前一樣（講得很快）（[▶ 05:10](https://youtu.be/jn9iCkqthwY?t=310)–[▶ 06:13](https://youtu.be/jn9iCkqthwY?t=373)）：
- 入射波 $\vec{k}$、反射波 $\vec{k}'$、折射波的實部向量 $\vec{\alpha}$ 三者**共平面**，有入射平面（POI）的概念；
- 取 $xy$ 平面為界面、$xz$ 平面為 POI，則 $k'_y = \alpha_y = 0$；
- $k_x = k'_x$ ⇒ **反射定律** $\theta_1 = \theta'_1$；
- $k_x = \alpha_x$，而 $\alpha_x = \alpha\sin\theta_2$ ⇒ 比較複雜的折射定律。

**導體的折射定律**（[▶ 06:13](https://youtu.be/jn9iCkqthwY?t=373)、[▶ 06:44](https://youtu.be/jn9iCkqthwY?t=404)）：$k = \omega\sqrt{\epsilon_1\mu_1}$，代入 $\alpha$。以折射率 $n_1 = c\sqrt{\epsilon_1\mu_1}$、$n_2 = c\sqrt{\epsilon_2\mu_2}$ 寫：

$$
n_1\sin\theta_1 = n_2\sin\theta_2\cdot\frac{1}{\sqrt{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon_2\omega\cos\theta_2}\right)^2} + 1\right]^{1/2}
$$

（以折射率寫的形式依講者「$n_1$、$n_2$ 分別是絕緣介質和導電介質的折射率」〔[▶ 23:05](https://youtu.be/jn9iCkqthwY?t=1385)〕整理。）

**特例**（[▶ 06:44](https://youtu.be/jn9iCkqthwY?t=404)、[▶ 07:14](https://youtu.be/jn9iCkqthwY?t=434)）：$\sigma_c = 0$（第二個介質也是絕緣體），$\sqrt{1} = 1$，$1 + 1 = 2$，開根號 $\sqrt{2}$ 和 $\frac{1}{\sqrt{2}}$ 消掉，恢復兩絕緣介質的折射定律 $n_1\sin\theta_1 = n_2\sin\theta_2$。所以這條折射定律那麼複雜，都是 $\sigma_c \ne 0$ 搞的。

最重要的收穫：終於知道複數波向量的實部 $\vec{\alpha}$ 和虛部 $\vec{\beta}$ 的夾角為什麼取那個值（[▶ 07:46](https://youtu.be/jn9iCkqthwY?t=466)）。

---

## 3. 良導體極限：折射角趨近零

[▶ 11:52](https://youtu.be/jn9iCkqthwY?t=712)

**Step 1：近似**（[▶ 11:52](https://youtu.be/jn9iCkqthwY?t=712)、[▶ 12:24](https://youtu.be/jn9iCkqthwY?t=744)）：被入射的導體是良導體，$\frac{\sigma_c}{\epsilon_2\omega} \gg 1$，折射定律右側近似為

$$
n_1\sin\theta_1 \approx n_2\sin\theta_2\cdot\frac{1}{\sqrt{2}}\sqrt{\frac{\sigma_c}{\epsilon_2\omega\cos\theta_2}}
$$

**Step 2：處理 $\cos\theta_2$**（[▶ 12:24](https://youtu.be/jn9iCkqthwY?t=744)–[▶ 13:36](https://youtu.be/jn9iCkqthwY?t=816)）：「討厭」，$\cos\theta_2$ 以開根號的形式出現在分母，沒辦法化成 $\tan\theta_2$。把 $\cos\theta_2$ 寫成 $\sqrt{1 - \sin^2\theta_2}$，開根號再開根號是四分之一次方。兩邊平方整理：

$$
\frac{\sin^2\theta_2}{\sqrt{1 - \sin^2\theta_2}} \approx \frac{2\epsilon_2\omega}{\sigma_c}\cdot\frac{n_1^2\sin^2\theta_1}{n_2^2}
$$

（這一行的整理是依講者口述步驟推論的寫法；板書未念出。）良導體極限下 $\frac{\sigma_c}{\epsilon_2\omega}$ 非常大，右側非常小。

**Step 3：結論**（[▶ 13:36](https://youtu.be/jn9iCkqthwY?t=816)–[▶ 17:13](https://youtu.be/jn9iCkqthwY?t=1033)）：$\sin^2\theta_2$、$\sin\theta_2$ 都是非常小的正數，趨近 $0^+$，所以折射角 $\theta_2$ 也趨近 $0^+$。注意上節課證明 $\vec{\beta} \perp$ 界面時，沒用到導體是不是良導體，那個已經確定；現在如果是良導體，$\theta_2$ 非常非常小，$\vec{\alpha}$ 和 $\vec{\beta}$ 幾乎同方向。

所以第 116 集的懸念——導體內 $\vec{\alpha}$ 和 $\vec{\beta}$ 為什麼會同方向——應該是因為**這個導體是良導體**：良導體內部的電磁波一定是從外面傳進來的，於是 $\vec{\alpha}$、$\vec{\beta}$ 幾乎同方向；理想導體則確定夾角是零（[▶ 17:54](https://youtu.be/jn9iCkqthwY?t=1074)）。

**兩張圖總結**（[▶ 20:01](https://youtu.be/jn9iCkqthwY?t=1201)–[▶ 21:34](https://youtu.be/jn9iCkqthwY?t=1294)）：
- **一般導體**：$\vec{\beta}$ 一定垂直界面，$\vec{\alpha}$ 和 $\vec{\beta}$ 的夾角是折射角（$\theta_1$ 是入射角與反射角）。
- **良導體**：$\vec{\beta}$ 仍垂直界面，$\vec{\alpha}$ 幾乎和 $\vec{\beta}$ 同方向。【口頭】「以後我偷懶，乾脆做零級近似，把那個夾角就設成零，這樣數學最簡單。」夾角越來越小、趨近 $0^+$；理想導體就是零。

---

## 4. 考古題：向導體入射會不會全反射？

[▶ 21:34](https://youtu.be/jn9iCkqthwY?t=1294)

【口頭】講者去年和前年教這門課時出過的期中考題（[▶ 21:34](https://youtu.be/jn9iCkqthwY?t=1294)–[▶ 24:07](https://youtu.be/jn9iCkqthwY?t=1447)）：

> 單頻平面電磁行波從絕緣介質（包含真空）向一個導體表面入射，入射角介於 0° 到 90° 之間任意。請分析、判斷、討論：會不會發生全反射？

- 導體是不是良導體，不知道，要討論（$\sigma_c$ 普通大，或很大）。
- 折射定律前面有 $n_1$（絕緣介質）、$n_2$（導電介質），誰大誰小沒說，要設想 $n_1 > n_2$、$n_1 = n_2$、$n_1 < n_2$ 各種可能。
- 也許某種情況會發生全反射、某種情況不會。「這個習題要耐著性子做，觀念要清楚。」

（本題是考古題，課堂未給答案；第 5 節講者提醒「良導體反射係數趨近 1」**不是**這題的答案。）

---

## 5. 良導體的反射係數趨近 1（不是全反射）

[▶ 26:46](https://youtu.be/jn9iCkqthwY?t=1606)

**Step 1：套公式**（[▶ 26:46](https://youtu.be/jn9iCkqthwY?t=1606)、[▶ 29:39](https://youtu.be/jn9iCkqthwY?t=1779)）：入射波直線偏振垂直 POI（平行 POI 交給學生分析）。套第 110 集 $\vec{E}_{\text{入}} \perp \text{POI}$ 的反射振幅比，取 $\mu_1 = \mu_2$（絕緣介質和導電介質磁性差不太多），$\mu$ 消掉：

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{\sqrt{\epsilon_1}\cos\theta_1 - \sqrt{\tilde{\epsilon}_2}\cos\theta_2}{\sqrt{\epsilon_1}\cos\theta_1 + \sqrt{\tilde{\epsilon}_2}\cos\theta_2}
$$

但現在第二個介質是導體，$\tilde{\epsilon}_2 = \epsilon_2 + i\frac{\sigma_c}{\omega}$ 有實部有虛部，分子分母之間有蠻有意思的相對相位。

**Step 2：良導體近似**（[▶ 27:16](https://youtu.be/jn9iCkqthwY?t=1636)–[▶ 28:20](https://youtu.be/jn9iCkqthwY?t=1700)、[▶ 30:11](https://youtu.be/jn9iCkqthwY?t=1811)）：$\tilde{\epsilon}_2$ 的實部相對於虛部可忽略（等號要改成近似）：

$$
\tilde{\epsilon}_2 \approx i\frac{\sigma_c}{\omega},\qquad
\sqrt{i} = \left(e^{i\pi/2}\right)^{1/2} = e^{i\pi/4} = \frac{1 + i}{\sqrt{2}},\qquad
\sqrt{\tilde{\epsilon}_2} \approx \sqrt{\frac{\sigma_c}{\omega}}\,\frac{1 + i}{\sqrt{2}}
$$

**Step 3：反射係數**（[▶ 30:11](https://youtu.be/jn9iCkqthwY?t=1811)–[▶ 31:14](https://youtu.be/jn9iCkqthwY?t=1874)）：分子分母只差中間的正負號，會做分子就會做分母——耐著性子把分子、分母的實部與虛部都找出來，再代入反射係數的定義，共同因子消掉。（時間關係講得比較簡略。）結果：良導體極限下，取絕對值平方後等於 **1 減去一個非常小的數**；$\sigma_c$ 越來越大到理想導體，那個小數趨近 0，**反射係數趨近 1**。

> 以下**不是逐字稿內容**，是依上式推論的計算。良導體 $\theta_2 \approx 0$（第 3 節），令 $\gamma \equiv \frac{\sqrt{\sigma_c/\left(2\omega\right)}\cos\theta_2}{\sqrt{\epsilon_1}\cos\theta_1} \gg 1$，則
> $$
> \frac{E_{\text{反}0}}{E_{\text{入}0}} \approx \frac{1 - \gamma - i\gamma}{1 + \gamma + i\gamma},\qquad
> R = \frac{\left(1 - \gamma\right)^2 + \gamma^2}{\left(1 + \gamma\right)^2 + \gamma^2} = \frac{1 - 2\gamma + 2\gamma^2}{1 + 2\gamma + 2\gamma^2} \approx 1 - \frac{2}{\gamma}
> $$
> $\gamma \to \infty$（理想導體）時 $R \to 1$，振幅比 $\to -1$（反射波差 180°）。

**不是全反射**（[▶ 31:45](https://youtu.be/jn9iCkqthwY?t=1905)、[▶ 32:15](https://youtu.be/jn9iCkqthwY?t=1935)）：【口頭】「注意啊，這個不是全反射，而是一般的入射、反射跟折射。不要因為這樣就說上個習題的答案有了。」這是普通的反射，只是反射係數是 1；根據能量守恆，沒有能量透進去。所以良導體對電磁波有非常好的反射性質，理想導體則把全部能量反射回去。

【課本補充】Griffiths §9.4.2（pp. 416–417）處理垂直入射：$\tilde{E}_{0R} = \frac{1 - \tilde{\beta}}{1 + \tilde{\beta}}\tilde{E}_{0I}$，$\tilde{\beta} \equiv \frac{\mu_1 v_1}{\mu_2\omega}\tilde{k}_2$ 是複數（Eqs. 9.146–9.147）；理想導體 $\tilde{E}_{0R} = -\tilde{E}_{0I}$、$\tilde{E}_{0T} = 0$，全部反射並有 180° 相移（Eq. 9.148）——所以好導體可做鏡子：玻璃背面鍍一層薄銀，銀在光頻的趨膚深度不到 100 Å。Prob. 9.22 算空氣到銀的反射係數。

---

## 6. 應用：躲進導體殼

[▶ 32:15](https://youtu.be/jn9iCkqthwY?t=1935)

【口頭】（[▶ 32:15](https://youtu.be/jn9iCkqthwY?t=1935)–[▶ 38:02](https://youtu.be/jn9iCkqthwY?t=2282)）如果不想受到電磁波的傷害，可以躲到良導體裡面（理想導體真實世界不存在）。但小心：實心導體你進不去，必須做成一個殼，裡面是空間——那空間不是真空（真空你不能呼吸），是大氣，絕緣介質。

**畫圖**：電磁波從外部打進來（外太空、太陽、宇宙射線都可以），人躲在導體殼裡。殼的厚度 $d$。假設是良導體殼，透射進去後 $\vec{\alpha}$、$\vec{\beta}$ 幾乎一致，都沿垂直殼面的方向（叫 $r$ 方向），所以

$$
\left(\text{振盪}\right)\times e^{-\beta r}
$$

電磁波剛打到表面時電場、磁場振幅取為 1，穿過厚度 $d$ 到內側時振幅是 $e^{-\beta d}$。

- 為了保護自己：$d$ 做大一點？太寬要花很多材料、很花錢。$d$ 薄一點就用好一點的導體，讓 $\beta$ 大。總之要讓 **$\beta d$ 夠大**，衰減夠快，傳到裡面幾乎衰減掉，傷不到你。導電性質越好，$\beta$ 越大，衰減越厲害。
- 反過來：如果金屬殼是車子的外殼，你坐在車裡講手機，外面的電磁波都衰減掉，就收不到訊號。不過用金屬殼描述車子可能不太恰當——一般車子有好幾面玻璃，玻璃是絕緣體，所以還不至於在車裡聽不到任何訊號。

---

## 7. 四堂課回顧與穿透深度

[▶ 40:00](https://youtu.be/jn9iCkqthwY?t=2400)

**回顧**（[▶ 40:00](https://youtu.be/jn9iCkqthwY?t=2400)–[▶ 45:06](https://youtu.be/jn9iCkqthwY?t=2706)）：連著四堂課（含上週第三堂）討論電磁波與導體。
1. **先只看導體內部、不管表面**：$\vec{k} = \vec{\alpha} + i\vec{\beta}$；$e^{-\vec{\beta}\cdot\vec{r}}$ 是衰減，衰減方向還沒搞清楚，但程度跟 $\beta$ 成正比，$\sigma_c$ 越大 $\beta$ 越大、衰減越厲害。這非常合理：導電性越好，導電電子越多，電磁波的能量越容易傳到導電電荷身上，所以衰減更多。$e^{i\vec{\alpha}\cdot\vec{r}}$ 是普通振盪，由它找相速率，相速度方向是 $\vec{\alpha}$ 的方向。但只在裡面討論，搞不清楚 $\vec{\alpha}$、$\vec{\beta}$ 的夾角。
2. **上節課起：從絕緣介質向導體表面入射**：赫然發現 $\vec{\beta}$ 必垂直界面（沿 $+z$），夾角是折射角，由折射定律決定。入射角是我打進去的，我知道（不知道也可以量）；外面的 $n_1$ 知道；導體的 $\sigma_c$、$\epsilon_2$、$\mu_2$、$n_2$ 量一下也知道。代進去，那個數字雖然複雜，用電腦很快就跑出來，給 $\theta_1$ 就得 $\theta_2$。
3. **良導體極限**（數學比較簡單）：$\theta_2$ 趨近 $0^+$，$\vec{\alpha}$ 也變成 $\vec{\beta}$ 的方向，都垂直界面。

**穿透深度**（[▶ 45:06](https://youtu.be/jn9iCkqthwY?t=2706)–[▶ 47:43](https://youtu.be/jn9iCkqthwY?t=2863)）：講全反射時有穿透深度（第 113 集）；現在電磁波向良導體入射，穿進去後會衰減，用衰減得很厲害的深度定義穿透深度，仍用希臘字母小寫 $\delta$：

$$
\delta = \frac{1}{\beta}
$$

良導體極限下穿透深度越來越短，最後趨近 $0^+$。如果不只是良導體、還是**理想導體**（$\sigma_c$ 真的變成 $+\infty$），$\beta \to \infty$，穿透深度真的是 $0^+$——【口頭】「一進去就死掉」，既沒有電場也沒有磁場。

**哪一個極限**（[▶ 46:43](https://youtu.be/jn9iCkqthwY?t=2803)、[▶ 47:13](https://youtu.be/jn9iCkqthwY?t=2833)）：這裡的理想導體極限是 **$\omega$ 固定、$\sigma_c \to +\infty$**；不要和「$\sigma_c$ 固定很大（良導體）、$\omega \to 0^+$」搞混，兩個極限不一樣（見第 117 集）。

【課本補充】Griffiths Eq. 9.128（p. 414）把 $d \equiv \frac{1}{\kappa}$ 稱為趨膚深度（skin depth），衡量波能穿進導體多深。

---

## 8. 理想導體表面的連接條件

[▶ 47:43](https://youtu.be/jn9iCkqthwY?t=2863)

電磁波由絕緣介質（含真空）向理想導體表面入射。外面叫區域 1，理想導體內部叫區域 2（[▶ 49:38](https://youtu.be/jn9iCkqthwY?t=2978)–[▶ 54:34](https://youtu.be/jn9iCkqthwY?t=3274)）。

1. **$\vec{E}_\parallel$ 連續**（法拉第定律積分形式），在界面任一點、任一時刻：區域 1 的平行分量包含入射**加上**反射（不要忘了其中一個），等於理想導體內緊貼表面的折射波平行分量——但一透進去就死掉，是零：
   $$\vec{E}_{\text{入}\parallel} + \vec{E}_{\text{反}\parallel} = \vec{0}$$
2. **$\vec{B}_\perp$ 連續**（磁的高斯定律積分形式）：區域 2 從內部向表面逼近也是零：
   $$\vec{B}_{\text{入}\perp} + \vec{B}_{\text{反}\perp} = \vec{0}$$
3. **$\vec{H}_\parallel$**（安培定律積分形式巧妙用在界面）：區域 2 死掉了是零；但理想導體表面**可能有傳導面電流**，所以入射加反射的 $\vec{H}_\parallel$ **未必是零**。
4. **$\vec{D}_\perp$**（$\nabla\cdot\vec{D} = \rho_f$ 的積分形式）：理想導體內 $\vec{E}$ 死掉，$\vec{D}$ 也跟著死掉；但表面**可能有自由面電荷密度**，所以外側 $\vec{D}_\perp$ 沒有一定要等於零。

後兩條「要小心」，以後有機會回過頭再討論。

【口頭】（[▶ 54:34](https://youtu.be/jn9iCkqthwY?t=3274)、[▶ 55:04](https://youtu.be/jn9iCkqthwY?t=3304)）時間有點超過；講解大體完整，若有遺漏下週一開始補充。「我又寫錯了什麼，趕快跟我講，不要讓我下個禮拜再更正，那太醜了。」

【課本補充】Griffiths Eq. 9.139（p. 416）寫出有自由電荷、電流時的一般連接條件：$\epsilon_1E_1^\perp - \epsilon_2E_2^\perp = \sigma_f$、$B_1^\perp - B_2^\perp = 0$、$\vec{E}_1^\parallel - \vec{E}_2^\parallel = 0$、$\frac{1}{\mu_1}\vec{B}_1^\parallel - \frac{1}{\mu_2}\vec{B}_2^\parallel = \vec{K}_f\times\hat{n}$。課本並指出：歐姆導體（$\sigma$ 有限）不能有自由面電流，否則邊界上電場要無窮大——所以面電流只在理想導體才出現。

---

## 9. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| $\vec{\beta}$ 方向 | $\vec{\beta} = \beta\,\vec{e}_z$（垂直界面） | $\vec{E}_\parallel$ 連續對任意 $x$、$y$ 成立 |
| 夾角 | $\theta = \theta_2$（折射角） | $\vec{\alpha}$ 扮演折射波的 $\vec{k}$ |
| 反射定律 | $\theta'_1 = \theta_1$ | $k_x = k'_x$ |
| 導體折射定律 | $n_1\sin\theta_1 = n_2\sin\theta_2\frac{1}{\sqrt{2}}\left[\sqrt{1 + \left(\frac{\sigma_c}{\epsilon_2\omega\cos\theta_2}\right)^2} + 1\right]^{1/2}$ | $k_x = \alpha\sin\theta_2$；$\sigma_c = 0$ 恢復司乃耳 |
| 良導體 | $\theta_2 \to 0^+$，$\vec{\alpha} \parallel \vec{\beta}$ | 右側因子很大 |
| $\sqrt{\tilde{\epsilon}_2}$（良導體） | $\sqrt{\frac{\sigma_c}{\omega}}\frac{1 + i}{\sqrt{2}}$ | $\sqrt{i} = e^{i\pi/4}$ |
| 反射係數（良導體，推論） | $R \approx 1 - \frac{2}{\gamma} \to 1$ | 普通反射，不是全反射 |
| 導體殼 | 內側振幅 $e^{-\beta d}$ | 讓 $\beta d$ 夠大 |
| 穿透深度 | $\delta = \frac{1}{\beta}$；理想導體 $\delta \to 0^+$ | $\omega$ 固定、$\sigma_c \to \infty$ |
| 理想導體表面 | $\vec{E}_\parallel = 0$、$\vec{B}_\perp = 0$；$\vec{H}_\parallel$、$\vec{D}_\perp$ 未必為零 | 面電流、面電荷 |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 理想導體表面的 $\vec{H}_\parallel$（面電流）、$\vec{D}_\perp$（面電荷） | 講者說「以後會回過頭來討論」 |
| 理想導體邊界條件 | 波導、共振腔（Griffiths §9.5） |
| 考古題：向導體入射會不會全反射 | 習題 |

---

## 附：本集一句話總結

> **電磁波從絕緣介質打進導體時，$\vec{\beta}$ 必垂直界面，$\vec{\alpha}$ 與 $\vec{\beta}$ 的夾角就是折射角，由一條含 $\sigma_c$ 的折射定律決定；良導體極限下折射角趨近零（所以 $\vec{\alpha} \parallel \vec{\beta}$）、反射係數趨近 1（普通反射，不是全反射）、穿透深度 $\delta = 1/\beta$ 趨近零；理想導體表面外側 $\vec{E}_\parallel = 0$、$\vec{B}_\perp = 0$，但可有面電流與面電荷。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」6-3 錄影逐字稿（whisper large-v3-turbo，55:15）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4 整理。*
