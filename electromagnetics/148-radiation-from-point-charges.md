---
course: 電磁學（三）（中興大學物理系）
episode: 148
lecture: 電磁學（三）16-3 點電荷的電磁輻射
date: 2022-01-24（YouTube 上傳日）
video: https://youtu.be/LCnrblr8Mpo
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.3（pp. 476–477，Eqs. 11.38–11.42）、§10.3.1（pp. 451–453，Eqs. 10.39–10.44）（PDF pp. 470–472、495–496）
---

# 第 148 集 · 電磁學（三）16-3：點電荷的電磁輻射——磁偶極的 Poynting 向量與功率、磁偶極與電偶極輻射的公平比較、為什麼磁比電「矮一截」；點電荷的 $\rho$、$\vec{J}$、δ 函數積分的陷阱、因果律與推遲時間方程、推遲時間恰有一個解（反證法＋擴張光球圖解） [▶ 影片](https://youtu.be/LCnrblr8Mpo)

← 上一集：[147（磁偶極輻射）](147-magnetic-dipole-radiation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[149（運動的點電荷的電磁勢）](149-moving-point-charge-potentials.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 148 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（47:24，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §11.1.3、§10.3.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`06:20` 句尾至 `12:05`（下課休息，「10分钟／字幕志愿者…／请不吝点赏…」）、`13:41` 句尾至 `14:59`、`19:08` 句尾至 `19:41`、`25:25` 句尾至 `29:16`（「字幕志愿者…／繁衣 Nacht／antwort yum」）、`33:26` 句尾至 `35:30`、`38:06` 句尾至 `39:47`。這些時段講者在寫板書，沒有內容可還原；板書公式依前後文與 Griffiths 補出並標明。其餘：「單頻」→ 單瓶；「餘弦」→ 虛弦；「原點」→ 圓點；「$\frac{1}{c}$」→ 二分之一（推定）；「Poynting 向量」→ pointing向量；「徑向」→ 镜向；「時變」→ 十遍／识变；「電偶極」→ 电偶级／电氧级／电偶机；「磁偶極」→ 词偶级／磁氧级／磁氧机／磁偶级；「場點」→ 长点；「草寫的 $\mathscr{R}$」→ 槽写的R；「電磁輻射」→ 电子辐射；「線度」→ 限度；「電流強度」→ 电流长度（推定）；「簡諧振盪」→ 减斜震荡；「磁荷」→ 磁合／磁鹤／磁壳；「磁偶極」（磁荷做成的）→ 磁壳机；「配成」→ 派成；「點電荷」→ 点电和／点变后；「微分」→ 为分；「純量勢、向量勢」→ 纯量式上量式；「$\vec{w}$」→ Omega（講者特別說「那個是 W，那個不叫 Omega」）；「見獵心喜」→ 见列星形／建立信息；「常向量」→ 长项量／长相量；「$t_r$」→ T2／TR／Tr；「因果律」→ 因果率；「有值」→ 有致；「給定已知」→ 给定理质；「未知待解」→ 未知代减；「可以解」→ 可以减；「超越方程」→ 超越了；「反證法」→ 反正法；「挑」→ 敲；「解」→ 减；「交點」→ 焦点；「$t$ 值」→ 梯值；「運動倒放」→ 运动反射（推定）；「錄影機」→ V8（V8 攝影機，推定）；「粒子」→ 例子；「從古到今」→ 从古道金；「Jacobian」→ 亚扣变因子；「下個禮拜」→ 上个礼拜（講者口誤，見內文）。

> 先把上一集的磁偶極輻射收尾：Poynting 向量沿徑向、在 0 與正值間振盪，週期平均功率同樣 $\propto \omega^4$。**公平比較**磁偶極與電偶極：線度同數量級、電流強度相同（$I_0 = q_0\omega$），比值 $\frac{P^M}{P^E} \sim \left(\frac{\text{線度}}{\text{波長}}\right)^2 \ll 1$——因為真實世界沒有磁荷，磁偶極只能用小電流迴路做，磁效應是電效應的相對論效應，總是比電「矮一截」。接著開始**點電荷的電磁輻射**：軌跡 $\vec{w}\left(t\right)$ 給定，$\rho = q\,\delta^3\left(\vec{r} - \vec{w}\left(t\right)\right)$、$\vec{J} = \rho\dot{\vec{w}}$。代進 Lorenz 規範的推遲勢時，**千萬不要**一看到 δ 函數就見獵心喜直接取值——δ 函數裡被減掉的 $\vec{w}\left(t_r\right)$ 隨 $\vec{r}'$ 變（因為 $t_r$ 隨 $\vec{r}'$ 變），不是常向量。因果律：在 $\left(\vec{r}, t\right)$ 測到的場是點電荷在較早時刻 $t_r$ 發出的，$t_r$ 滿足 $\left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)$——高度非線性、甚至超越方程。證明它**恰有一個解**：關鍵是速率永遠小於光速；不會有兩個解用反證法（三角不等式 ⇒ 平均速度超光速，矛盾）；必定有解用虛擬的擴張光球圖解。思考問題：點電荷若在 $t_0$ 才被造出來，何時無解？下週做 δ 函數積分，會出現一個 Jacobian 因子。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 磁偶極輻射的功率](#1-磁偶極輻射的功率)
- [2. 磁偶極與電偶極的公平比較](#2-磁偶極與電偶極的公平比較)
- [3. 點電荷的 ρ、J 與 δ 函數的陷阱](#3-點電荷的-ρj-與-δ-函數的陷阱)
- [4. 因果律與推遲時間方程](#4-因果律與推遲時間方程)
- [5. 推遲時間恰有一個解](#5-推遲時間恰有一個解)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 磁偶極功率 | [▶ 00:00](https://youtu.be/LCnrblr8Mpo?t=0) | Eqs. 11.38–11.40（p. 476） |
| 公平比較 | [▶ 02:04](https://youtu.be/LCnrblr8Mpo?t=124) | Eqs. 11.41–11.42（pp. 476–477） |
| 點電荷 $\rho$、$\vec{J}$、δ 陷阱 | [▶ 12:05](https://youtu.be/LCnrblr8Mpo?t=725) | §10.3.1、Eqs. 10.39–10.40（p. 451） |
| 因果律、$t_r$ 方程 | [▶ 18:37](https://youtu.be/LCnrblr8Mpo?t=1117) | Eq. 10.44（p. 453） |
| 恰有一個解 | [▶ 30:49](https://youtu.be/LCnrblr8Mpo?t=1849) | p. 453（「at most one point」） |

---

## 1. 磁偶極輻射的功率

[▶ 00:00](https://youtu.be/LCnrblr8Mpo?t=0)

上一集（第 147 集）已把近乎理想、很小、單頻餘弦振盪的磁偶極的輻射電場與輻射磁場找到，並改寫成座標軸方向任意、原點任意的一般式（$\vec{B}_{\mathrm{rad}}$ 的大小是 $\vec{E}_{\mathrm{rad}}$ 的 $\frac{1}{c}$）。

**Poynting 向量**（[▶ 00:32](https://youtu.be/LCnrblr8Mpo?t=32)–[▶ 01:02](https://youtu.be/LCnrblr8Mpo?t=62)）：方向沿徑向向外；因為是 $\cos$ 的平方，時變時在 0 與 1 之間振盪，不會正負正負。

**週期平均功率**（[▶ 01:02](https://youtu.be/LCnrblr8Mpo?t=62)–[▶ 02:04](https://youtu.be/LCnrblr8Mpo?t=124)）：面積分後仍與 $\omega^4$ 成正比——電偶極輻射的這個特色這裡也保留。圖上不畫座標軸；小磁偶極（正圓形小線圈的圓心）可以放在任意點 $\vec{r}_0$，$\vec{\mathscr{R}} = \vec{r} - \vec{r}_0$。

> 以下**不是逐字稿內容**：板書式子字幕沒有念出，依 Griffiths Eqs. 11.39–11.40 補出（$m_0 = \pi b^2I_0$，$\theta$ 是 $\vec{\mathscr{R}}$ 與 $\hat{m}$ 的夾角）：
> $$\langle\vec{S}\rangle = \frac{\mu_0m_0^2\omega^4}{32\pi^2c^3}\frac{\sin^2\theta}{\mathscr{R}^2}\hat{\mathscr{R}},\qquad \langle P^M\rangle = \frac{\mu_0m_0^2\omega^4}{12\pi c^3}$$

---

## 2. 磁偶極與電偶極的公平比較

[▶ 02:04](https://youtu.be/LCnrblr8Mpo?t=124)

**Step 1：相除**（[▶ 02:04](https://youtu.be/LCnrblr8Mpo?t=124)–[▶ 03:07](https://youtu.be/LCnrblr8Mpo?t=187)）：左上角 $M$ 代表 magnetic、$E$ 代表 electric。相除後很多因子消掉：$\sin^2\theta$、$\omega^4$、$\frac{1}{\mathscr{R}^2}$ 都消掉，與距離無關（「所以這個才叫做電磁輻射」）。講者提醒：板書上這裡沒有負號，「我這邊寫得不好，讓學生誤會就不好」。

$$
\frac{\langle P^M\rangle}{\langle P^E\rangle} = \left(\frac{m_0}{p_0c}\right)^2
$$

**Step 2：公平的比較**（[▶ 03:07](https://youtu.be/LCnrblr8Mpo?t=187)–[▶ 04:08](https://youtu.be/LCnrblr8Mpo?t=248)）：把 $m_0$、$p_0 = q_0s$（正負電荷的距離）寫回去。要公平：
- 兩者的**線度**在同一數量級；
- 電偶極的兩電荷之間有電流來回流動，強度是 $q_0\omega$；磁偶極的電流強度也要一樣：$I_0 = q_0\omega$。

**Step 3：結果**（[▶ 04:08](https://youtu.be/LCnrblr8Mpo?t=248)）：比值是「線度除以波長」的平方，遠比 1 小：

$$
\frac{\langle P^M\rangle}{\langle P^E\rangle} \sim \left(\frac{\text{線度}}{\lambda}\right)^2 \ll 1
$$

小磁偶極的單頻電磁輻射功率，遠小於同角頻率的小電偶極。

【課本補充】Griffiths 取 $d = \pi b$ 作比較，得 $\frac{P_{\mathrm{magnetic}}}{P_{\mathrm{electric}}} = \left(\frac{\omega b}{c}\right)^2$（Eq. 11.42）；$\frac{\omega b}{c}$ 正是近似 2 假設很小的量，這裡還平方。

> 以下**不是逐字稿內容**，是依上式推論的驗算：$m_0 = \pi b^2I_0 = \pi b^2q_0\omega$，$p_0 = q_0d = q_0\pi b$，所以 $\frac{m_0}{p_0c} = \frac{\pi b^2q_0\omega}{\pi bq_0c} = \frac{\omega b}{c} = \frac{2\pi b}{\lambda}$。

**為什麼磁比電矮一截**（[▶ 04:38](https://youtu.be/LCnrblr8Mpo?t=278)–[▶ 06:20](https://youtu.be/LCnrblr8Mpo?t=380)）：這應該不意外。真實世界到目前為止沒有發現磁單極（磁荷），所以磁偶極只能是一個小小的封閉電流線路，沒辦法像電偶極那樣用一正一負的磁荷做。

【口頭】如果真實世界有磁荷，就可以把一個磁荷和相反符號的磁荷配成「磁荷偶極」，讓磁荷量單頻時變，那個輻射功率就會和電偶極相當。可是因為不存在磁荷，**磁效應淪為電效應的相對論效應**，所以磁的部分總是比電的部分矮了一截。

---

## 3. 點電荷的 ρ、J 與 δ 函數的陷阱

[▶ 12:05](https://youtu.be/LCnrblr8Mpo?t=725)

**設定**（[▶ 12:05](https://youtu.be/LCnrblr8Mpo?t=725)–[▶ 13:09](https://youtu.be/LCnrblr8Mpo?t=789)）：第 16 週第三節課。質量 $m$、電量 $q$ 的點電荷相對於某個良好的慣性系（通常是實驗室參考系）運動，**運動軌跡事先給定已知**。$\vec{w}\left(t\right)$ 是它在時刻 $t$ 的位置向量——不用 $\vec{r}$，因為 $\vec{r}$ 保留給場點。

**Step 1：$\rho$ 與 $\vec{J}$**（[▶ 12:38](https://youtu.be/LCnrblr8Mpo?t=758)–[▶ 13:41](https://youtu.be/LCnrblr8Mpo?t=821)）：體電流密度是體電荷密度乘上運動速度 $\dot{\vec{w}}$（位置向量對時間的一次微分）：

$$
\rho\left(\vec{r}, t\right) = q\,\delta^3\left(\vec{r} - \vec{w}\left(t\right)\right),\qquad \vec{J}\left(\vec{r}, t\right) = q\dot{\vec{w}}\left(t\right)\delta^3\left(\vec{r} - \vec{w}\left(t\right)\right)
$$

**Step 2：代入推遲勢**（[▶ 14:59](https://youtu.be/LCnrblr8Mpo?t=899)）：先算純量勢，相對簡單：

$$
\phi\left(\vec{r}, t\right) = \frac{q}{4\pi\epsilon_0}\int\frac{\delta^3\left(\vec{r}' - \vec{w}\left(t_r\right)\right)}{\left|\vec{r} - \vec{r}'\right|}d^3r',\qquad t_r = t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}
$$

**陷阱**（[▶ 15:29](https://youtu.be/LCnrblr8Mpo?t=929)–[▶ 18:37](https://youtu.be/LCnrblr8Mpo?t=1117)）：千萬不要一看到 δ 函數就見獵心喜，讓 $\vec{r}'$ 直接取 $\vec{w}$，得到 $\frac{q}{4\pi\epsilon_0}\frac{1}{\left|\vec{r} - \vec{w}\right|}$——**這個答案是錯的**。（講者也提醒：那是 $\vec{w}$，不叫 omega。）

為什麼？如果 δ 函數果真是 $\delta^3\left(\vec{r}' - \text{常向量}\right)$，積分可以這麼輕鬆愉快地做。但把 $t_r$ 寫開：

$$
\delta^3\left(\vec{r}' - \vec{w}\left(t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}\right)\right)
$$

被減掉的東西在積分過程中**不是常向量**：$\vec{r}'$ 在變，$t_r$ 跟著變，$\vec{w}$ 也跟著變。這個積分怎麼做，以後再說。

【課本補充】Griffiths §10.3.1（p. 451）同樣警告這個「naïve reading」是錯的，原因很微妙；正確結果會多出一個因子（Eq. 10.42 起，見第 149 集）。

---

## 4. 因果律與推遲時間方程

[▶ 18:37](https://youtu.be/LCnrblr8Mpo?t=1117)

**圖**（[▶ 19:41](https://youtu.be/LCnrblr8Mpo?t=1181)–[▶ 20:44](https://youtu.be/LCnrblr8Mpo?t=1244)）：相對實驗室參考系，點電荷沿給定軌跡運動，箭頭是 $t$ 增加的方向。做實驗的人選定時刻 $t$、選定場點 $\vec{r}$，在那裡測輻射電場、輻射磁場。

**因果律**（[▶ 20:44](https://youtu.be/LCnrblr8Mpo?t=1244)–[▶ 21:46](https://youtu.be/LCnrblr8Mpo?t=1306)）：真空中電磁輻射以光速傳遞，有上限、不是無限快。所以在 $\left(\vec{r}, t\right)$ 測到的場，不可能是點電荷在同一時刻 $t$ 發出的（來不及），而是稍早某個時刻發出的。

**δ 函數告訴我們什麼**（[▶ 21:46](https://youtu.be/LCnrblr8Mpo?t=1306)–[▶ 24:24](https://youtu.be/LCnrblr8Mpo?t=1464)）：只有當 $\vec{r}' = \vec{w}\left(t_r\right)$ 時積分才有值——源點必須等於點電荷在推遲時刻的位置，才對這個時空點的場有貢獻。

**Step 1：推遲時間方程**（[▶ 24:24](https://youtu.be/LCnrblr8Mpo?t=1464)–[▶ 25:25](https://youtu.be/LCnrblr8Mpo?t=1525)、[▶ 29:16](https://youtu.be/LCnrblr8Mpo?t=1756)–[▶ 30:19](https://youtu.be/LCnrblr8Mpo?t=1819)）：從 $\vec{w}\left(t_r\right)$ 傳電磁訊息到 $\vec{r}$，距離 $\left|\vec{r} - \vec{w}\left(t_r\right)\right|$，需時「距離除以光速」，所以 $t_r$ 加上它剛好等於 $t$：

$$
t_r = t - \frac{\left|\vec{r} - \vec{w}\left(t_r\right)\right|}{c}\qquad\Longleftrightarrow\qquad \left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)
$$

**Step 2：先解 $t_r$ 再找 $\vec{r}'$**：要找唯一對積分有貢獻的那一點 $\vec{r}'$，關鍵是在給定 $t$、$\vec{r}$ 與函數 $\vec{w}$ 下，從這個方程把 $t_r$ 解出來，再代入 $\vec{r}' = \vec{w}\left(t_r\right)$。

---

## 5. 推遲時間恰有一個解

[▶ 30:49](https://youtu.be/LCnrblr8Mpo?t=1849)

**問題**（[▶ 30:49](https://youtu.be/LCnrblr8Mpo?t=1849)–[▶ 32:53](https://youtu.be/LCnrblr8Mpo?t=1973)）：$t$、$\vec{r}$ 由做實驗的人選定，軌跡給定，$c$ 已知，$t_r$ 是**唯一的未知數**（一個未知待解的實數）。一個方程照道理可以解，但它高度非線性，搞不好是超越方程，不好解。要證明：
1. 必定有解；
2. 不會有兩個乃至更多個解。

兩者合在一起 ⇒ **恰有一個解**。（講者先把難易寫顛倒，「糊裡糊塗」，更正：第 2 件比較簡單，用反證法；第 1 件比較難，不用數學，用虛擬的擴張光球圖解法。）

**關鍵條件**（[▶ 32:53](https://youtu.be/LCnrblr8Mpo?t=1973)–[▶ 33:26](https://youtu.be/LCnrblr8Mpo?t=2006)、[▶ 35:30](https://youtu.be/LCnrblr8Mpo?t=2130)–[▶ 36:02](https://youtu.be/LCnrblr8Mpo?t=2162)）：任意時刻的瞬間速率總是小於光速：

$$
\left|\frac{d\vec{w}}{dt}\right| < c
$$

講者補充：運動軌跡不可以亂給，要符合這個條件。

**證明一：不會有兩個解（反證法）**（[▶ 36:02](https://youtu.be/LCnrblr8Mpo?t=2162)–[▶ 37:35](https://youtu.be/LCnrblr8Mpo?t=2255)）：
- **Step 1**：假設有兩個以上的解，隨便挑兩個 $t_{r1} \neq t_{r2}$，都滿足方程。兩式相減：

$$
c\left(t_{r2} - t_{r1}\right) = \left|\vec{r} - \vec{w}\left(t_{r1}\right)\right| - \left|\vec{r} - \vec{w}\left(t_{r2}\right)\right|
$$

- **Step 2**：三角不等式有兩個：兩邊之和大於第三邊；**兩邊之差小於第三邊**。用第二個：

$$
c\left|t_{r2} - t_{r1}\right| \leq \left|\vec{w}\left(t_{r2}\right) - \vec{w}\left(t_{r1}\right)\right|
$$

- **Step 3**：即 $\frac{\left|\vec{w}\left(t_{r2}\right) - \vec{w}\left(t_{r1}\right)\right|}{\left|t_{r2} - t_{r1}\right|} \geq c$——**平均速度的大小超光速**，不可能，矛盾。所以不會有兩個以上的解。剩下的可能：一個解，或無解。

> 以下**不是逐字稿內容**，是依關鍵條件補的一步：平均速度是瞬間速度的時間平均，$\left|\vec{w}\left(t_{r2}\right) - \vec{w}\left(t_{r1}\right)\right| = \left|\int_{t_{r1}}^{t_{r2}}\dot{\vec{w}}\,dt\right| < c\left|t_{r2} - t_{r1}\right|$，所以瞬間速率處處小於 $c$ 時，平均速度不可能 $\geq c$。

**證明二：不會無解（擴張光球圖解）**（[▶ 39:47](https://youtu.be/LCnrblr8Mpo?t=2387)–[▶ 45:26](https://youtu.be/LCnrblr8Mpo?t=2726)）：
- **前提**：點電荷從古到今一直存在，$\vec{w}\left(t\right)$ 對 $t \in \left(-\infty, \infty\right)$ 都適用。
- **Step 1：光球**：以場點 $\vec{r}$ 為球心、半徑 $c\left(t - t_r\right)$ 的虛擬光球。圖解上，光球表面要和軌跡有**交點**，而且交點的時刻要剛好是 $t_r$，才有解。
- **Step 2：往回推**：因果律不允許 $t_r > t$，所以讓 $t_r$ 從 $t$ 往回推。$t_r = t$ 時光球半徑為零，就在場點上，沒有交點、沒有解（除非點電荷剛好在那裡）。$t_r$ 越往回推，光球半徑越來越大。
- **Step 3：影片倒放**：同時，往回推的過程就像把點電荷的運動錄下來倒放——它沿軌跡往後退，距離 $\left|\vec{r} - \vec{w}\left(t_r\right)\right|$ 也在變。
- **Step 4：一定追得到**：萬一點電荷往後退得比光球擴張還快，就永遠沒有解。但光球半徑以光速擴大，點電荷的速率永遠小於光速，所以**擴張的光球表面一定追得到往後退的粒子**，一定有解。

> 以下**不是逐字稿內容**，是把圖解寫成式子的推論：令 $f\left(t'\right) = c\left(t - t'\right) - \left|\vec{r} - \vec{w}\left(t'\right)\right|$。$f\left(t\right) \leq 0$；且 $\frac{df}{dt'} \leq -c + \left|\dot{\vec{w}}\right| < 0$，往回推時 $f$ 嚴格遞增；若 $\left|\dot{\vec{w}}\right| \leq v_{\max} < c$，則 $f\left(t'\right) \geq \left(c - v_{\max}\right)\left(t - t'\right) - \left|\vec{r} - \vec{w}\left(t\right)\right| \to \infty$。由中間值定理恰有一個零點。

**結論**（[▶ 45:26](https://youtu.be/LCnrblr8Mpo?t=2726)）：一定有解 ＋ 不會有兩個以上的解 ⇒ **恰有一個解**。

**思考問題**（[▶ 45:26](https://youtu.be/LCnrblr8Mpo?t=2726)–[▶ 46:31](https://youtu.be/LCnrblr8Mpo?t=2791)）：假設點電荷不是從古到今始終存在，而是在時刻 $t_0$ 被製造出來、放在某點，然後開始運動（$\vec{w}\left(t\right)$ 只對 $t \geq t_0$ 給定）。選定 $t$、$\vec{r}$ 後，方程有可能無解。什麼情況下會無解？

> 以下**不是逐字稿內容**，是依擴張光球圖解推論的答案：往回推到 $t_r = t_0$ 時，若光球還沒碰到點電荷，即 $\left|\vec{r} - \vec{w}\left(t_0\right)\right| > c\left(t - t_0\right)$，就無解——點電荷誕生時發出的訊號還沒傳到場點，場點「還不知道」有這個電荷。

**下週預告**（[▶ 46:31](https://youtu.be/LCnrblr8Mpo?t=2791)–[▶ 47:02](https://youtu.be/LCnrblr8Mpo?t=2822)）：確定恰有一個解之後，就做那個 δ 函數積分。它需要做變數變換才能做：三維直角座標換到另一組直角座標，變出來的 **Jacobian 因子**在分母。（講者口誤說「上個禮拜」，指下個禮拜。）

【課本補充】Griffiths p. 453 用同樣的想法論證：任一時刻 $t$，軌跡上**至多一點**與 $\vec{r}$「有聯繫」（in communication）——若有兩點，兩者之間的平均速度須為 $c$，而帶電粒子速度不能達到光速。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 磁偶極功率 | $\langle P^M\rangle = \frac{\mu_0m_0^2\omega^4}{12\pi c^3}$ | 同樣 $\propto \omega^4$ |
| 功率比 | $\frac{P^M}{P^E} = \left(\frac{m_0}{p_0c}\right)^2 \sim \left(\frac{\omega b}{c}\right)^2 \ll 1$ | 公平比較：$I_0 = q_0\omega$、線度相當 |
| 磁比電弱 | 沒有磁荷 | 磁效應是電效應的相對論效應 |
| 點電荷 | $\rho = q\delta^3\left(\vec{r} - \vec{w}\right)$，$\vec{J} = \rho\dot{\vec{w}}$ | $\vec{r}$ 保留給場點 |
| δ 陷阱 | $\delta^3\left(\vec{r}' - \vec{w}\left(t_r\right)\right)$ 不能直接取值 | $t_r$ 隨 $\vec{r}'$ 變 |
| 推遲時間 | $\left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)$ | 因果律 |
| 至多一解 | 反證法 | 兩邊之差小於第三邊 ⇒ 平均速度 $\geq c$ |
| 至少一解 | 擴張光球 | 光球以 $c$ 擴張，粒子速率 $< c$ |
| 無解的情形 | 電荷在 $t_0$ 誕生且 $\left|\vec{r} - \vec{w}\left(t_0\right)\right| > c\left(t - t_0\right)$ | 訊號未到（推論） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| δ 函數積分、Jacobian 因子 | 第 149 集：Liénard–Wiechert 勢 |
| 推遲時間 $t_r$ | 第 150–151 集：運動點電荷的電場；第 152 集起的輻射場 |
| 磁偶極功率 | 第 154 集：天線 |

---

## 附：本集一句話總結

> **公平比較下，磁偶極輻射功率只有電偶極的 $\left(\omega b/c\right)^2$——因為沒有磁荷，磁是電的相對論效應；點電荷的推遲勢不能把 δ 函數直接取值，因為 $\vec{w}\left(t_r\right)$ 隨 $\vec{r}'$ 變；推遲時間方程 $\left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)$ 在速率永遠小於光速時恰有一個解：反證法排除兩個解，擴張光球保證有解。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」16-3 錄影逐字稿（whisper large-v3-turbo，47:24）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §11.1.3、§10.3.1 整理。*
