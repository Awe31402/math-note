---
course: 電磁學（三）（中興大學物理系）
episode: 142
lecture: 電磁學（三）14-3 輻射場的表示式與電偶極輻射
date: 2022-01-06（YouTube 上傳日）
video: https://youtu.be/GFX5eFPoWnU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.2.2（pp. 449–451，Jefimenko 方程 Eqs. 10.36、10.38）、§11.1.2（pp. 467–470，Eqs. 11.3–11.15）（PDF pp. 468–470、486–489）
---

# 第 142 集 · 電磁學（三）14-3：輻射場的表示式與電偶極輻射——$\partial/\partial t_r$ 與 $\partial/\partial t$ 為何可互換（學生提問）、$\nabla\times\vec{J}\left(\vec{r}', t_r\right)$ 的連鎖律、$\vec{E}$、$\vec{B}$ 的完整積分式（Jefimenko 方程）、量綱分析抓出漏掉的平方、物理量規範不變、新現象：時變源給出 $1/\mathscr{R}$ 項（輻射場）、驗證推遲勢滿足 Lorenz 條件（習題）、電偶極輻射的設定與 $\vec{J}$ 的構造 [▶ 影片](https://youtu.be/GFX5eFPoWnU)

← 上一集：[141（電磁勢的推遲解）](141-retarded-potentials.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[143（電偶極輻射）](143-electric-dipole-radiation.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 142 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:18，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.2、§11.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`07:11` 句尾至 `11:12`（「結束了／我選了一點點／等一下 烤烤 撤得 烤烤 … 기억 烤烤 空 烤」）、`20:35` 句尾至 `22:24`（「请不吝点赏支持…」）、`36:24` 句尾至 `39:13`、`41:21` 句尾至 `42:38`。這些時段講者在寫板書，沒有內容可還原；$\vec{E}$、$\vec{B}$ 的完整式子字幕沒有念出，第 3 節依前後文與 Griffiths Eqs. 10.36、10.38 補出並標明。其餘：「推導」→ 推到／推倒／吹到；「旋度」→ 旋渡；「向量勢」→ 向量式；「純量勢」→ 纯量式；「$t$」→ 7；「$t_r$」→ TR／7R／T2／T retarded；「偏微分」→ 偏维分／偏尾分／篇围／片维／片尾；「電磁學（一）」→ 电词学一；「場點」→ 长点；「源點」→ 圆点／远点；「座標系」→ 做标系；「連鎖律」→ 连锁率；「不再畫上」→ 不在画上（推定）；「對 $t$ 的」→ 对积的；「電場」→ 电厂；「死長」同前；「顛倒」→ 编导；「密度」→ 密柱；「選取」→ 选举／全是；「規範不變性」→ 规范不变形；「Lorentz 協變性」→ 罗伦兹血变形；「見分曉」→ 见分享；「依然」→ 毅然；「Biot–Savart 定律」→ Bilsava定律／BioSava定律；「草寫的 $\mathscr{R}$」→ 曹写的R；「一然」→ 「亦然」；「求」→ 又好求（推定「又要求」）；「量綱」→ 量刚；「源」→ 圆／元；「時變」→ 十变／识变／十遍；「項」→ 像／上；「反比」→ 程反比；「Lorenz 規範」→ 罗伦子规范／俄罗伦兹规范／罗伦茨规范；「表達式」→ 表达师；「習題」→ 习体；「電偶極」→ 电偶级／电偶值；「簡諧振盪」→ 剪辑震荡；「角頻率」→ 脚频率；「$\phi$」→ C／F／Fee／P；「$\epsilon_0$」→ Y0；「$s/2$」→ 1分之1s（推定）；「Rho」→ Role／Raw；「點電荷」→ 点点和；「負號」→ 符号；「微分」→ 尾分；「divergence $\vec{J}$」→ divergent z。另：`24:58` 字幕出現一位學生的名字，依規定不寫入筆記，以「學生」代之。

> 接續第 141 集的推遲勢，算出物理場。先回答學生下課的提問：$t_r = t - \mathscr{R}/c$ 中 $\mathscr{R}$ 與 $t$ 無關，所以 $\partial/\partial t_r = \partial/\partial t$，可互換。$\nabla\times\vec{J}\left(\vec{r}', t_r\right)$ 只示範 $z$ 分量：$\vec{r}$ 只藏在 $t_r$ 裡，用連鎖律得 $\nabla\times\vec{J} = -\frac{1}{c}\hat{\mathscr{R}}\times\dot{\vec{J}}$。於是 $\vec{E}$、$\vec{B}$ 的完整積分式（即 Jefimenko 方程）出來了。講者在新的黑板上用**量綱分析**發現上一塊黑板 $\nabla\rho$ 那項漏了一個平方，當場更正（「這次學生沒有抓包，沒關係」）。兩件事提醒：$\rho$、$\vec{J}$ 都是 $\vec{r}'$ 與 $t_r$ 的函數，$t_r$ 在積分中**不是常數**；$\vec{E}$、$\vec{B}$ 是物理量、規範不變，**不要問它們在什麼規範中**——跟規範有關的只是中間計算過程。**新現象**：靜電場、靜磁場（Coulomb、Biot–Savart）只有距離平方分之一；現在多了三項距離一次方分之一的項，而且都乘上 $\partial_t\rho$ 或 $\partial_t\vec{J}$——**時變源才產生 $1/\mathscr{R}$ 的輻射場**，平方分之一的項對輻射沒有貢獻，計算時可一路省略。兩個計算量較大的口頭習題：驗證推遲勢滿足 Lorenz 條件，以及 $\square\phi = -\rho/\epsilon_0$、$\square\vec{A} = -\mu_0\vec{J}$。最後設定**電偶極輻射**：$z = \pm s/2$ 放 $\pm q\left(t\right)$，$q = q_0\cos\omega t$，$\vec{p} = p_0\cos\omega t\,\vec{e}_z$；寫出 $\rho$，由電荷局域守恆推 $\vec{J}$ 只有 $z$ 分量、只在兩電荷之間——下週把它湊出來。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 學生提問：∂/∂tᵣ 與 ∂/∂t](#1-學生提問ttᵣ-與-t)
- [2. ∇×J 的連鎖律](#2-j-的連鎖律)
- [3. E、B 的完整表達式；量綱抓錯](#3-eb-的完整表達式量綱抓錯)
- [4. 兩個提醒：tᵣ 不是常數、物理量規範不變](#4-兩個提醒tᵣ-不是常數物理量規範不變)
- [5. 新現象：時變源給出 1/𝓡 的輻射場](#5-新現象時變源給出-1𝓡-的輻射場)
- [6. 兩個口頭習題](#6-兩個口頭習題)
- [7. 電偶極輻射的設定](#7-電偶極輻射的設定)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 學生提問 | [▶ 00:00](https://youtu.be/GFX5eFPoWnU?t=0) | §10.2.2（p. 449） |
| $\nabla\times\vec{J}$ | [▶ 02:05](https://youtu.be/GFX5eFPoWnU?t=125) | Eq. 10.37 前後 |
| $\vec{E}$、$\vec{B}$ 完整式 | [▶ 11:42](https://youtu.be/GFX5eFPoWnU?t=702) | Eqs. 10.36、10.38（pp. 450–451） |
| 新現象 | [▶ 18:29](https://youtu.be/GFX5eFPoWnU?t=1109) | §10.2.2 末段 |
| 電偶極設定 | [▶ 39:43](https://youtu.be/GFX5eFPoWnU?t=2383) | §11.1.2（pp. 467–470） |

---

## 1. 學生提問：∂/∂tᵣ 與 ∂/∂t

[▶ 00:00](https://youtu.be/GFX5eFPoWnU?t=0)

接著要推 $\nabla\times\vec{A}$（算完直接就是磁場）。但下課時有學生來問問題，所以黑板最右邊那塊還沒擦——那是推純量勢梯度的部分（[▶ 00:00](https://youtu.be/GFX5eFPoWnU?t=0)）。

【Q&A】（[▶ 00:32](https://youtu.be/GFX5eFPoWnU?t=32)–[▶ 02:05](https://youtu.be/GFX5eFPoWnU?t=125)）**問**：前面寫的是 $\frac{\partial\rho}{\partial t_r}$，為什麼到後面就變成 $\frac{\partial\rho}{\partial t}$？
**答**：推遲時間

$$
t_r = t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}
$$

對 $t$ 或 $t_r$ 偏微分時，$\left|\vec{r} - \vec{r}'\right|/c$ 保持恆定不動，所以 $dt_r = dt$，兩者相等：

$$
\frac{\partial\rho}{\partial t_r} = \frac{\partial\rho}{\partial t}
$$

從那裡開始就把下標拿掉；要擺回去當然也可以。

---

## 2. ∇×J 的連鎖律

[▶ 02:05](https://youtu.be/GFX5eFPoWnU?t=125)

**Step 1：分成兩項**（[▶ 02:05](https://youtu.be/GFX5eFPoWnU?t=125)–[▶ 03:06](https://youtu.be/GFX5eFPoWnU?t=186)）：$\partial_t\vec{A}$ 很簡單（同樣玩 $\partial_t$ 與 $\partial_{t_r}$ 互換）。$\nabla\times\vec{A}$ 的被積函數是 $\vec{J}/\mathscr{R}$，用電磁學（一）數學工具的乘積公式分成兩項：

$$
\nabla\times\frac{\vec{J}}{\mathscr{R}} = \frac{1}{\mathscr{R}}\nabla\times\vec{J} - \vec{J}\times\nabla\frac{1}{\mathscr{R}}
$$

$\nabla\frac{1}{\mathscr{R}} = -\frac{\hat{\mathscr{R}}}{\mathscr{R}^2}$ 在靜電學算過；麻煩的是 $\nabla\times\vec{J}$。

**Step 2：只示範 $z$ 分量**（[▶ 03:06](https://youtu.be/GFX5eFPoWnU?t=186)–[▶ 04:37](https://youtu.be/GFX5eFPoWnU?t=277)）：會處理 $z$ 分量，就懂 $x$、$y$ 分量。

$$
\left(\nabla\times\vec{J}\right)_z = \frac{\partial J_y}{\partial x} - \frac{\partial J_x}{\partial y}
$$

不要犯糊塗：這裡是對**場點** $\vec{r}$ 的 $x$、$y$ 偏微分，不是對**源點** $\vec{r}'$。$\vec{J}\left(\vec{r}', t_r\right)$ 裡哪來的 $x$、$y$？只藏在 $t_r$ 裡。

**Step 3：連鎖律**（[▶ 04:37](https://youtu.be/GFX5eFPoWnU?t=277)–[▶ 06:11](https://youtu.be/GFX5eFPoWnU?t=371)）：和上節課對純量場取梯度的玩法一樣：

$$
\frac{\partial J_y}{\partial x} = \frac{\partial J_y}{\partial t_r}\frac{\partial t_r}{\partial x},\qquad
\frac{\partial t_r}{\partial x} = -\frac{1}{c}\frac{x - x'}{\mathscr{R}}
$$

**Step 4：合併**（[▶ 06:11](https://youtu.be/GFX5eFPoWnU?t=371)–[▶ 07:11](https://youtu.be/GFX5eFPoWnU?t=431)）：兩項共同因子 $-\frac{1}{c\mathscr{R}}$ 拿出去：

$$
\left(\nabla\times\vec{J}\right)_z = -\frac{1}{c\mathscr{R}}\left[\left(x - x'\right)\dot{J}_y - \left(y - y'\right)\dot{J}_x\right] = -\frac{1}{c\mathscr{R}}\left(\vec{\mathscr{R}}\times\dot{\vec{J}}\right)_z
$$

仔細看，括號就是 $\vec{\mathscr{R}}\times\dot{\vec{J}}$ 的 $z$ 分量；$x$、$y$ 分量一樣處理：

$$
\nabla\times\vec{J} = -\frac{1}{c}\hat{\mathscr{R}}\times\frac{\partial\vec{J}}{\partial t}
$$

---

## 3. E、B 的完整表達式；量綱抓錯

[▶ 11:42](https://youtu.be/GFX5eFPoWnU?t=702)

先算純量勢的梯度、向量勢對 $t$ 的一次偏微，再算向量勢的旋度，物理量 $\vec{E}$、$\vec{B}$ 的表達式就出來了；整理時用到 $c^2 = \frac{1}{\epsilon_0\mu_0}$。$\vec{B}$ 兩項合併時負號都不見了，是因為把外積順序顛倒過來消掉了負號（[▶ 11:42](https://youtu.be/GFX5eFPoWnU?t=702)–[▶ 12:43](https://youtu.be/GFX5eFPoWnU?t=763)）。

> 以下**不是逐字稿內容**：完整式子字幕沒有念出，這裡依前面的推導與 Griffiths Eqs. 10.36、10.38 寫出（已採用講者更正後的版本；被積函數中的 $\rho$、$\vec{J}$ 都在 $\left(\vec{r}', t_r\right)$ 取值）：
> $$\vec{E}\left(\vec{r}, t\right) = \frac{1}{4\pi\epsilon_0}\int\left[\frac{\rho}{\mathscr{R}^2}\hat{\mathscr{R}} + \frac{\dot{\rho}}{c\mathscr{R}}\hat{\mathscr{R}} - \frac{\dot{\vec{J}}}{c^2\mathscr{R}}\right]d\tau'$$
> $$\vec{B}\left(\vec{r}, t\right) = \frac{\mu_0}{4\pi}\int\left[\frac{\vec{J}}{\mathscr{R}^2} + \frac{\dot{\vec{J}}}{c\mathscr{R}}\right]\times\hat{\mathscr{R}}\,d\tau'$$

**量綱抓錯**（[▶ 20:05](https://youtu.be/GFX5eFPoWnU?t=1205)、[▶ 21:26](https://youtu.be/GFX5eFPoWnU?t=1286)–[▶ 25:29](https://youtu.be/GFX5eFPoWnU?t=1529)）：講者看自己寫的式子時「注意到量綱不對，所以有錯誤」——很可能上一塊黑板（已擦掉）就漏了一個平方。複習：

$$
\nabla\left[\rho\left(\vec{r}', t_r\right)\right] = \frac{\partial\rho}{\partial t_r}\nabla t_r = -\frac{1}{c}\dot{\rho}\,\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|} = -\frac{1}{c}\dot{\rho}\,\hat{\mathscr{R}}
$$

（$x$ 分量是 $\frac{x - x'}{\left|\vec{r} - \vec{r}'\right|}$，$y$、$z$ 亦然。）這一部分還要乘上原來的因子 $\frac{1}{\left|\vec{r} - \vec{r}'\right|}$；講者板書用相對位置向量 $\vec{\mathscr{R}} = \vec{r} - \vec{r}'$ 寫，於是這一項是 $\frac{\dot{\rho}}{c}\frac{\vec{\mathscr{R}}}{\mathscr{R}^2}$，**分母有平方**——上一塊黑板一不小心忽略了。講者請一位學生到右邊幫忙改：電場那一項分母要有平方，而且還有一個漏掉的 $\frac{1}{c}$。「不好意思，上個黑板應該就已經犯錯了，我自己沒發現，馬上更正……這次學生沒有抓包，沒關係。」

【口頭】推導過程數學式子複雜時，可以先用**量綱分析**看有沒有犯錯：一看這裡分母是一次方、那裡是平方，量綱不對，就知道犯錯了。

> 以下**不是逐字稿內容**，是依上式推論的說明：$rac{\dot{ho}}{c}$ 的量綱是「電荷密度 ÷ 長度」，比 $ho$ 多一個 $rac{1}{	ext{長度}}$；所以 $rac{\dot{ho}}{c}rac{ec{\mathscr{R}}}{\mathscr{R}^2}$ 才和 $horac{ec{\mathscr{R}}}{\mathscr{R}^3}$ 同量綱。若漏寫平方成 $rac{\dot{ho}}{c}rac{ec{\mathscr{R}}}{\mathscr{R}}$，就差一個長度。

---

## 4. 兩個提醒：tᵣ 不是常數、物理量規範不變

[▶ 12:43](https://youtu.be/GFX5eFPoWnU?t=763)

**第一：$t_r$ 在積分中不是常數**（[▶ 12:43](https://youtu.be/GFX5eFPoWnU?t=763)–[▶ 15:25](https://youtu.be/GFX5eFPoWnU?t=925)）：為了避免式子寫得死長，括號沒寫；但 $\rho$、$\vec{J}$ 都是 $\vec{r}'$ 與 $t_r$ 的函數，$t_r = t - \frac{1}{c}\left|\vec{r} - \vec{r}'\right|$。積分中源點 $\vec{r}'$ 被積分掉，數值與方向變來變去，所以 $t_r$ 本身並非常數——「非常令人頭痛，但也是非常應該的事情」。$\partial_t$ 可換成 $\partial_{t_r}$。

**第二：不要問物理量在什麼規範中**（[▶ 15:25](https://youtu.be/GFX5eFPoWnU?t=925)–[▶ 18:29](https://youtu.be/GFX5eFPoWnU?t=1109)）：$\vec{E}$、$\vec{B}$ 是物理量，有規範不變性：管你計算過程選 Lorenz、Coulomb 還是其他亂七八糟的規範，最後物理量的正確答案只有一個。表達式裡 $\vec{E}$、$\vec{B}$、$\rho$、$\vec{J}$ 通通是物理量，物理量之間的關係怎麼可能跟規範選取有關？跟規範有關的是**中間的計算過程**。

【口頭】為什麼選 Lorenz 規範？在那裡做計算數學相對最簡單——「不要抱怨說數學那麼複雜，這已經是最簡單的了，我選的是最好的規範。不相信，下學期特殊相對論課見分曉。」一方面最有物理意義，另一方面輔助量的運動方程形式最簡單、表面上具有 Lorentz 協變性。

---

## 5. 新現象：時變源給出 1/𝓡 的輻射場

[▶ 18:29](https://youtu.be/GFX5eFPoWnU?t=1109)

**對照靜場**（[▶ 18:29](https://youtu.be/GFX5eFPoWnU?t=1109)–[▶ 20:05](https://youtu.be/GFX5eFPoWnU?t=1205)）：靜電場可寫成 $\rho$ 除以相對距離平方的積分；靜磁場是 Biot–Savart 定律，$\vec{J}$ 與外積。相對距離是場點減源點的相對位置向量 $\vec{\mathscr{R}} = \vec{r} - \vec{r}'$ 取絕對值——講者會繼續用草寫的 $\mathscr{R}$，「非常好的符號，可以幫助我們釐清觀念」。靜場的積分式裡都是**相對距離平方分之一**。

**新現象**（[▶ 25:29](https://youtu.be/GFX5eFPoWnU?t=1529)–[▶ 27:32](https://youtu.be/GFX5eFPoWnU?t=1652)）：逐項看
- $\frac{\rho\,\vec{\mathscr{R}}}{\mathscr{R}^3}$：三次方與一次方消掉，平方分之一，正常；$\vec{B}$ 中 $\vec{J}\times\vec{\mathscr{R}}/\mathscr{R}^3$ 也正常。
- **打勾的新現象**：$\vec{E}$ 中 $\dot{\rho}$ 那項與 $\dot{\vec{J}}$ 那項、$\vec{B}$ 中 $\dot{\vec{J}}$ 那項，都是距離**一次方**分之一。

**差別在哪**（[▶ 27:32](https://youtu.be/GFX5eFPoWnU?t=1652)–[▶ 29:37](https://youtu.be/GFX5eFPoWnU?t=1777)）：凡是打勾、距離一次方分之一的項，**通通乘上對 $t$ 的偏微**；平方分之一的項沒有，就是乘 $\rho$ 或 $\vec{J}$ 本身。產生電磁場的源是 $\rho$、$\vec{J}$：
- 源沒有時變 ⇒ $\partial_t\rho = \partial_t\vec{J} = 0$，三個打勾項不見了，回到靜場、Biot–Savart 定律。
- 源有時變 ⇒ 打勾項不為零，新現象出現。

所以**跟時變源有關的項是距離分之一，跟源本身有關的項是距離平方分之一**。後見之明：電磁輻射來自輻射電場與輻射磁場，一定是時變源產生的，而且**輻射場的特色是與距離一次方成反比**；與距離平方成反比的項對電磁輻射沒有貢獻。

**計算策略**（[▶ 29:37](https://youtu.be/GFX5eFPoWnU?t=1777)–[▶ 34:18](https://youtu.be/GFX5eFPoWnU?t=2058)）：這兩個表達式看起來都蛮複雜，直接從它們著手「頭絕對會昏掉」。所以引入中介：純量勢、向量勢是輔助量，可以規範變換——這反而是好處：選一個優越的規範，讓它們的運動方程形式最簡單。計算時把這個現象記在腦海裡：凡是預期會給出距離平方分之一的項，就知道絕對不是輻射場，**一路省略掉**以簡化計算。

> 以下**不是逐字稿內容**，是推論的補充：遠處通過半徑 $r$ 球面的功率 $\propto\left|\vec{S}\right|r^2 \propto \left|\vec{E}\right|\left|\vec{B}\right|r^2$；只有 $1/r$ 的場能使它在 $r \to \infty$ 時不趨於零，所以只有 $1/\mathscr{R}$ 項能把能量帶到無窮遠（Griffiths §11.1.1 的輻射定義，Eq. 11.2）。

【課本補充】Griffiths §10.2.2（pp. 449–451）稱這兩式為 **Jefimenko 方程**（Eqs. 10.36、10.38），並指出它們在實務上用處不大——通常算推遲勢再微分比較容易；靜態時化為 Coulomb 定律與 Biot–Savart 定律。

---

## 6. 兩個口頭習題

[▶ 34:18](https://youtu.be/GFX5eFPoWnU?t=2058)

上節課（第 141 集）得到的 $\phi$、$\vec{A}$ 是**Lorenz 規範**中的表達式——輔助量有規範選取問題，寫它們時要養成好習慣，在最下面附上 Lorenz 條件式提醒自己（[▶ 34:18](https://youtu.be/GFX5eFPoWnU?t=2058)–[▶ 35:20](https://youtu.be/GFX5eFPoWnU?t=2120)）。

$$
\phi\left(\vec{r}, t\right) = \frac{1}{4\pi\epsilon_0}\int\frac{\rho\left(\vec{r}', t_r\right)}{\mathscr{R}}d\tau',\qquad
\vec{A}\left(\vec{r}, t\right) = \frac{\mu_0}{4\pi}\int\frac{\vec{J}\left(\vec{r}', t_r\right)}{\mathscr{R}}d\tau'\qquad\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = 0\right)
$$

兩個計算量比較大的習題（時間關係沒在黑板示範）（[▶ 35:20](https://youtu.be/GFX5eFPoWnU?t=2120)–[▶ 36:24](https://youtu.be/GFX5eFPoWnU?t=2184)）：
1. 驗算上面的 $\phi$、$\vec{A}$ 確實對任意 $\vec{r}$、$t$ 滿足 Lorenz 條件 $\nabla\cdot\vec{A} + \frac{1}{c^2}\partial_t\phi = 0$。
2. 驗算 $\square\phi = -\rho/\epsilon_0$、$\square\vec{A} = -\mu_0\vec{J}$。

【課本補充】Griffiths Prob. 10.10（§10.2.1）要求確認推遲勢滿足 Lorenz 規範條件；Eq. 10.26 之後課本說明推遲勢滿足非齊次波動方程（含 $\nabla^2\left(1/\mathscr{R}\right) = -4\pi\delta^3$ 的推導）。

---

## 7. 電偶極輻射的設定

[▶ 39:43](https://youtu.be/GFX5eFPoWnU?t=2383)

**設定**（[▶ 39:43](https://youtu.be/GFX5eFPoWnU?t=2383)–[▶ 41:54](https://youtu.be/GFX5eFPoWnU?t=2514)）：一個小小的電偶極：$z$ 軸上距原點 $\frac{s}{2}$ 的兩點各放一個時變點電荷：

$$
z = +\frac{s}{2}:\ q\left(t\right) = q_0\cos\omega t,\qquad z = -\frac{s}{2}:\ -q\left(t\right)
$$

$\omega$ 是單頻的角頻率。電偶極矩：強度 $q\left(t\right)$ 乘以從 $-q$ 到 $+q$ 的距離 $s$、方向 $\vec{e}_z$；定義 $p_0 \equiv q_0s$：

$$
\vec{p}\left(t\right) = p_0\cos\omega t\,\vec{e}_z
$$

以 $\omega$ 做單頻簡諧振盪——典型的電偶極輻射問題。

**Step 1：$\rho$**（[▶ 43:08](https://youtu.be/GFX5eFPoWnU?t=2588)–[▶ 45:15](https://youtu.be/GFX5eFPoWnU?t=2715)）：在 Lorenz 規範中用推遲勢。只有兩個點電荷：

$$
\rho\left(\vec{r}, t\right) = q\left(t\right)\left[\delta^3\left(\vec{r} - \frac{s}{2}\vec{e}_z\right) - \delta^3\left(\vec{r} + \frac{s}{2}\vec{e}_z\right)\right]
= q\left(t\right)\delta\left(x\right)\delta\left(y\right)\left[\delta\left(z - \frac{s}{2}\right) - \delta\left(z + \frac{s}{2}\right)\right]
$$

**Step 2：$\vec{J}$ 的直觀**（[▶ 45:15](https://youtu.be/GFX5eFPoWnU?t=2715)–[▶ 46:47](https://youtu.be/GFX5eFPoWnU?t=2807)）：兩個點電荷都在時變、正負號時時刻刻相反，顯然有電流在 $z = -\frac{s}{2}$ 與 $z = +\frac{s}{2}$ 之間流動。所以 $\vec{J}$ 只有 $z$ 分量：$\vec{J} = J_z\vec{e}_z$。

**Step 3：電荷局域守恆**（[▶ 46:47](https://youtu.be/GFX5eFPoWnU?t=2807)–[▶ 49:58](https://youtu.be/GFX5eFPoWnU?t=2998)）：不管 $\vec{J}$ 長什麼樣，連續方程對任意時空點都要滿足：

$$
\frac{\partial\rho}{\partial t} + \nabla\cdot\vec{J} = 0,\qquad
\frac{\partial\rho}{\partial t} = \dot{q}\left(t\right)\delta\left(x\right)\delta\left(y\right)\left[\delta\left(z - \frac{s}{2}\right) - \delta\left(z + \frac{s}{2}\right)\right]
$$

（$\dot{q}$ 用很多課本的符號：上面一點表示對 $t$ 微分。）$\nabla\cdot\vec{J} = \partial_zJ_z$。所以 $J_z$ 應含共同因子 $\dot{q}\left(t\right)\delta\left(x\right)\delta\left(y\right)$，而 $z$ 的部分對 $z$ 偏微後要和兩個一維 delta 函數之差湊成相等、差一個負號；它應該在 $-\frac{s}{2} < z < \frac{s}{2}$ 之間是某個東西，其他 $z$ 為零。

**下週**（[▶ 49:58](https://youtu.be/GFX5eFPoWnU?t=2998)–[▶ 50:58](https://youtu.be/GFX5eFPoWnU?t=3058)）：把那一塊湊出來，$\vec{J}$ 就出來了；$\rho$、$\vec{J}$ 代進 Lorenz 規範的推遲勢得 $\phi$、$\vec{A}$，再代入 $\vec{E}$、$\vec{B}$ 的表達式，得到電偶極輻射的輻射電場與輻射磁場。

> 以下**不是逐字稿內容**，是依連續方程推論的答案（講者留到下週）：
> $$J_z = \dot{q}\left(t\right)\delta\left(x\right)\delta\left(y\right)\left[\Theta\left(z + \frac{s}{2}\right) - \Theta\left(z - \frac{s}{2}\right)\right]$$
> $\Theta$ 是步階函數，$\partial_z\left[\cdots\right] = \delta\left(z + \frac{s}{2}\right) - \delta\left(z - \frac{s}{2}\right)$，正好使 $\partial_zJ_z = -\partial_t\rho$。這就是 Griffiths 用細導線連接兩電荷、電流 $I\left(t\right) = \dot{q} = -q_0\omega\sin\omega t$ 的模型（Eq. 11.15）。

【課本補充】Griffiths §11.1.2（pp. 467–470）：同樣的設定（Eqs. 11.3–11.4，兩金屬球以細導線相連，間距 $d$），並依序用三個近似 $d \ll r$、$d \ll c/\omega$（即 $d \ll \lambda$）、$r \gg c/\omega$（輻射區）算出推遲勢 Eqs. 11.12–11.17 與輻射場 Eqs. 11.18–11.19。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 推遲時間 | $t_r = t - \mathscr{R}/c$ | $\partial_{t_r} = \partial_t$（$\mathscr{R}$ 與 $t$ 無關） |
| 對場點的梯度 | $\nabla t_r = -\frac{1}{c}\hat{\mathscr{R}}$ | 對 $\vec{r}$ 不對 $\vec{r}'$ |
| $\nabla\rho$ | $-\frac{1}{c}\dot{\rho}\,\hat{\mathscr{R}}$ | 連鎖律 |
| $\nabla\times\vec{J}$ | $-\frac{1}{c}\hat{\mathscr{R}}\times\dot{\vec{J}}$ | 只示範 $z$ 分量 |
| $\vec{E}$ | $\frac{1}{4\pi\epsilon_0}\int\left[\frac{\rho\hat{\mathscr{R}}}{\mathscr{R}^2} + \frac{\dot{\rho}\hat{\mathscr{R}}}{c\mathscr{R}} - \frac{\dot{\vec{J}}}{c^2\mathscr{R}}\right]d\tau'$ | 量綱分析抓出漏掉的平方 |
| $\vec{B}$ | $\frac{\mu_0}{4\pi}\int\left[\frac{\vec{J}}{\mathscr{R}^2} + \frac{\dot{\vec{J}}}{c\mathscr{R}}\right]\times\hat{\mathscr{R}}\,d\tau'$ | 外積順序顛倒消負號 |
| 規範 | $\vec{E}$、$\vec{B}$ 規範不變 | 只有中間過程與規範有關 |
| 新現象 | 時變源 ⇒ $1/\mathscr{R}$ 項 | 靜源只有 $1/\mathscr{R}^2$ |
| 計算策略 | 省略 $1/\mathscr{R}^2$ 項 | 對輻射無貢獻 |
| 電偶極 | $\vec{p} = q_0s\cos\omega t\,\vec{e}_z$ | $\rho$ 兩個 delta 函數 |
| $\vec{J}$ | $J_z\vec{e}_z$，只在 $\left|z\right| < s/2$ | 連續方程 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 電偶極的 $\vec{J}$、推遲勢、輻射場 | 第 143 集（電偶極輻射） |
| 省略 $1/\mathscr{R}^2$ 項的策略 | 電偶極、磁偶極輻射各集 |
| Lorenz 規範的 Lorentz 協變性 | 下學期特殊相對論 |

---

## 附：本集一句話總結

> **由推遲勢算出的 $\vec{E}$、$\vec{B}$（Jefimenko 方程）是規範不變的物理量，其中與 $\partial_t\rho$、$\partial_t\vec{J}$ 相乘的項與距離一次方成反比——只有時變源產生這種輻射場，與距離平方成反比的項對輻射沒有貢獻、計算時可省略；電偶極輻射以 $z = \pm s/2$ 的 $\pm q_0\cos\omega t$ 為源，$\rho$ 是兩個 delta 函數，由電荷局域守恆得 $\vec{J}$ 只有 $z$ 分量、只在兩電荷之間流動。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」14-3 錄影逐字稿（whisper large-v3-turbo，51:18）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §10.2、§11.1 整理。*
