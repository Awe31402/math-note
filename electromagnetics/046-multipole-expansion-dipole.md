---
course: 電磁學（一）（中興大學物理系）
episode: 46
lecture: 電磁學（一）16-1 靜電勢的多極展開及電偶極
date: 2020-12-29（YouTube 上傳日）
video: https://youtu.be/jtTxtjdRWxs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4.1–3.4.2（pp. 151–156，Eqs. 3.91–3.101）、§3.3.2 Example 3.9（pp. 147–149）（PDF pp. 170–175, 166–168）
---

# 第 46 集 · 電磁學（一）16-1：靜電位的多極展開及電偶極——三個修正、遠處的泰勒展開、電單極項與電偶極項 [▶ 影片](https://youtu.be/jtTxtjdRWxs)

← 上一集：[045（函數與向量）](045-functions-and-vectors.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[047（電四極）](047-electric-quadrupole.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 46 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（56:27，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「多極展開」→ 多題展開／多集展開、「正圓絕緣球體」→ 正缘绝缘求体、「球殼」→ 求可／球壳、「絕緣」→ 绝圆、「處處無電荷」→ 处处五电荷、「Poisson 方程」→ Posso方程／普松方程／posson function、「Laplace 方程」→ 拉普拉斯方程／plus function、「絕緣介質」→ 绝缘戒指、「極化」→ 激化、「不叫做感應」→ 不照做感应、「例題七」→ 立体器、「合寫」→ 和写、「被派上場」→ 被太上场、「貝爾格勒紅星隊」→ 贝尔格兰红星队、「一記」→ 一技、「球勁」→ 球尽、「正選守門員」→ 郑选守门员、「$A_1$」→ 法 is 大A1、「$\vec{E}$ 內」→ 1内、「靜電荷」→ 静电／静电和／静电核、「開集合」→ 开极核／开集／开级、「閉集」→ B级、「邊界」→ 编写、「電磁學一」→ 电次学一、「點集」→ 点集、「場點」→ 长点、「源點」→ 远点／圆点／原点、「源」→ 圆（「被朱元璋改成這個圓」為老師玩笑）、「級數」→ 极数、「$\left(1 + x\right)^{-1/2}$」→ 1加x方块次方、「數量級」→ 数量值、「泰勒」→ 太乐／TELOR、「括號」→ 花瓜号、「$\theta$、$\phi$」→ θ-θ、C角度、「習題」→ 洗涤、「$\left|\vec{r} - \vec{r}\,'\right|^{-1}$」→ 加坡的（「這個傢伙的」）、「$4\pi\epsilon_0$」→ 次πY0／4πY0、「冪次」→ 密次、「依序」→ 一序、「小心」→ 小七、「項」→ 向／像／象、「近似」→ 计词／进次、「電單極」→ 电单级、「電偶極」→ 电偶级／电钮机／电邮级／电偶机、「電四極、電八極」→ 电四级、电八级、「無窮多」→ 无重多、「靜電位」→ 静电式／静电是／静电池、「$\Omega$ 內」→ 我们一港内、「代數和」→ 代数核／代数荷、「取到」→ 遲到、「領先項」→ 领弦上／領銜項、「$V_{\text{dip}}$」→ VDIP、「原始定義」→ 原始、「源點向量本身」→ 原点向量更深、「常向量」→ 长相量／长向量、「後見之明」→ 后见之名、「表達式」→ 表达诗、「數學分析」→ 复学分析、「找的」→ 照的、「階」→ 间、「數學化」→ 复识化、「成反比」→ 程正比／三次方程反比／平方乘反比。`19:55–23:25`、`34:50–36:17`、`43:26–44:26`、`49:16–49:46` 為板書空檔的 whisper 靜音幻覺字幕（日文「以上で終わります」、「中文字幕志願者」等），正文略過。

> 電磁學（一）最後一週三堂課要講**靜電位的多極展開**。開講前先做**三個修正**：例題七的「絕緣球體」應為「**絕緣球殼**」（否則球內介質被極化，滿足 Poisson 方程）；第 045 集特例的 $A_1$ 把 $R^{\ell - 1}$ 寫成 $R^{\ell + 1}$；七個例題的 $\Omega$ 都應該是**開集**，不包含帶電的邊界。正文：有限區域內的電荷分佈 $\rho$，在**遠處**（$r \gg l$）的電位，以小參數 $r'/r$ 做泰勒展開，得到形式非常整齊的級數——$1/r$、$1/r^2$、$1/r^3$、……分別是**電單極、電偶極、電四極、電八極**項。展開有兩個用處：依精確度要求截斷做近似；以及告訴我們**任何一坨電荷都含有單極、偶極、四極……的成分**，並給出怎麼找。電單極項等價於位在原點的點電荷 $Q = \int\rho$；電偶極項等價於位在原點的理想電偶極 $\vec{p} = \int\vec{r}\,'\rho\,d^3 r'$。最後用「走近一點才看得清楚」直觀說明多極展開的意義。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 三個修正](#1-三個修正)
  - [1.1 例題七：絕緣球體改成絕緣球殼](#11-例題七絕緣球體改成絕緣球殼)
  - [1.2 例題七特例：R 的次方寫錯](#12-例題七特例r-的次方寫錯)
  - [1.3 七個例題的 Ω 應該是開集](#13-七個例題的-ω-應該是開集)
- [2. 問題：遠處的電位近似](#2-問題遠處的電位近似)
- [3. 泰勒展開](#3-泰勒展開)
  - [3.1 小參數 r'/r](#31-小參數-rr)
  - [3.2 展開與整理](#32-展開與整理)
- [4. 多極展開的兩個用處](#4-多極展開的兩個用處)
- [5. 電單極項](#5-電單極項)
- [6. 電偶極項](#6-電偶極項)
- [7. 直觀：走近一點才看得清楚](#7-直觀走近一點才看得清楚)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 三個修正 | [▶ 00:00](https://youtu.be/jtTxtjdRWxs?t=0) | Ex. 3.9（pp. 147–149） |
| 問題設定：遠處的近似 | [▶ 08:53](https://youtu.be/jtTxtjdRWxs?t=533) | §3.4.1 Eq. (3.91)（p. 152） |
| 泰勒展開 | [▶ 13:32](https://youtu.be/jtTxtjdRWxs?t=812) | Eqs. (3.92)–(3.96)（pp. 152–153） |
| 兩個用處；各極項 | [▶ 27:32](https://youtu.be/jtTxtjdRWxs?t=1652) | p. 154 |
| 電單極項 | [▶ 36:47](https://youtu.be/jtTxtjdRWxs?t=2207) | §3.4.2 Eq. (3.97)（p. 154） |
| 電偶極項 | [▶ 44:56](https://youtu.be/jtTxtjdRWxs?t=2696) | Eqs. (3.98)–(3.99)（p. 155） |
| 直觀說明 | [▶ 53:56](https://youtu.be/jtTxtjdRWxs?t=3236) | — |

---

## 1. 三個修正

[▶ 00:00](https://youtu.be/jtTxtjdRWxs?t=0)

「講解之前又要不好意思，又要做修正。」

### 1.1 例題七：絕緣球體改成絕緣球殼

[▶ 00:00](https://youtu.be/jtTxtjdRWxs?t=0)

第 044 集（15-2）、第 045 集（15-3）的例題七，題目有一小部分不正確（[▶ 00:30](https://youtu.be/jtTxtjdRWxs?t=30)–[▶ 02:35](https://youtu.be/jtTxtjdRWxs?t=155)）：

- 「正圓絕緣球**體**」的「體」要改成「**殼**」：**正圓絕緣球殼**，沒有厚度，用絕緣材料做的。
- 電荷直接「擺放在上面」。因為是球殼，球殼內部也是真空，跟外部一樣處處無電荷，球內外的靜電位都滿足 **Laplace 方程**。
- 如果是絕緣球**體**，球面內部是充滿絕緣介質的空間。球面上的電荷會把裡面的絕緣介質**極化**——「注意不是感應，裡面是絕緣介質，不是導體，所以不叫做感應」。被極化後，球內各點會出現電荷，球內靜電位就滿足 **Poisson 方程**，不對。
- 課本講這個例題用的字眼是 **shell**，「沒錯，是球殼」。
- 電荷把絕緣介質極化，下學期會講（課本第四章）。

### 1.2 例題七特例：R 的次方寫錯

[▶ 02:35](https://youtu.be/jtTxtjdRWxs?t=155)

第 045 集（15-3）大約 6:00–9:30，例題七的特例 $\sigma\left(\theta\right) = k\cos\theta$：由第二個連接條件合寫時，「明明是 $\ell - 1$ 次方，我糊里糊塗寫成 $\ell + 1$ 次方。當場沒有人指出錯誤來，沒有專心聽講。」（[▶ 03:07](https://youtu.be/jtTxtjdRWxs?t=187)）

- 修正後求 $A_1$，**分母不應該有 $R^2$**，拿掉（[▶ 04:40](https://youtu.be/jtTxtjdRWxs?t=280)）：$A_1 = \dfrac{k}{3\epsilon_0}$。
- 從而 $V^{\text{內}}$ 和 $\vec{E}^{\text{內}}$ 的正確表達式，分母都不應該有 $R^2$（[▶ 05:12](https://youtu.be/jtTxtjdRWxs?t=312)）。
- 「像這樣的低級錯誤，其實大家可以利用**量綱分析**就可以察覺到。」

【口頭】「低級失誤，就有點像是守門員在接滾地球的時候兩腳打開，球就從這下面溜進球門一樣。」老師說這種低級失誤在歐洲盃決賽出現過：大約 1991 年，南斯拉夫的貝爾格勒紅星隊，守門員接對方一記直接任意球的滾地球，球勁太強，從兩腳間滾進去。「能夠闖進歐洲盃決賽的球隊、被派上場的正選守門員怎麼會犯這個錯誤呢？唯一合理的解釋是那個時候守門員事先有收受賄賂。我的話我是不會收受賄賂的。」（[▶ 03:37](https://youtu.be/jtTxtjdRWxs?t=217)–[▶ 04:40](https://youtu.be/jtTxtjdRWxs?t=280)）

> 以下**不是逐字稿內容**，是依第 044 集的一般式推論的檢查：$A_\ell = \dfrac{1}{2\epsilon_0 R^{\ell - 1}}\displaystyle\int_{-1}^{1}\sigma P_\ell\,d\left(\cos\theta\right)$，$\ell = 1$ 時 $R^{\ell - 1} = R^0 = 1$；$\int_{-1}^{1}k\,P_1^2\,dx = \frac{2k}{3}$，所以 $A_1 = \frac{k}{3\epsilon_0}$，和 Griffiths Eq. (3.86) 一致。量綱上 $A_1 r$ 要是電位，$\frac{k}{\epsilon_0}$ 已經是電場的量綱，不能再除以 $R^2$。

### 1.3 七個例題的 Ω 應該是開集

[▶ 05:12](https://youtu.be/jtTxtjdRWxs?t=312)

從 13-1 到 15-3 九部影片的七個例題（第 037–045 集），用數學式子描述 Laplace 方程成立的區域 $\Omega$ 時，**數學標記不夠精確**（[▶ 05:43](https://youtu.be/jtTxtjdRWxs?t=343)）：

- 正因為 $\Omega$ 中處處沒有靜電荷，靜電位才處處滿足 Laplace 方程；否則右邊應該是 $-\rho/\epsilon_0$（[▶ 06:13](https://youtu.be/jtTxtjdRWxs?t=373)）。
- 七個例題裡幾乎每一個，**邊界 $\partial\Omega$ 上都有電荷**。例如例題一的習題（第 040 集 §5）：兩塊接地金屬板上有面電荷密度——邊界上有電荷（[▶ 06:47](https://youtu.be/jtTxtjdRWxs?t=407)）。
- 所以這些 $\Omega$ 通通都應該是**開集**，不包含自己的邊界。

**怎麼修正**（[▶ 07:19](https://youtu.be/jtTxtjdRWxs?t=439)、[▶ 07:51](https://youtu.be/jtTxtjdRWxs?t=471)）：不等式裡的**等號要拿掉**。例題六、例題七的 $\Omega_1$（球內）和 $\Omega_2$（球外）、例題五（球外）、例題四都寫了等號，要拿掉；例題三、二、一大家自己回去查看，「我好像都有寫等號」。

| 例題 | 原寫法 | 修正 |
|---|---|---|
| 例題四、七（球內） | $r \le R$ | $r < R$ |
| 例題五、六、七（球外） | $r \ge R$ | $r > R$ |
| 例題一～三 | $0 \le y \le a$ 等 | 改成嚴格不等式 |

【口頭】「我以前在講物理數學三的課的時候，在這種地方是保持得非常嚴謹的。」因為**有的時候**——不是所有的時候，麻煩就在這裡——**點集是否是開集至關重要**（[▶ 07:51](https://youtu.be/jtTxtjdRWxs?t=471)、[▶ 08:21](https://youtu.be/jtTxtjdRWxs?t=501)）。

（本系列第 038、040、042、044 集筆記沿用了板書的 $\le$、$\ge$，閱讀時請依本節理解為開集。）

---

## 2. 問題：遠處的電位近似

[▶ 08:53](https://youtu.be/jtTxtjdRWxs?t=533)

**文字敘述**（[▶ 08:53](https://youtu.be/jtTxtjdRWxs?t=533)、[▶ 09:23](https://youtu.be/jtTxtjdRWxs?t=563)）：

- 在某個**有限**的空間範圍 $\Omega$ 內有靜電荷分佈 $\rho\left(\vec{r}\right)$。（這裡的 $\Omega$ 倒不用在乎是開集還是閉集。）
- 座標系原點選在分佈之內或附近，通常選在分佈之內。
- 問：在空間**遠處**某點上的靜電位的**近似**表達式。言下之意又要做泰勒展開。

> 泰勒展開成無窮多項；**全部加總是嚴格的數學等式**；只取到某一項、以下忽略，那叫**近似**（[▶ 09:54](https://youtu.be/jtTxtjdRWxs?t=594)）。

**什麼叫遠**（[▶ 10:24](https://youtu.be/jtTxtjdRWxs?t=624)–[▶ 11:25](https://youtu.be/jtTxtjdRWxs?t=685)）：把有電荷分佈的有限區域 $\Omega$ 很粗略地近似成正立方體，邊長大約 $l$。$r = \left|\vec{r}\right|$ 是場點到原點的距離。

$$
\text{遠}:\qquad r \gg l
$$

確切的表達式（表述五）（[▶ 11:56](https://youtu.be/jtTxtjdRWxs?t=716)）：

$$
V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint_\Omega\frac{\rho\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'
$$

---

## 3. 泰勒展開

[▶ 11:56](https://youtu.be/jtTxtjdRWxs?t=716)

### 3.1 小參數 r'/r

[▶ 12:26](https://youtu.be/jtTxtjdRWxs?t=746)

在遠處，確切表達式裡有一個可以做泰勒展開的**小參數**：源點到原點的距離 $r'$，比場點到原點的距離 $r$ 短得多。

【口頭】「這個『源』本來應該寫成這個『源』，應該是被朱元璋改成這個『圓』，沒關係。」（[▶ 12:26](https://youtu.be/jtTxtjdRWxs?t=746)）

**為什麼是小參數**（[▶ 12:59](https://youtu.be/jtTxtjdRWxs?t=779)、[▶ 13:32](https://youtu.be/jtTxtjdRWxs?t=812)）：積分過程中源點 $\vec{r}\,'$ 的長度和方向都變來變去；方向不管，長度怎麼變也變不出那個範圍，所以 $r' \lesssim l \ll r$：

$$
\frac{r'}{r} \ll 1
$$

要展開的是分母那個 $\left|\vec{r} - \vec{r}\,'\right|$。

### 3.2 展開與整理

[▶ 14:33](https://youtu.be/jtTxtjdRWxs?t=873)

任何向量的絕對值等於它和自己的內積開根號；在分母，所以是 $-\frac{1}{2}$ 次方（[▶ 14:33](https://youtu.be/jtTxtjdRWxs?t=873)）：

$$
\frac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \left(r^2 - 2rr'\cos\alpha + r'^2\right)^{-1/2} = \frac{1}{r}\left[1 + \left(-2\frac{r'}{r}\cos\alpha + \frac{r'^2}{r^2}\right)\right]^{-1/2}
$$

**$\alpha$ 是什麼**（[▶ 14:33](https://youtu.be/jtTxtjdRWxs?t=873)–[▶ 15:34](https://youtu.be/jtTxtjdRWxs?t=934)）：源點向量 $\vec{r}\,'$（方向延伸出去）和場點向量 $\vec{r}$ 之間的夾角。小心：它**既不是** $\vec{r}\,'$ 在球座標的第一個方位角，也不是第二個方位角，也不會剛好等於 $\theta - \theta'$，「沒那麼簡單」。

> **習題**（[▶ 18:19](https://youtu.be/jtTxtjdRWxs?t=1099)、[▶ 18:51](https://youtu.be/jtTxtjdRWxs?t=1131)）：證明
> $$
> \cos\alpha = \cos\theta\cos\theta' + \sin\theta\sin\theta'\cos\left(\phi - \phi'\right)
> $$
> 其中 $\left(\theta', \phi'\right)$、$\left(\theta, \phi\right)$ 分別是源點 $\vec{r}\,'$、場點 $\vec{r}$ 在三維球座標的第一、第二個方位角（$\phi$ 是向量在 $xy$ 平面上的投影和 $x$ 軸的夾角）。

> 以下**不是逐字稿內容**，是依 $\cos\alpha = \vec{e}_r\cdot\vec{e}_{r'}$ 推論的提示：$\vec{e}_r = \left(\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta\right)$，$\vec{e}_{r'}$ 同理；內積後用 $\cos\phi\cos\phi' + \sin\phi\sin\phi' = \cos\left(\phi - \phi'\right)$。

**展開**（[▶ 15:34](https://youtu.be/jtTxtjdRWxs?t=934)–[▶ 17:16](https://youtu.be/jtTxtjdRWxs?t=1036)）：令 $x = -2\dfrac{r'}{r}\cos\alpha + \dfrac{r'^2}{r^2}$，$\left|x\right| \ll 1$（$\left|\cos\alpha\right| \le 1$ 不影響數量級）。以 $x = 0$ 為中心點泰勒展開：

$$
\left(1 + x\right)^{-1/2} = 1 - \frac{1}{2}x + \frac{3}{8}x^2 - \frac{5}{16}x^3 + \cdots
$$

**整理**（[▶ 17:49](https://youtu.be/jtTxtjdRWxs?t=1069)、[▶ 23:55](https://youtu.be/jtTxtjdRWxs?t=1435)–[▶ 25:27](https://youtu.be/jtTxtjdRWxs?t=1527)）：每個 $x^n$ 都同時含 $r'/r$ 的一次方和平方，所以要按照 $r'/r$ 的**冪次**由低往高依序重新排列，「要花點心思」。中間整理的過程「由於時間的關係，交給學生當成簡單的習題回去做」，老師直接寫結果：

$$
\frac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{1}{r}\left[1 + \frac{r'}{r}\cos\alpha + \left(\frac{r'}{r}\right)^2\frac{3\cos^2\alpha - 1}{2} + \left(\frac{r'}{r}\right)^3\frac{5\cos^3\alpha - 3\cos\alpha}{2} + \cdots\right]
$$

外面的 $\frac{1}{r}$ 是「原先就有的」：先把 $r^2$ 拿出來，真正做泰勒展開的只是括號那部分（[▶ 25:59](https://youtu.be/jtTxtjdRWxs?t=1559)、[▶ 26:29](https://youtu.be/jtTxtjdRWxs?t=1589)）。

**代回確切表達式**（[▶ 24:26](https://youtu.be/jtTxtjdRWxs?t=1466)、[▶ 27:02](https://youtu.be/jtTxtjdRWxs?t=1622)）：$\frac{1}{r^n}$ 對積分是常數，拿到積分外：

> **靜電位的多極展開**
> $$
> V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\left[\frac{1}{r}\iiint\rho\,d^3 r' + \frac{1}{r^2}\iiint r'\cos\alpha\,\rho\,d^3 r' + \frac{1}{r^3}\iiint r'^2\,\frac{3\cos^2\alpha - 1}{2}\,\rho\,d^3 r' + \frac{1}{r^4}\iiint r'^3\,\frac{5\cos^3\alpha - 3\cos\alpha}{2}\,\rho\,d^3 r' + \cdots\right]
> $$
> 「形式上非常整齊」：領先項 $\propto 1/r$，第二階 $\propto 1/r^2$，接下來 $1/r^3$、$1/r^4$、……（[▶ 13:32](https://youtu.be/jtTxtjdRWxs?t=812)、[▶ 27:32](https://youtu.be/jtTxtjdRWxs?t=1652)）。

**板書漏寫，第 047 集開頭補齊**：老師這裡整理的板書，電四極項漏了 $r'^2$、電八極項漏了 $r'^3$；第 047 集 00:00 學生指出後，老師用量綱分析立刻補上。本筆記直接寫正確的式子。

【課本補充】Griffiths Eqs. (3.93)–(3.96)（pp. 152–153）同樣展開，並指出括號裡的係數正是勒讓得多項式：
$$
\frac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{1}{r}\sum_{n=0}^{\infty}\left(\frac{r'}{r}\right)^n P_n\left(\cos\alpha\right),\qquad V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\sum_{n=0}^{\infty}\frac{1}{r^{n+1}}\iiint\left(r'\right)^n P_n\left(\cos\alpha\right)\rho\left(\vec{r}\,'\right)d^3 r'
$$
課本把這叫 multipole expansion in powers of $1/r$。

---

## 4. 多極展開的兩個用處

[▶ 27:32](https://youtu.be/jtTxtjdRWxs?t=1652)

**用處一：幫助做近似**（[▶ 27:32](https://youtu.be/jtTxtjdRWxs?t=1652)–[▶ 29:05](https://youtu.be/jtTxtjdRWxs?t=1745)）：在夠遠、非常遙遠的地方，在某一階（例如 $1/r^3$ 那項）停下來，以下的高次項忽略。取到哪一階？根據**你事先設定的精確度要求**：設定精確度，看 $r$ 有多大，再決定從哪一項開始數值已經小到超出精確度要求的範圍，就忽略掉。

**每一項都有物理意義**（[▶ 29:05](https://youtu.be/jtTxtjdRWxs?t=1745)–[▶ 33:43](https://youtu.be/jtTxtjdRWxs?t=2023)）：

| 項 | 距離依賴 | 名稱 | 等價於 |
|---|---|---|---|
| 第一項 | $1/r$ | **電單極**項（electric monopole） | 位於原點的點電荷 |
| 第二項 | $1/r^2$ | **電偶極**項（electric dipole） | 位於原點的**理想**電偶極（第 025 集） |
| 第三項 | $1/r^3$ | **電四極**項 | 理想電四極 |
| 第四項 | $1/r^4$ | **電八極**項 | |
| …… | $1/r^5, 1/r^6, \dots$ | 電十六極、電三十二極、電六十四極…… | |

- 「慢點，它怎麼會有點電荷？它不是一坨體積不為零的電荷分佈嗎？」——第一項的數學形式**相當於、等價於**位在原點的點電荷（見 §5）（[▶ 29:35](https://youtu.be/jtTxtjdRWxs?t=1775)）。
- 理想電偶極和點電荷一樣是一個點，差別在**有方向性**——沿著電偶極向量的方向（[▶ 31:37](https://youtu.be/jtTxtjdRWxs?t=1897)、[▶ 32:09](https://youtu.be/jtTxtjdRWxs?t=1929)）。
- 「這個各位也許過去沒有聽過，叫做電四極項。」（[▶ 32:40](https://youtu.be/jtTxtjdRWxs?t=1960)）

【口頭】「電十六極、電三十二極、電六十四極、電一百二十八極、電二百五十六極、電五百一十二極、電一千零二十四極……就這樣一直下去。」（[▶ 33:13](https://youtu.be/jtTxtjdRWxs?t=1993)）

這門課因為時間關係，**只講前面三項**。電四極項是**二階張量**，「就已經有點可怕了」；電八極項是**三階張量**，會非常複雜（[▶ 34:13](https://youtu.be/jtTxtjdRWxs?t=2053)）。

**用處二：一坨電荷包含各極的成分**（[▶ 40:58](https://youtu.be/jtTxtjdRWxs?t=2458)–[▶ 42:31](https://youtu.be/jtTxtjdRWxs?t=2551)）：

> 任何一坨在有限範圍內分佈的靜電荷，本身**隱含了**它自己的電單極成分、電偶極成分、電四極成分、電八極成分、電十六極成分……。展開式裡的積分，就告訴我們給定電荷分佈後**如何把各極的成分找出來**。

距離依賴也對得上：位於原點的點電荷，電位與距離的一次方成反比；電位與距離平方成反比的不是點電荷，而是理想電偶極（第 025 集推導過）；三次方反比就是比電偶極高一階的電四極（[▶ 39:57](https://youtu.be/jtTxtjdRWxs?t=2397)、[▶ 40:28](https://youtu.be/jtTxtjdRWxs?t=2428)）。

---

## 5. 電單極項

[▶ 36:47](https://youtu.be/jtTxtjdRWxs?t=2207)

泰勒展開的領先項「1」放進積分（[▶ 36:47](https://youtu.be/jtTxtjdRWxs?t=2207)–[▶ 37:50](https://youtu.be/jtTxtjdRWxs?t=2270)）：

$$
V_{\text{mono}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\frac{1}{r}\iiint_\Omega\rho\left(\vec{r}\,'\right)d^3 r' = \frac{1}{4\pi\epsilon_0}\frac{Q}{r},\qquad Q \equiv \iiint_\Omega\rho\left(\vec{r}\,'\right)d^3 r'
$$

- 「單極」英文是 **monopole**：電單極 electric monopole，磁單極 magnetic monopole（[▶ 36:47](https://youtu.be/jtTxtjdRWxs?t=2207)）。
- $Q$ 是這一坨電荷分佈的**總電量**，包含正負號在內的代數和（[▶ 37:18](https://youtu.be/jtTxtjdRWxs?t=2238)、[▶ 37:50](https://youtu.be/jtTxtjdRWxs?t=2270)）。
- 數學形式上**相當於、等價於**一個位在原點、帶電量 $Q$ 的點電荷在場點上的靜電位（[▶ 30:37](https://youtu.be/jtTxtjdRWxs?t=1837)、[▶ 31:07](https://youtu.be/jtTxtjdRWxs?t=1867)、[▶ 38:21](https://youtu.be/jtTxtjdRWxs?t=2301)）。為什麼位於原點？因為分母是 $r$（場點到原點的距離）。
- 電單極的靜電場：$\vec{E}_{\text{mono}} = -\nabla V_{\text{mono}} = \dfrac{Q}{4\pi\epsilon_0 r^2}\vec{e}_r$（[▶ 38:21](https://youtu.be/jtTxtjdRWxs?t=2301)）。
- $Q$ 也可以看成這一坨電荷分佈本身所包含的**電單極成分**（[▶ 39:27](https://youtu.be/jtTxtjdRWxs?t=2367)）。

**$Q = 0$ 的情況**（[▶ 37:50](https://youtu.be/jtTxtjdRWxs?t=2270)）：不排除 $Q$ 剛好是 0（待會兒會舉例）。這時泰勒展開的領先項是 0，展開要有意義，**非得取到電偶極項不可**。

【課本補充】Griffiths §3.4.2 Eq. (3.97)（p. 154）：「通常在大 $r$ 處多極展開由單極項主導」；但總電荷為零時，主導項就是偶極項，依此類推。

---

## 6. 電偶極項

[▶ 44:56](https://youtu.be/jtTxtjdRWxs?t=2696)

泰勒展開的第二項，形式上和 $1/r^2$ 成正比，記為 $V_{\text{dip}}$（**dipole**）。集中注意力看這個積分，它告訴我們如何找到電荷分佈的電偶極成分（[▶ 45:26](https://youtu.be/jtTxtjdRWxs?t=2726)）：

$$
V_{\text{dip}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\frac{1}{r^2}\iiint r'\cos\alpha\,\rho\left(\vec{r}\,'\right)d^3 r'
$$

**Step 1：$\cos\alpha$ 寫成內積**（[▶ 45:26](https://youtu.be/jtTxtjdRWxs?t=2726)、[▶ 46:01](https://youtu.be/jtTxtjdRWxs?t=2761)）：根據內積的原始定義，$\cos\alpha = \vec{e}_r\cdot\vec{e}_{r'}$。

**Step 2：$r'\vec{e}_{r'} = \vec{r}\,'$**：源點的長度乘上源點方向的單位向量，「廢話，當然等於源點向量本身」（[▶ 46:35](https://youtu.be/jtTxtjdRWxs?t=2795)）。

**Step 3：$\vec{e}_r$ 拿到積分外**（[▶ 46:35](https://youtu.be/jtTxtjdRWxs?t=2795)–[▶ 47:36](https://youtu.be/jtTxtjdRWxs?t=2856)）：被積掉的是源點向量的三個分量，跟場點無關。場點是做實驗或做理論分析的人**指定**的，指定後就定下來，長度、方向都不受積分影響，是常向量：

$$
\iiint r'\cos\alpha\,\rho\,d^3 r' = \vec{e}_r\cdot\iiint\vec{r}\,'\rho\left(\vec{r}\,'\right)d^3 r'
$$

**Step 4：定義 $\vec{p}$**（[▶ 47:36](https://youtu.be/jtTxtjdRWxs?t=2856)–[▶ 48:40](https://youtu.be/jtTxtjdRWxs?t=2920)、[▶ 50:46](https://youtu.be/jtTxtjdRWxs?t=3046)）：這是一個帶著向量的積分，積出來是一個向量。看著眼花撩亂就分成三部分做：$\vec{r}\,' = x'\vec{e}_x + y'\vec{e}_y + z'\vec{e}_z$，$\vec{e}_x$、$\vec{e}_y$、$\vec{e}_z$ 都是常向量，三個分量分別積。給它一個名稱叫 $\vec{p}$——「因為我有後見之明，這會是這個電荷分佈所包含的理想電偶極的成分」：

$$
\vec{p} \equiv \iiint_\Omega\vec{r}\,'\rho\left(\vec{r}\,'\right)d^3 r'
$$

> **電偶極項**（[▶ 50:46](https://youtu.be/jtTxtjdRWxs?t=3046)、[▶ 51:19](https://youtu.be/jtTxtjdRWxs?t=3079)）
> $$
> V_{\text{dip}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\frac{\vec{p}\cdot\vec{e}_r}{r^2}
> $$
> 回顧第二章後半段（第 025 集）：先講真實電偶極，再取理想電偶極的極限，得到的表達式就是這個。所以 $V_{\text{dip}}$ 在數學形式上**等價於一個位於原點的理想電偶極 $\vec{p}$** 在場點上產生的靜電位。

- 點電荷的電位與距離的一次方成反比；理想電偶極的電位與距離的**平方**成反比，「高一階」（[▶ 51:49](https://youtu.be/jtTxtjdRWxs?t=3109)、[▶ 53:25](https://youtu.be/jtTxtjdRWxs?t=3205)）。
- 經由這樣一個簡單的數學分析，知道了**如何尋找一個給定電荷分佈所包含的理想電偶極成分**：把 $\rho$ 拿來做這個積分（[▶ 52:21](https://youtu.be/jtTxtjdRWxs?t=3141)）。
- 嚴格說是「在**遠處**某一點上」的電位泰勒展開的第二階項（[▶ 52:53](https://youtu.be/jtTxtjdRWxs?t=3173)）。

【課本補充】Griffiths Eqs. (3.98)–(3.99)（p. 155）同樣定義 $\vec{p} \equiv \int\vec{r}\,'\rho\left(\vec{r}\,'\right)d\tau'$，$V_{\text{dip}} = \dfrac{1}{4\pi\epsilon_0}\dfrac{\vec{p}\cdot\hat{r}}{r^2}$。點電荷的版本是 $\vec{p} = \sum q_i\vec{r}_i\,'$（Eq. (3.100)）；一對 $\pm q$ 得 $\vec{p} = q\vec{d}$（Eq. (3.101)）。課本 §3.4.3（pp. 157–158）接著討論**原點選擇**的影響：$Q \ne 0$ 時偶極矩會隨原點改變，$Q = 0$ 時則與原點無關——本集未講。

---

## 7. 直觀：走近一點才看得清楚

[▶ 53:56](https://youtu.be/jtTxtjdRWxs?t=3236)

「再耽誤一分鐘的時間」，用比較直觀、不要太數學化的觀點來講（[▶ 53:56](https://youtu.be/jtTxtjdRWxs?t=3236)–[▶ 56:01](https://youtu.be/jtTxtjdRWxs?t=3361)）：

- 一個人距離這一坨電荷分佈很遠。一般人的視力再怎麼好，總不會超過 2.0。距離越近看得越清楚，越遠越模糊。
- 太遠的觀察者看不清細節，只能看到**最初的輪廓**：**電單極**，也就是總電量（代數和）。電偶極的成分可能都看不清楚。
- 想看清楚電偶極的成分，就**走近一點**。最初的輪廓當然繼續看得到，第一部分的細節（電偶極）也看得到；但還不夠近，電四極的成分還是一團模糊。
- 想看清楚電四極，再走近一點點；電八極還模糊，再走近一點點……

【口頭】「所以不是有一句話嗎：『你可以再靠近一點』，就是這個意思。」（[▶ 56:01](https://youtu.be/jtTxtjdRWxs?t=3361)）

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 遠處 | $r \gg l$，小參數 $r'/r$ | $r' \lesssim l$，積分過程中變不出範圍 |
| 展開 | $\dfrac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \dfrac{1}{r}\displaystyle\sum_n\left(\frac{r'}{r}\right)^n P_n\left(\cos\alpha\right)$ | $\left(1 + x\right)^{-1/2}$，$x = -2\frac{r'}{r}\cos\alpha + \frac{r'^2}{r^2}$，按 $r'/r$ 冪次重排 |
| $\cos\alpha$ | $\cos\theta\cos\theta' + \sin\theta\sin\theta'\cos\left(\phi - \phi'\right)$ | $\vec{e}_r\cdot\vec{e}_{r'}$（習題） |
| 電單極 | $V_{\text{mono}} = \dfrac{Q}{4\pi\epsilon_0 r}$，$Q = \int\rho\,d^3 r'$ | 展開的「1」；等價於原點的點電荷 |
| 電偶極 | $V_{\text{dip}} = \dfrac{\vec{p}\cdot\vec{e}_r}{4\pi\epsilon_0 r^2}$，$\vec{p} = \int\vec{r}\,'\rho\,d^3 r'$ | $r'\cos\alpha = \vec{e}_r\cdot\vec{r}\,'$，$\vec{e}_r$ 是常向量 |
| 電四極 | $\dfrac{1}{4\pi\epsilon_0 r^3}\displaystyle\int r'^2\frac{3\cos^2\alpha - 1}{2}\rho\,d^3 r'$ | 二階張量（第 047 集） |

| 修正 | 內容 |
|---|---|
| 例題七 | 絕緣球體 → 絕緣**球殼**（否則介質極化，球內是 Poisson 方程） |
| 例題七特例 | $R^{\ell + 1}$ → $R^{\ell - 1}$；$A_1 = \frac{k}{3\epsilon_0}$，分母無 $R^2$（量綱分析可察覺） |
| 七個例題的 $\Omega$ | 應為開集：$\le$、$\ge$ 改成 $<$、$>$（邊界上有電荷） |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 電四極項、二階張量 | 第 047 集（16-2 電四極） |
| 介質的極化 | 電磁學（二），課本第四章 |
| 原點選擇對偶極矩的影響（§3.4.3） | 課本自習 |

---

## 附：本集一句話總結

> **有限區域的電荷在遠處（$r \gg l$）的電位，以 $r'/r$ 泰勒展開後依 $1/r, 1/r^2, 1/r^3, \dots$ 整齊排列，分別是電單極、電偶極、電四極……項；單極項等價於原點的點電荷 $Q = \int\rho$，偶極項等價於原點的理想電偶極 $\vec{p} = \int\vec{r}\,'\rho$——任何一坨電荷都含有各極的成分，離得越近，看得到越高階的細節。**

---

## ⚠️ 待確認清單

（本集無待確認項。）

---

*筆記依據中興大學物理系「電磁學（一）」16-1 錄影逐字稿（whisper large-v3-turbo，56:27）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.4.1–3.4.2 整理。*
