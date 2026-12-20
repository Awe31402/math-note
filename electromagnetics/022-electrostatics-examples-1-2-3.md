---
course: 電磁學（一）（中興大學物理系）
episode: 22
lecture: 電磁學（一）8-1 靜電學的例題一二三
date: 2020-10-26（YouTube 上傳日）
video: https://youtu.be/3EQ4xTacJuQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.1.4（pp. 63–65）、Example 2.2（pp. 64–65）、Problems 2.5–2.6（p. 65）（PDF pp. 82–84）
---

# 第 22 集 · 電磁學（一）8-1：靜電學的例題一二三——面／線電荷密度、有限長直線、圓環、圓盤 [▶ 影片](https://youtu.be/3EQ4xTacJuQ)

← 上一集：[021（靜電學的理論基礎三之三）](021-electrostatics-foundations-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[023（靜電學的例題四五）](023-electrostatics-examples-4-5.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 22 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（59:18，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.1.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「電磁學」→ 辯詞學／電子學、「點電荷」→ 點點和、「$\Omega$」→ Oniga、「成對相消」→ 成對相效、「穿刺」→ 穿次、「鈍角」→ 顿角、「$4\pi$」→ 四拍、「立體角」→ 立体角、「教學影片」→ 教训影片、「$\partial S$」→ Futual S、「面積元」→ 面积远、「分母」→ 分五、「搞不過」→ 带不过去、「面電荷密度、線電荷密度」→ 面電和密度、線電和密度／限电荷密度／线电和明度、「微分形式」→ 维分形式、「$\epsilon_0$」→ Y0、「體積元」→ 體積圓、「矩形體」→ 舉行體、「零正」→ 临正、「正無窮大」→ 正午充当／正无重大／这种重大、「值」→ 质、「量綱」→ 量刚、「除以」→ 书1、「例題」→ 立体／立體山、「圓柱座標」→ 元柱做标系／原住坐標系／远速坐标、「平面極座標」→ 平面级坐标／急坐标、「$\phi$」→ C／V／ph、「語病」→ 语并、「$\vec{e}_s$」→ ES／es、「場點、源點」→ 长点、圆点（下文依上下文區分「原點」與「源點」）、「草寫的 $\mathscr{r}$」→ 槽写的r／潮写的R／曹写的R、「常向量」→ 长向量／长项量／需长相量、「$\sec$」→ second、「上限減下限」→ 上线减下线、「無限長」→ 无线长、「靜電荷」→ 静电盒、「習題」→ 奇迹、「位能、靜電勢」→ 续能静电式、「偏微分」→ 篇围分、「混淆」→ 怒混、「靜電場」→ 境界／靜见厂、「大請客」→ 大请客、「$d\phi$」→ 抵非、「消掉」→ 小调、「養成好習慣」→ 两成好习惯、「半徑」→ 淡进、「厚度」→ 取机、「勤勉」→ 請你、「圓心」→ 圆锡、「做法」→ 做法、「可線性疊加」→ 可線性別紮、「圓盤」→ 人盤、「俯瞰」→ 俯看、「$dr$」→ D2／第二／比R、「題目哪裡錯」→ 提防釐錯、「因子」→ 音符。`29:15–30:45`、`35:24–37:04`、`46:37–47:07`、`50:28–51:26` 為板書空檔的 whisper 靜音幻覺字幕（「請不吝點贊 訂閱 轉發」「形容風 御白色」等），正文略過。

> 這是靜電學的第一堂例題課。開頭先做兩件事：更正第 020 集「電荷在 $\Omega$ 外」那段的寫法（兩邊的絕對值是立體角，不是 $4\pi$），並問大家一個思考題。接著介紹**面電荷密度 $\sigma$** 和**線電荷密度 $\lambda$**：把小體積元「捏」成薄膜、再捏成線，電荷一點都不跑掉。老師說靜電學理論基礎的六種表述，也就是**六種求解靜電問題的方法**；方法一太簡單，這堂課用**方法二**（直接積分算電場）做三題：**有限長均勻帶電直線**（中垂線上）、**均勻帶電圓環**（軸上）、**均勻帶電圓盤**（軸上，用圓環疊加）。每題都先用對稱性定方向，最後檢查兩個極限。下課前老師發現例題二漏乘了一個 $\cos\theta$ 因子，下一集更正。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 開場：更正與思考題](#1-開場更正與思考題)
  - [1.1 更正第 020 集：外部電荷兩兩相消的寫法](#11-更正第-020-集外部電荷兩兩相消的寫法)
  - [1.2 思考題：為什麼 0/0 在這裡是 0](#12-思考題為什麼-00-在這裡是-0)
- [2. 面電荷密度與線電荷密度](#2-面電荷密度與線電荷密度)
- [3. 六種表述就是六種解題方法](#3-六種表述就是六種解題方法)
- [4. 例題一：有限長均勻帶電直線（Griffiths Ex. 2.2）](#4-例題一有限長均勻帶電直線griffiths-ex-22)
- [5. 例題二：均勻帶電圓環的軸上電場（Griffiths Prob. 2.5）](#5-例題二均勻帶電圓環的軸上電場griffiths-prob-25)
- [6. 例題三：均勻帶電圓盤的軸上電場（Griffiths Prob. 2.6）](#6-例題三均勻帶電圓盤的軸上電場griffiths-prob-26)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 段落 | 影片 | 題目來源（Griffiths 4th Ed.） |
|---|---|---|
| 更正第 020 集；思考題（第 021 集的 $0/0$） | [▶ 00:00](https://youtu.be/3EQ4xTacJuQ?t=0) | — |
| 面電荷密度、線電荷密度 | [▶ 08:13](https://youtu.be/3EQ4xTacJuQ?t=493) | §2.1.4（p. 63） |
| 例題一：長 $2L$ 的均勻帶電線段，中垂線上的電場 | [▶ 17:36](https://youtu.be/3EQ4xTacJuQ?t=1056) | Example 2.2（pp. 64–65） |
| 例題二：半徑 $r$ 的均勻帶電圓環，軸上的電場 | [▶ 37:04](https://youtu.be/3EQ4xTacJuQ?t=2224) | Problem 2.5（p. 65） |
| 例題三：半徑 $R$ 的均勻帶電圓盤，軸上的電場 | [▶ 51:26](https://youtu.be/3EQ4xTacJuQ?t=3086) | Problem 2.6（p. 65） |

三題都用**方法二**（靜電學理論基礎的第二種表述，第 019 集）：

$$
\vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint\rho\left(\vec{r}\,'\right)\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d^3 r'
$$

---

## 1. 開場：更正與思考題

### 1.1 更正第 020 集：外部電荷兩兩相消的寫法

[▶ 00:00](https://youtu.be/3EQ4xTacJuQ?t=0)

第 020 集（7-2）約 13–15 分鐘處，把表述二轉換成表述三時，討論第 $i$ 個點電荷 $q_i$ 在積分區域 $\Omega$ 之外的情況，講得有點倉促，這裡補充（[▶ 00:30](https://youtu.be/3EQ4xTacJuQ?t=30)）。

- 直接對 $\Omega$ 的表面 $S$ 做面積分，$\vec{r}$ 在面上走一整圈（[▶ 01:32](https://youtu.be/3EQ4xTacJuQ?t=92)）。
- 積分就是求和，有無窮多項；$q_i$ 在 $\Omega$ 外時，這些項**成對相消**（[▶ 02:02](https://youtu.be/3EQ4xTacJuQ?t=122)）。
- 為什麼成對？以 $q_i$ 為中心發出一條射線，一定穿過 $S$ **兩次**：第一次從外穿到裡，第二次從裡穿到外（[▶ 02:33](https://youtu.be/3EQ4xTacJuQ?t=153)）。這兩點是一對。
- 一點夾銳角 $\alpha$、一點夾鈍角 $\beta$（[▶ 03:03](https://youtu.be/3EQ4xTacJuQ?t=183)）。內積後 $dA$ 乘上夾角的 $\cos$，變成和射線垂直的面積；鈍角那邊出負號，銳角那邊是正號（[▶ 03:34](https://youtu.be/3EQ4xTacJuQ?t=214)）。因為靜電力是**連心力**且**滿足反平方定律**，兩個距離 $R_1$、$R_2$ 統統消得乾乾淨淨，所以成對相消（[▶ 04:04](https://youtu.be/3EQ4xTacJuQ?t=244)）。

**更正**（[▶ 04:34](https://youtu.be/3EQ4xTacJuQ?t=274)）：從圖上看，曲面的一部分（靠近 $q_i$ 那側）每一點 $d\vec{A}$ 與 $\vec{r} - \vec{r}_i$ 都夾鈍角，內積全是負的；另一部分都夾銳角，全是正的。兩邊加起來正負號相反，**絕對值都是這個曲面從 $q_i$ 看過去所張的立體角**（老師用方塊 □ 代表）（[▶ 05:04](https://youtu.be/3EQ4xTacJuQ?t=304)）。

> 上次寫成 $-4\pi q_i + 4\pi q_i = 0$，**不對**。立體角不是 $4\pi$，而是那個方塊：
> $$
> -\square\,q_i + \square\,q_i = 0
> $$
> （[▶ 05:34](https://youtu.be/3EQ4xTacJuQ?t=334)）

（第 [020](020-electrostatics-foundations-2.md) 集筆記 §1.2 已加註這個更正。）

### 1.2 思考題：為什麼 0/0 在這裡是 0

[▶ 05:34](https://youtu.be/3EQ4xTacJuQ?t=334)

【口頭】「你們上次不問問題，我就問你們，這是我的習慣。」

上週第三節課（7-3，第 [021](021-electrostatics-foundations-3.md) 集）約 9 分半到 11 分鐘，從積分形式（表述三）轉換到微分形式（表述四）（[▶ 06:08](https://youtu.be/3EQ4xTacJuQ?t=368)）：

1. 表述三第二式 $\oint_L\vec{E}\cdot d\vec{r} = 0$ 經由旋度定理變成 $\int_S\left(\nabla\times\vec{E}\right)\cdot d\vec{A} = 0$，$L = \partial S$。
2. $L$ 可以任意，所以 $S$ 也可以任意：面積可以小到只包含一個點（面積 $0^+$ 的平方）；方向也可以任意，取沿 $x$、$y$、$z$ 方向，內積把 $\nabla\times\vec{E}$ 的 $x$、$y$、$z$ 分量挑出來（[▶ 06:38](https://youtu.be/3EQ4xTacJuQ?t=398)）。
3. 上次說：把面積元除過來，得到 $\left(\nabla\times\vec{E}\right)_x = 0$。

> **思考題**（[▶ 07:08](https://youtu.be/3EQ4xTacJuQ?t=428)）：這一步是「$0$ 除以 $\left(0^+\right)^2$」。$0/0$ 是未定式，為什麼可以確定是 0？尤其分母是 0 的**平方**，平方比一次方厲害，結果怎麼還搞不過、變成 0？當場沒人抗議，後來也沒人問。

> 以下**不是逐字稿內容**，是依第 014 集 §2.3 的思路推論的答法：分子的「0」是**真的 0**，不是一個趨近 0 的量。表述三說的是：**對每一個**封閉迴路，$\oint\vec{E}\cdot d\vec{r}$ 都**恰好等於** 0，所以對每一塊有限大小的小面積元，$\left(\nabla\times\vec{E}\right)_x\Delta A$ 都恰好是 0。在 $\Delta A \to 0^+$ 之前，$\left(\nabla\times\vec{E}\right)_x = 0/\Delta A = 0$ 就已經成立（$\Delta A \neq 0$），取極限還是 0。未定式只發生在分子、分母都是「趨近 0」的量時。

---

## 2. 面電荷密度與線電荷密度

[▶ 08:13](https://youtu.be/3EQ4xTacJuQ?t=493)

以前寫的高斯定律微分形式 $\nabla\cdot\vec{E} = \rho/\epsilon_0$ 裡，$\rho$ 是**體電荷密度**：每單位體積中的電荷（[▶ 08:44](https://youtu.be/3EQ4xTacJuQ?t=524)）。但這門課也會遇到**面電荷密度**（每單位面積中的電荷）和**線電荷密度**（每單位長度中的電荷）。

**體 → 面**（[▶ 09:15](https://youtu.be/3EQ4xTacJuQ?t=555)）：

- 一個很小的體積元，$\Delta V = \Delta h\,\Delta A$（高 × 底面積），裡面有 $\Delta Q$ 的電荷。所以 $\Delta Q = \rho\,\Delta V$，$\rho = \Delta Q/\Delta V$（[▶ 09:48](https://youtu.be/3EQ4xTacJuQ?t=588)）。
- 在腦袋裡虛擬地把高 $\Delta h$ 捏得越來越短，短到 $0^+$，用錘子打成一片**薄膜**（[▶ 10:18](https://youtu.be/3EQ4xTacJuQ?t=618)、[▶ 10:48](https://youtu.be/3EQ4xTacJuQ?t=648)）。
- 捏的過程中，**$\Delta Q$ 通通不准跑走**，全捏進那個面裡（[▶ 11:19](https://youtu.be/3EQ4xTacJuQ?t=679)）。剩下面積 $\Delta A = \Delta l_\perp\,\Delta l$（寬 × 長）。
- 薄膜體積是 0，這時再問 $\rho$：$\Delta Q/0$ 發散（$\Delta Q > 0$ 發散到 $+\infty$，$\Delta Q < 0$ 發散到 $-\infty$）（[▶ 11:52](https://youtu.be/3EQ4xTacJuQ?t=712)、[▶ 12:24](https://youtu.be/3EQ4xTacJuQ?t=744)）。
- 但 $\Delta h\to 0^+$ 和 $\rho$ 發散相乘，得到有限值，叫 $\sigma$（[▶ 12:55](https://youtu.be/3EQ4xTacJuQ?t=775)）：

$$
\Delta Q = \rho\,\Delta h\,\Delta A = \sigma\,\Delta A,\qquad \sigma \equiv \rho\,\Delta h = \frac{\Delta Q}{\Delta A}
$$

$\sigma$ 就是**面電荷密度**（[▶ 13:30](https://youtu.be/3EQ4xTacJuQ?t=810)）。

**面 → 線**（[▶ 14:01](https://youtu.be/3EQ4xTacJuQ?t=841)）：再把面的寬 $\Delta l_\perp$ 捏成 $0^+$，捏成一條線，$\Delta Q$ 一樣不准跑出去。線沒有面積，這時 $\sigma = \Delta Q/0$ 發散（[▶ 14:31](https://youtu.be/3EQ4xTacJuQ?t=871)、[▶ 15:02](https://youtu.be/3EQ4xTacJuQ?t=902)）。$\Delta l_\perp\to 0^+$ 和 $\sigma$ 發散相乘得有限值 $\lambda$（[▶ 15:34](https://youtu.be/3EQ4xTacJuQ?t=934)）：

$$
\Delta Q = \sigma\,\Delta l_\perp\,\Delta l = \lambda\,\Delta l,\qquad \lambda \equiv \sigma\,\Delta l_\perp = \frac{\Delta Q}{\Delta l}
$$

$\lambda$ 就是**線電荷密度**（[▶ 16:04](https://youtu.be/3EQ4xTacJuQ?t=964)）。

**整理**（[▶ 16:35](https://youtu.be/3EQ4xTacJuQ?t=995)）：

| 密度 | 意思 | 量綱 | 關係 |
|---|---|---|---|
| 體電荷密度 $\rho$ | 每單位體積的電荷（最有直觀感覺） | 電荷 / 長度³ | — |
| 面電荷密度 $\sigma$ | 每單位面積的電荷 | 電荷 / 長度² | $\sigma = \rho\,\Delta h$ |
| 線電荷密度 $\lambda$ | 每單位長度的電荷 | 電荷 / 長度 | $\lambda = \sigma\,\Delta l_\perp$ |

量綱上也配合得正好。在方法二的積分裡，對應的替換是 $\rho\,d^3 r' \to \sigma\,dA' \to \lambda\,dl'$。

【課本補充】Griffiths §2.1.4（p. 63）Eq. (2.6)–(2.8) 分別寫出線電荷、面電荷、體電荷的電場積分式，對應 $dq \to \lambda\,dl' \sim \sigma\,da' \sim \rho\,d\tau'$。

---

## 3. 六種表述就是六種解題方法

[▶ 17:05](https://youtu.be/3EQ4xTacJuQ?t=1025)

上週一口氣把靜電學理論基礎的**六種說法**講完：同一個內容，有六種不同的表述方式。**這六種表述也是六種求解靜電學問題的方法（途徑）**（[▶ 17:36](https://youtu.be/3EQ4xTacJuQ?t=1056)）。

- 方法一（庫侖定律 + 疊加）超級簡單，是高中程度的物理，「大學物理不講，講了以後會很丟臉」。
- 所以例題從**方法二**開始：直接用表述二的積分式算電場。

靜電學的例題大概要講四五個、五六個。

---

## 4. 例題一：有限長均勻帶電直線（Griffiths Ex. 2.2）

[▶ 18:06](https://youtu.be/3EQ4xTacJuQ?t=1086)

> **題目**：一條長度 $2L$ 的直線段，上面均勻布滿靜電荷，線電荷密度 $\lambda$。用方法二計算 P 點的靜電場（方向和強度）。P 點在線段中點的垂直線上，到中點的垂直距離是 $s$（[▶ 18:36](https://youtu.be/3EQ4xTacJuQ?t=1116)）。

**為什麼只算中垂線上的點**（[▶ 19:08](https://youtu.be/3EQ4xTacJuQ?t=1148)）：問題相對於中心點左右對稱，只有和中心點在同一條垂直線上的點，計算才比較簡單；其他點會變得很難。這題遇到的是線電荷密度，要先懂從體到面到線的過程（[▶ 19:38](https://youtu.be/3EQ4xTacJuQ?t=1178)）。

### Step 1：選座標、用對稱性

[▶ 20:10](https://youtu.be/3EQ4xTacJuQ?t=1210)

- 除了左右對稱，繞著線段轉圈也有對稱性：**軸對稱**（圓柱對稱）。所以選**三維圓柱座標**：原點在中心點，線段方向是 $z$ 軸，$xy$ 平面用平面極座標 $\left(s, \phi\right)$（[▶ 20:41](https://youtu.be/3EQ4xTacJuQ?t=1241)）。
- **注意**（[▶ 21:12](https://youtu.be/3EQ4xTacJuQ?t=1272)、[▶ 21:44](https://youtu.be/3EQ4xTacJuQ?t=1304)）：$s$ 不是那個點到**原點**的距離，而是到 **$z$ 軸的垂直距離**——這是圓柱座標中 $s$ 的定義。老師說錯馬上修正。
- **方向**：圓柱對稱 → P 點的電場方向一定是 $\vec{e}_s$，不可能有其他方向（[▶ 22:17](https://youtu.be/3EQ4xTacJuQ?t=1337)）。
- **大小**：原本是 $\left(s, \phi, z\right)$ 的函數，但由於對稱性，只跟 $s$ 有關（[▶ 22:48](https://youtu.be/3EQ4xTacJuQ?t=1368)）。

### Step 2：寫下積分

[▶ 22:48](https://youtu.be/3EQ4xTacJuQ?t=1368)

- $\rho\,d^3 r'$ 換成 $\lambda\,dl' = \lambda\,dz'$，從線的尾積到頭。
- 場點 $\vec{r}$ 在 P；源點 $\vec{r}\,'$ 在線上某處；相對位置向量 $\vec{\mathscr{r}} = \vec{r} - \vec{r}\,'$（黃色箭頭），積分過程中 $\vec{r}\,'$ 一直在變，所以 $\vec{\mathscr{r}}$ 也一直在變（[▶ 23:19](https://youtu.be/3EQ4xTacJuQ?t=1399)、[▶ 23:51](https://youtu.be/3EQ4xTacJuQ?t=1431)）。
- 方向已知是 $\vec{e}_s$，單位向量直接拉出來，裡面就是純量（[▶ 24:23](https://youtu.be/3EQ4xTacJuQ?t=1463)）。
- 左右對稱，**積右半再乘 2**；$\lambda$ 是常數拿出來。
- 對稱兩點的源在 P 點產生的電場，$z$ 分量互相抵消，只剩 $\vec{e}_s$ 分量，所以要乘上 $\cos\theta$（[▶ 24:54](https://youtu.be/3EQ4xTacJuQ?t=1494)）。這個 $\theta$ 是 $\vec{\mathscr{r}}$ 和 $\vec{e}_s$ 的夾角，**不要和圓柱座標的 $\phi$ 搞混**（[▶ 25:26](https://youtu.be/3EQ4xTacJuQ?t=1526)）。

$$
\mathscr{r}^2 = s^2 + z'^2,\qquad \cos\theta = \frac{s}{\sqrt{s^2 + z'^2}}
$$

$$
\vec{E} = \frac{1}{4\pi\epsilon_0}\left(2\lambda\int_0^L\frac{1}{s^2 + z'^2}\cdot\frac{s}{\sqrt{s^2 + z'^2}}dz'\right)\vec{e}_s = \frac{2\lambda s}{4\pi\epsilon_0}\left(\int_0^L\frac{dz'}{\left(s^2 + z'^2\right)^{3/2}}\right)\vec{e}_s
$$

$s$ 在積分過程中是常數，拿出去。整個積分過程中 $\vec{e}_s$ 是常向量，方向不變，所以積分範圍只到它前面（[▶ 25:57](https://youtu.be/3EQ4xTacJuQ?t=1557)）。

### Step 3：變數變換做積分

[▶ 25:57](https://youtu.be/3EQ4xTacJuQ?t=1557)

令 $z' = s\tan\theta$（$\theta$ 就是圖中那個角），$dz' = s\sec^2\theta\,d\theta$，$\left(s^2 + z'^2\right)^{3/2} = s^3\sec^3\theta$：

$$
\int_0^L\frac{dz'}{\left(s^2 + z'^2\right)^{3/2}} = \frac{1}{s^2}\int_0^{\theta_L}\cos\theta\,d\theta = \frac{\sin\theta_L}{s^2}
$$

- 分母 $s$ 三次方、分子 $s$ 一次方再一次方，分母剩 $s$ 的一次方；$\sec^2$ 和 $\sec^3$ 消掉剩 $\sec$ 在分母，就是 $\cos$ 在分子；積分得 $\sin$，上限減下限（[▶ 26:28](https://youtu.be/3EQ4xTacJuQ?t=1588)）。
- 下限 $\theta = 0$，上限 $\theta_L$ 是端點對應的角：$\sin\theta_L = \dfrac{L}{\sqrt{s^2 + L^2}}$（[▶ 26:59](https://youtu.be/3EQ4xTacJuQ?t=1619)）。

> **答案**
> $$
> \vec{E}\left(\text{P}\right) = \frac{1}{4\pi\epsilon_0}\frac{2\lambda L}{s\sqrt{s^2 + L^2}}\,\vec{e}_s
> $$

【口頭】老師板書一度把方向寫成 $\vec{e}_z$，下一節開頭更正：「是 $\vec{e}_s$，$\vec{e}_z$ 的話就錯掉了。」（[▶ 31:15](https://youtu.be/3EQ4xTacJuQ?t=1875)）大家可以檢查量綱（[▶ 26:59](https://youtu.be/3EQ4xTacJuQ?t=1619)）。

### Step 4：兩個極限

[▶ 27:29](https://youtu.be/3EQ4xTacJuQ?t=1649)

**極限一：$s\to+\infty$**（$s \gg L$，P 點離得很遠很遠）（[▶ 31:46](https://youtu.be/3EQ4xTacJuQ?t=1906)）。根號裡 $L^2$ 相對於 $s^2$ 可以忽略，$\sqrt{s^2 + L^2}\to s$：

$$
\vec{E}\to\frac{1}{4\pi\epsilon_0}\frac{2\lambda L}{s^2}\,\vec{e}_s
$$

合不合理？請大家想想看（[▶ 32:17](https://youtu.be/3EQ4xTacJuQ?t=1937)）。

> 以下**不是逐字稿內容**，是推論的解讀：$2\lambda L$ 正是線段的總電荷 $q$。離得很遠時，線段看起來像一個點電荷，電場是 $\dfrac{1}{4\pi\epsilon_0}\dfrac{q}{s^2}$，合理。

**極限二：$L\to+\infty$**（$L \gg s$，無限長直線）（[▶ 32:48](https://youtu.be/3EQ4xTacJuQ?t=1968)）。根號裡 $s^2$ 可以忽略，$\sqrt{s^2 + L^2}\to L$，$L$ 消掉（[▶ 33:19](https://youtu.be/3EQ4xTacJuQ?t=1999)）：

$$
\vec{E}\to\frac{1}{4\pi\epsilon_0}\frac{2\lambda}{s}\,\vec{e}_s = \frac{\lambda}{2\pi\epsilon_0 s}\,\vec{e}_s
$$

這就是**無限長均勻帶電直線**的電場，接下來還會再講。

### Step 5：養成好習慣——檢查旋度

[▶ 33:50](https://youtu.be/3EQ4xTacJuQ?t=2030)

> 算出來的如果真的是靜電場，**它的旋度應該是 0**。驗算一下；不要算出一個旋度不等於零的東西，然後說「我靜電場算出來了」，那是胡說八道。驗算交給大家當習題（[▶ 34:20](https://youtu.be/3EQ4xTacJuQ?t=2060)）。

**伏筆：方法五**（[▶ 34:20](https://youtu.be/3EQ4xTacJuQ?t=2060)）：$L\to\infty$ 的極限仍是靜電場，旋度為 0，所以應該是某個**靜電位**的負梯度；由對稱性，靜電位只跟 $s$ 有關。用圓柱座標的梯度公式只剩 $-\dfrac{\partial V}{\partial s}\vec{e}_s$（[▶ 34:52](https://youtu.be/3EQ4xTacJuQ?t=2092)）。什麼函數對 $s$ 偏微分會是 $1/s$？應該是 $\log$。接下來會用**方法五**（第五種表述）重新算這題。

> 以下**不是逐字稿內容**，是補完的一步：$-\dfrac{\partial V}{\partial s} = \dfrac{\lambda}{2\pi\epsilon_0 s}$ ⇒ $V\left(s\right) = -\dfrac{\lambda}{2\pi\epsilon_0}\ln s + \text{常數}$。

【課本補充】Griffiths Example 2.2（pp. 64–65）就是這題（課本把距離記為 $z$），結果 $E = \dfrac{1}{4\pi\epsilon_0}\dfrac{2\lambda L}{z\sqrt{z^2 + L^2}}$，並同樣檢查 $z \gg L$（點電荷）與 $L\to\infty$（Eq. (2.9) 無限長直線）兩個極限。

---

## 5. 例題二：均勻帶電圓環的軸上電場（Griffiths Prob. 2.5）

[▶ 37:04](https://youtu.be/3EQ4xTacJuQ?t=2224)

> **題目**：一條細絲彎成半徑 $r$ 的圓環，平躺在 $xy$ 平面中，均勻布滿線電荷，線電荷密度 $\lambda$（只有線，沒有面）（[▶ 37:35](https://youtu.be/3EQ4xTacJuQ?t=2255)）。計算通過圓心、垂直 $xy$ 平面的**中軸線**上某點 P 的靜電場（方向和強度）（[▶ 38:05](https://youtu.be/3EQ4xTacJuQ?t=2285)）。

### Step 1：選座標、用對稱性

[▶ 38:05](https://youtu.be/3EQ4xTacJuQ?t=2285)

- 這題**沒有球對稱，但有圓柱對稱**。座標原點放在圓環中心，整個問題有繞 $z$ 軸打轉的對稱性，選**三維圓柱座標**（[▶ 38:36](https://youtu.be/3EQ4xTacJuQ?t=2316)、[▶ 39:09](https://youtu.be/3EQ4xTacJuQ?t=2349)）。$\phi$ 角繞 $z$ 軸打轉（老師提醒不要和半徑 $r$ 搞混）。
- 只算對稱軸上的點；偏離對稱軸計算非常難（[▶ 39:39](https://youtu.be/3EQ4xTacJuQ?t=2379)）。
- **方向**（[▶ 40:40](https://youtu.be/3EQ4xTacJuQ?t=2440)、[▶ 41:11](https://youtu.be/3EQ4xTacJuQ?t=2471)）：積分沿著圓環做。對徑的兩點上的電荷在 P 點產生的電場，**平行 $xy$ 平面的分量會對消**，只剩 $z$ 分量。所以方向一定沿 $\vec{e}_z$。
- **大小**：由對稱性只是 $z$ 的函數，不會是 $s$、$\phi$ 的函數（[▶ 41:43](https://youtu.be/3EQ4xTacJuQ?t=2503)）。

### Step 2：寫下積分

[▶ 41:43](https://youtu.be/3EQ4xTacJuQ?t=2503)

- $\rho\,d^3 r'$ 換成 $\lambda\,dl'$；$\lambda$ 是常數拿出來（[▶ 42:47](https://youtu.be/3EQ4xTacJuQ?t=2567)）。
- 圓柱座標中，$dl' = s\,d\phi'$（短短圓弧的長度 = 夾角 × 半徑），而這裡 $s = r$ 是常數（[▶ 43:17](https://youtu.be/3EQ4xTacJuQ?t=2597)）。$\phi'$ 從 0 積到 $2\pi$。
- 距離：源點、圓心、P 點構成直角三角形，兩股是半徑 $r$ 和 $z$，所以 $\mathscr{r}^2 = r^2 + z^2$，都是常數（[▶ 43:48](https://youtu.be/3EQ4xTacJuQ?t=2628)、[▶ 44:20](https://youtu.be/3EQ4xTacJuQ?t=2660)）。
- $\vec{e}_z$ 是常向量，積分範圍只到它前面（[▶ 42:13](https://youtu.be/3EQ4xTacJuQ?t=2533)）。
- **要乘 $\cos\theta$**：只取 $z$ 分量，$\theta$ 是 $\vec{\mathscr{r}}$ 和 $z$ 軸的夾角，$\cos\theta = \dfrac{z}{\sqrt{r^2 + z^2}}$。

$$
\vec{E}\left(\text{P}\right) = \frac{1}{4\pi\epsilon_0}\left(\int_0^{2\pi}\frac{\lambda\,r\,d\phi'}{r^2 + z^2}\cdot\frac{z}{\sqrt{r^2 + z^2}}\right)\vec{e}_z
$$

### Step 3：積分

[▶ 44:50](https://youtu.be/3EQ4xTacJuQ?t=2690)

積分過程中只有 $\phi'$ 在變，其他都是常數，「這個積分太簡單了，大請客」，直接得 $2\pi$（[▶ 45:21](https://youtu.be/3EQ4xTacJuQ?t=2721)）：

> **答案**（含 $\cos\theta$ 因子）
> $$
> \vec{E}\left(\text{P}\right) = \frac{1}{4\pi\epsilon_0}\frac{\left(2\pi r\lambda\right)z}{\left(r^2 + z^2\right)^{3/2}}\,\vec{e}_z = \frac{\lambda\,r\,z}{2\epsilon_0\left(r^2 + z^2\right)^{3/2}}\,\vec{e}_z
> $$

`⚠️ 課堂板書漏了 cos θ`：老師課堂上 Step 2 沒乘 $\cos\theta$，得到 $\vec{E} = \dfrac{\lambda r}{2\epsilon_0\left(r^2 + z^2\right)}\vec{e}_z$（[▶ 45:21](https://youtu.be/3EQ4xTacJuQ?t=2721)）。做完例題三後老師自己發現：「我明明有說過這一點跟這一點的源，在這一點上的靜電場 $xy$ 分量會消掉，只剩 $z$ 分量，所以應該要多乘上一個 $\cos\theta$ 的因子」（[▶ 58:30](https://youtu.be/3EQ4xTacJuQ?t=3510)），並說下節課開始先更正。上面答案是補上 $\cos\theta$ 的結果。

> 以下**不是逐字稿內容**：補上 $\cos\theta$ 的答案依推導寫出，與 Griffiths Problem 2.5 的標準答案一致；老師在下一集（第 023 集）開頭的更正版本請以該集為準。

**方向**（[▶ 45:51](https://youtu.be/3EQ4xTacJuQ?t=2751)）：題目沒說 $\lambda$ 一定大於 0。$\lambda < 0$ 時（且 $z > 0$）電場方向是 $-\vec{e}_z$，不一定往上。

### Step 4：好習慣與兩個極限

[▶ 47:56](https://youtu.be/3EQ4xTacJuQ?t=2876)

- 一樣養成好習慣：這是靜電場，驗算它的旋度是不是 0，「不是 0 的話就有鬼」。
- 老師課堂上用（漏了 $\cos\theta$ 的）結果檢查兩個極限：

| 極限 | 課堂板書（漏 $\cos\theta$） | 補上 $\cos\theta$ 後 |
|---|---|---|
| $z$、$\lambda$ 固定，$r\to+\infty$（[▶ 48:26](https://youtu.be/3EQ4xTacJuQ?t=2906)、[▶ 49:01](https://youtu.be/3EQ4xTacJuQ?t=2941)） | $\dfrac{\lambda}{2\epsilon_0 r}\to 0$ | $\dfrac{\lambda z}{2\epsilon_0 r^2}\to 0$ |
| $\lambda$、$r$ 固定，$z\to+\infty$（[▶ 49:33](https://youtu.be/3EQ4xTacJuQ?t=2973)） | $\dfrac{\lambda r}{2\epsilon_0 z^2}$ | $\dfrac{\lambda r}{2\epsilon_0 z^2} = \dfrac{1}{4\pi\epsilon_0}\dfrac{2\pi r\lambda}{z^2}$ |

老師請大家想想這兩個結果合不合理，「尤其是 $z\to\infty$ 這個極限」。

> 以下**不是逐字稿內容**，是推論的解讀：$z\to\infty$ 時兩個版本剛好一樣（$\cos\theta\to 1$），都是總電荷 $q = 2\pi r\lambda$ 的點電荷電場，合理。$r\to\infty$ 時圓環的電荷離 P 點越來越遠，電場趨近 0，也合理。

---

## 6. 例題三：均勻帶電圓盤的軸上電場（Griffiths Prob. 2.6）

[▶ 51:26](https://youtu.be/3EQ4xTacJuQ?t=3086)

> **題目**：一個沒有厚度的圓盤，半徑 $R$，上面均勻布滿靜電荷，面電荷密度 $\sigma$。圓盤和例題二密切相關，現在有面積但沒有厚度。計算垂直圓面、通過圓心的軸線（$z$ 軸）上距離 $z$ 的 P 點的靜電場（大小和方向）（[▶ 51:56](https://youtu.be/3EQ4xTacJuQ?t=3116)）。

### Step 1：聰明的做法——用例題二疊加

[▶ 52:26](https://youtu.be/3EQ4xTacJuQ?t=3146)

用方法二直接做積分，但**不需要重新算一遍**：

- 靜電學的理論（整個電磁學的理論）是**可線性疊加**的。
- 圓盤可以看成從半徑 0 到半徑 $R$ 的一圈一圈**同心圓環**組合而成（[▶ 52:56](https://youtu.be/3EQ4xTacJuQ?t=3176)）。
- 從上往下俯瞰，取其中一個半徑 $r$、寬度 $dr$ 的無限細圓環（[▶ 53:27](https://youtu.be/3EQ4xTacJuQ?t=3207)）。

### Step 2：這個圓環的線電荷密度是多少

[▶ 54:30](https://youtu.be/3EQ4xTacJuQ?t=3270)

要套例題二的公式，例題二中的 $\lambda$ 在這裡是誰？這就要看懂不懂面電荷密度和線電荷密度的關係（第 2 節）（[▶ 55:05](https://youtu.be/3EQ4xTacJuQ?t=3305)）：

$$
\lambda = \sigma\,dr
$$

### Step 3：疊加（積分）

[▶ 55:39](https://youtu.be/3EQ4xTacJuQ?t=3339)

半徑 $r$、寬 $dr$ 的圓環在 P 點的電場，用例題二的結果把 $\lambda$ 換成 $\sigma\,dr$。可線性疊加，P 點的電場是半徑從 0 連續分佈到 $R$ 的無限多個同心圓環的電場的疊加——不能用求和符號，要用**對 $r$ 積分**，範圍 0 到 $R$（[▶ 56:12](https://youtu.be/3EQ4xTacJuQ?t=3372)）。$\sigma$ 是常數，$\vec{e}_z$ 是常向量（[▶ 57:00](https://youtu.be/3EQ4xTacJuQ?t=3420)）。

**課堂上的計算**（用漏了 $\cos\theta$ 的例題二結果）（[▶ 57:30](https://youtu.be/3EQ4xTacJuQ?t=3450)）：

$$
\vec{E} = \frac{\sigma}{2\epsilon_0}\left(\int_0^R\frac{r\,dr}{r^2 + z^2}\right)\vec{e}_z = \frac{\sigma}{4\epsilon_0}\ln\frac{R^2 + z^2}{z^2}\,\vec{e}_z\qquad\text{（課堂板書，有誤）}
$$

老師看了答案，說「有一個地方算錯，大家都沒有看到」（[▶ 58:00](https://youtu.be/3EQ4xTacJuQ?t=3480)）：原因就是回頭看例題二少乘了 $\cos\theta$ 因子（[▶ 58:30](https://youtu.be/3EQ4xTacJuQ?t=3510)）。下課休息十分鐘，下節課開始先更正這裡和例題二，再繼續講（[▶ 59:02](https://youtu.be/3EQ4xTacJuQ?t=3542)）。

> 以下**不是逐字稿內容**，是用補上 $\cos\theta$ 的例題二結果重算（$z > 0$）：
> $$
> \vec{E} = \frac{\sigma z}{2\epsilon_0}\left(\int_0^R\frac{r\,dr}{\left(r^2 + z^2\right)^{3/2}}\right)\vec{e}_z = \frac{\sigma z}{2\epsilon_0}\left[-\frac{1}{\sqrt{r^2 + z^2}}\right]_0^R\vec{e}_z = \frac{\sigma}{2\epsilon_0}\left(1 - \frac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z
> $$
> 檢查：$R\to\infty$（無限大平面）得 $\dfrac{\sigma}{2\epsilon_0}\vec{e}_z$，與 $z$ 無關；$z \gg R$ 時 $1 - \dfrac{z}{\sqrt{R^2 + z^2}} \approx \dfrac{R^2}{2z^2}$，得 $\dfrac{1}{4\pi\epsilon_0}\dfrac{\pi R^2\sigma}{z^2}$，是總電荷 $\pi R^2\sigma$ 的點電荷電場。與 Griffiths Problem 2.6 及第 [023](023-electrostatics-examples-4-5.md) 集開場（`00:00–06:41`）老師的紅筆更正版本完全一致。

---

## 7. 一頁速查表

### 解題工具（方法二：直接積分）

| 步驟 | 做法 |
|---|---|
| 1. 選座標 | 依對稱性：軸對稱 → 圓柱座標（$s$ 是到 $z$ 軸的垂直距離，不是到原點） |
| 2. 定方向 | 對稱的兩個源點的電場，垂直分量對消 → 方向直接拉出積分外 |
| 3. 只取一個分量 | 記得乘 $\cos\theta$（$\vec{\mathscr{r}}$ 與所求方向的夾角）——例題二課堂上就是漏了這個 |
| 4. 換密度 | $\rho\,d^3 r' \to \sigma\,dA' \to \lambda\,dl'$ |
| 5. 利用疊加 | 已知小元件的結果，積分疊加（圓盤 = 同心圓環，$\lambda = \sigma\,dr$） |
| 6. 驗算 | 旋度是否為 0；量綱；兩個極限（遠處 → 點電荷；無限大 → 已知結果） |

### 電荷密度

$\sigma = \rho\,\Delta h$（把厚度捏成 $0^+$，電荷不跑掉）；$\lambda = \sigma\,\Delta l_\perp$。量綱：電荷/長度³、/長度²、/長度。

### 三題答案（補上 $\cos\theta$）

| 例題 | 電場 | 極限 |
|---|---|---|
| 一：線段 $2L$，中垂線距離 $s$ | $\dfrac{1}{4\pi\epsilon_0}\dfrac{2\lambda L}{s\sqrt{s^2 + L^2}}\vec{e}_s$ | $s \gg L$：點電荷 $2\lambda L$；$L\to\infty$：$\dfrac{\lambda}{2\pi\epsilon_0 s}\vec{e}_s$ |
| 二：圓環半徑 $r$，軸上 $z$ | $\dfrac{1}{4\pi\epsilon_0}\dfrac{2\pi r\lambda\,z}{\left(r^2 + z^2\right)^{3/2}}\vec{e}_z$ | $z \gg r$：點電荷 $2\pi r\lambda$ |
| 三：圓盤半徑 $R$，軸上 $z$ | $\dfrac{\sigma}{2\epsilon_0}\left(1 - \dfrac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z$ | $R\to\infty$：$\dfrac{\sigma}{2\epsilon_0}$；$z \gg R$：點電荷 $\pi R^2\sigma$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 例題二、三漏乘 $\cos\theta$ 的更正 | 第 023 集開頭 |
| 無限長直線的電場；用方法五（靜電位）重算 | 第 023 集起的例題 |
| 面電荷密度 $\sigma$ | 無限大帶電平面、導體表面電荷、邊界條件 |

---

## 附：本集一句話總結

> **面、線電荷密度是把體積元捏扁時電荷不跑掉得到的有限值；用方法二直接積分算電場時，先用對稱性定方向、記得只取一個分量要乘 $\cos\theta$，複雜的形狀用簡單結果疊加，最後一定要檢查旋度和極限。**

*筆記依據中興大學物理系「電磁學（一）」8-1 錄影逐字稿（whisper large-v3-turbo，59:18）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.1.4、Example 2.2、Problems 2.5–2.6 整理。*
