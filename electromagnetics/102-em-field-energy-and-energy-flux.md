---
course: 電磁學（三）（中興大學物理系）
episode: 102
lecture: 電磁學（三）1-2 電磁場的能量和能量流
date: 2021-09-29（YouTube 上傳日）
video: https://youtu.be/MsfaiLNKNiQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.1.2 Poynting's Theorem（pp. 357–360，Eqs. 8.5–8.12）、Example 8.1（pp. 359–360）（PDF pp. 376–379）
---

# 第 102 集 · 電磁學（三）1-2：電磁場的能量和能量流——四大守恆律與對稱性、由能量守恆推導 Poynting 定理、能流密度向量（Poynting 向量）、最簡單介質的替換規則、靜場也有能量流：載流導線的例題 [▶ 影片](https://youtu.be/MsfaiLNKNiQ)

← 上一集：[101（電磁學（三）開場白）](101-em3-introduction-and-maxwell-uniqueness.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[103（電磁場的動量和動量流）](103-em-field-momentum-and-momentum-flux.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 102 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）。另：本集 `16:06` 字幕講者自稱「對我林立來講」。
> **來源**：YouTube 錄影逐字稿（37:08，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.1.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚的地方；同時列進筆記最後的「⚠️ 待確認清單」

> ⚠️ 逐字稿缺字（整集通用）：「時變」→ 石變／实变／十遍；「靜場」→ 进场；「時間平移不變」→ 时间平易不变；「各向同性」→ 各项同性／各项通性；「基本公設」→ 基本公社；「原點」→ 远点；「角動量」→ 脚动量；「拉氏力學」→ 拉式力学；「不迷信」→ 不明信；「電磁場」→ 电子场（05:09）；「趨近於零」→ 趋近于临正；「微分」→ 未分；「勞侖茲力」→ 罗伦兹力；「跟 $\vec{v}$ 取內積」→ 跟V一曲内积；「$\vec{J}$」→ GA；「消掉」→ 烧掉；「$\epsilon_0$、$\epsilon$」→ Y0、y、Y；「電磁學（一）」→ 电词学一；「$\nabla\times\vec{E}$」→ Pro1；「$\partial\vec{B}/\partial t$」→ Pascial B Pascial T；「後見之明」→ 后见之名；「推導」→ 吹导／吹到／推到；「檢討」→ 监讨；「質子」→ 直子；「反微中子」→ 反围中子；「微中子」→ 围中子；「能量動量不守恆」→ 能量动量不少（14:33）；「居里夫人」→ 菊里夫人；「大牌」→ 大台；「Pauli」→ Polly／抛理；「Wolfgang」→ 乌弗康；「餿主意」→ 搜主意；「第一把交椅」→ 第一把交易；「吳健雄」→ 吴建雄；「李、楊」→ 李扬；「弱交互作用宇稱不守恆」→ 若交付作用 守征性不守恒；「性別歧視」→ 性别启示；「正功」→ 正攻；「量綱」→ 量刚；「Poynting 向量」→ 波印停／拖映停／波音频／Pointing／Fointing 向量；「表達式」→ 调查式；「習題」→ 洗题；「卡氏圓柱座標」→ 三雷圆柱坐标系（推定）；「正圓」→ 正元；「$\sigma_c$」→ sigma c；「靜電場」→ 静电厂；「歐姆定律」→ 欧米定律（講者先口誤說庫侖定律，自己改口）；「徑向」→ 近向；「$-\vec{e}_s$」→ 负ES。整集無靜音幻覺字幕。

> 電磁學（三）第一週第二堂。時變場（包含靜場）中，儲存在電磁場中的能量要重新推導，出發點是**孤立系統能量守恆**。先複習四大守恆律與背後的不變性（時間平移→能量、空間平移→動量、空間轉動→角動量、規範不變→電荷），「物理系的人很相信守恆定律，但不迷信」。把電磁場選為系統、點電荷（抹開成電荷分布）當外界：$P = \int\vec{E}\cdot\vec{J}\,d\tau$，代 Maxwell 修正後的安培定律、乘積法則、法拉第定律，得 $P = -\frac{dU_{EM}}{dt} - \oint\vec{S}\cdot d\vec{a}$，$U_{EM} = \frac{1}{2}\int\left(\epsilon_0E^2 + \frac{1}{\mu_0}B^2\right)d\tau$。多出來的那一項不是能量不守恆，而是**能量流出去**——打岔講中子衰變與微中子的故事（包立 vs 居里夫人），以及吳健雄驗證李、楊的宇稱不守恆。$\vec{S} = \frac{1}{\mu_0}\vec{E}\times\vec{B}$ 是**能流密度向量（Poynting 向量）**，量綱＝能量／（面積·時間）＝能量密度×速度。最簡單介質中把 $\mu_0 \to \mu$、$\epsilon_0 \to \epsilon$ 即可；本課程之後談介質一律只談線性、均勻、各向同性。最後強調很多人忽略的事：**靜場也有 Poynting 向量**——單一靜止點電荷 $\vec{B} = \vec{0}$ 所以 $\vec{S} = \vec{0}$；但載流的圓柱導線既有 $\vec{E}$ 又有 $\vec{B}$，$\vec{S}$ 徑向指向軸線，從表面流進的功率恰好等於 $I\,\Delta V$，能量最終來自發電廠。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 四大守恆律與背後的不變性](#1-四大守恆律與背後的不變性)
- [2. 由能量守恆推導 Poynting 定理](#2-由能量守恆推導-poynting-定理)
- [3. 打岔：中子衰變、微中子與吳健雄](#3-打岔中子衰變微中子與吳健雄)
- [4. 重新詮釋：能流密度向量（Poynting 向量）](#4-重新詮釋能流密度向量poynting-向量)
- [5. 最簡單介質中的結果與替換規則](#5-最簡單介質中的結果與替換規則)
- [6. 靜場也有能量流：載流導線的例題](#6-靜場也有能量流載流導線的例題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 守恆律與不變性 | [▶ 00:30](https://youtu.be/MsfaiLNKNiQ?t=30) | — |
| 推導 Poynting 定理 | [▶ 05:09](https://youtu.be/MsfaiLNKNiQ?t=309) | Eqs. 8.5–8.9（pp. 357–358） |
| 打岔：中子衰變 | [▶ 14:02](https://youtu.be/MsfaiLNKNiQ?t=842) | — |
| Poynting 向量、量綱 | [▶ 19:15](https://youtu.be/MsfaiLNKNiQ?t=1155) | Eqs. 8.10–8.12（pp. 358–359） |
| 最簡單介質 | [▶ 23:58](https://youtu.be/MsfaiLNKNiQ?t=1438) | — |
| 靜場的能量流、導線例題 | [▶ 28:04](https://youtu.be/MsfaiLNKNiQ?t=1684) | Ex. 8.1（pp. 359–360） |

---

## 1. 四大守恆律與背後的不變性

[▶ 00:00](https://youtu.be/MsfaiLNKNiQ?t=0)

電磁場中儲存有能量，不奇怪——講靜電、靜磁時都見識過（第 100 集的 $\frac{1}{2\mu_0}\int B^2\,d\tau$）。現在可能是**時變**場（包含靜場），所以要重新推導儲存在電磁場中的能量形式；出發點是**全宇宙能量守恆**，也就是孤立系統能量守恆（[▶ 00:00](https://youtu.be/MsfaiLNKNiQ?t=0)、[▶ 00:30](https://youtu.be/MsfaiLNKNiQ?t=30)）。

**複習：四大守恆律**（[▶ 01:00](https://youtu.be/MsfaiLNKNiQ?t=60)–[▶ 02:03](https://youtu.be/MsfaiLNKNiQ?t=123)）：每一條守恆律背後都有一個不變性（對稱性）支持它。

| 孤立系統守恆律 | 背後的不變性 | 別名 |
|---|---|---|
| 能量守恆 | 時間平移不變性 | 時間的均勻性 |
| 動量守恆 | 空間平移不變性 | 空間的均勻性 |
| 角動量守恆 | 空間轉動不變性 | 空間的各向同性 |
| 電荷守恆 | 規範不變性 | 規範對稱性（電磁學（三）講到電磁輻射時詳細講） |

**相信但不迷信**（[▶ 02:03](https://youtu.be/MsfaiLNKNiQ?t=123)–[▶ 05:09](https://youtu.be/MsfaiLNKNiQ?t=309)）：

- 一旦懷疑某條守恆律，就該回頭檢討背後支持它的不變性有沒有問題。時間平移、空間平移、空間轉動不變都是**基本公設**，沒辦法證明，但一樣可以檢討它合不合理。
- 【口頭】「物理系的人很相信那些守恆定律，但不迷信，凡事講個道理。」
- **時間平移不變**是什麼：觀察物理現象先選一個慣性系，有時間、空間座標。時間軸的原點可以任意選——上午九點當 $t = 0$ 也行，下午三點也行——觀察同一個物理現象得到的結論，不會因為原點選得不同而不同。不能證明，但合理，所以相信。
- 在理論力學（一）從時間平移不變推導過孤立系統能量守恆（推導過兩次，第二次在拉氏力學架構下），也從空間平移、轉動不變推導出動量、角動量守恆。檢討了不變性沒問題，又能推導出守恆律，當然相信它。

---

## 2. 由能量守恆推導 Poynting 定理

[▶ 05:09](https://youtu.be/MsfaiLNKNiQ?t=309)

**Step 0：選系統**（[▶ 05:09](https://youtu.be/MsfaiLNKNiQ?t=309)–[▶ 06:19](https://youtu.be/MsfaiLNKNiQ?t=379)）：孤立系統能量守恆說，外界對系統做的功＝系統能量的變化；反過來，系統對外界做的功 $= -\Delta U$。考慮一個帶電量 $q$ 的點電荷在電磁場中運動，**把電磁場選為系統，點電荷看成外界**：

$$
W_{EM \to q} = -\Delta U_{EM}
$$

**Step 1：功率**（[▶ 06:19](https://youtu.be/MsfaiLNKNiQ?t=379)–[▶ 07:22](https://youtu.be/MsfaiLNKNiQ?t=442)）：取非常短的時段，兩邊除以 $\Delta t$、取 $\Delta t \to 0$ 的極限：

$$
P = -\frac{dU_{EM}}{dt}\qquad\text{（預期）}
$$

電磁場施加在點電荷上的力是勞侖茲力——電磁學理論基礎的第五個方程式。$\vec{v}$ 是那個時刻點電荷相對慣性系（通常是實驗室參考系）的瞬間速度：

$$
P = \vec{F}\cdot\vec{v} = q\left(\vec{E} + \vec{v}\times\vec{B}\right)\cdot\vec{v} = q\vec{E}\cdot\vec{v}
$$

磁力不做功，$\left(\vec{v}\times\vec{B}\right)\cdot\vec{v} = 0$。

**Step 2：電荷抹開**（[▶ 07:22](https://youtu.be/MsfaiLNKNiQ?t=442)–[▶ 08:53](https://youtu.be/MsfaiLNKNiQ?t=533)）：為了推導方便，把點電荷的電荷量瀰漫開來，變成一坨電荷密度分布。積分範圍 $\Omega$ 故意選得比 $\rho \neq 0$ 的區域大——超出的地方 $\rho = 0$，把一大堆零加進去沒關係：

$$
P = \int_\Omega\rho\vec{E}\cdot\vec{v}\,d\tau = \int_\Omega\vec{E}\cdot\vec{J}\,d\tau\qquad\left(\rho\vec{v} = \vec{J}\right)
$$

**Step 3：代 Maxwell 修正後的安培定律**（[▶ 08:53](https://youtu.be/MsfaiLNKNiQ?t=533)、[▶ 09:26](https://youtu.be/MsfaiLNKNiQ?t=566)）：Maxwell 方程第四式。（從這裡開始，括號裡的 $\left(x, y, z, t\right)$ 一律不寫，「懶人的符號」，節省黑板。）

$$
\vec{J} = \frac{1}{\mu_0}\nabla\times\vec{B} - \epsilon_0\frac{\partial\vec{E}}{\partial t}
\quad\Rightarrow\quad
\vec{E}\cdot\vec{J} = \frac{1}{\mu_0}\vec{E}\cdot\left(\nabla\times\vec{B}\right) - \epsilon_0\vec{E}\cdot\frac{\partial\vec{E}}{\partial t}
$$

**Step 4：乘積法則＋法拉第定律**（[▶ 09:26](https://youtu.be/MsfaiLNKNiQ?t=566)–[▶ 10:28](https://youtu.be/MsfaiLNKNiQ?t=628)）：電磁學（一）前五週講數學工具時證明過

$$
\vec{E}\cdot\left(\nabla\times\vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{E}\right) - \nabla\cdot\left(\vec{E}\times\vec{B}\right)
$$

再代法拉第定律 $\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$，兩項變三項：

$$
\vec{E}\cdot\vec{J} = -\frac{1}{\mu_0}\vec{B}\cdot\frac{\partial\vec{B}}{\partial t} - \epsilon_0\vec{E}\cdot\frac{\partial\vec{E}}{\partial t} - \frac{1}{\mu_0}\nabla\cdot\left(\vec{E}\times\vec{B}\right)
$$

**Step 5：湊成能量密度**（[▶ 10:28](https://youtu.be/MsfaiLNKNiQ?t=628)–[▶ 12:29](https://youtu.be/MsfaiLNKNiQ?t=749)）：為什麼把前兩項湊在一起？「因為我有後見之明」，知道它們加起來是電磁場的能量密度。$\vec{B}\cdot\frac{\partial\vec{B}}{\partial t} = \frac{1}{2}\frac{\partial}{\partial t}B^2$、$\vec{E}\cdot\frac{\partial\vec{E}}{\partial t} = \frac{1}{2}\frac{\partial}{\partial t}E^2$；$\partial_t$ 拉到積分外變成全微分：

$$
P = -\frac{d}{dt}\underbrace{\int_\Omega\frac{1}{2}\left(\epsilon_0E^2 + \frac{1}{\mu_0}B^2\right)d\tau}_{U_{EM}} - \frac{1}{\mu_0}\int_\Omega\nabla\cdot\left(\vec{E}\times\vec{B}\right)d\tau
$$

表達式很熟悉：靜電學得到的靜電場能量密度 $\frac{1}{2}\epsilon_0E^2$，靜磁學得到的 $\frac{1}{2\mu_0}B^2$，加在一起就是儲存在電磁場中的**能量密度**（每單位體積的能量）：

$$
u_{EM} = \frac{1}{2}\left(\epsilon_0E^2 + \frac{1}{\mu_0}B^2\right),\qquad U_{EM} = \int u_{EM}\,d\tau
$$

【口頭】「推導過程稍微長一點，不會太長，這節課還好；下節課大家要小心接招，下節課的數學才複雜。」

**Step 6：多出一項？**（[▶ 13:00](https://youtu.be/MsfaiLNKNiQ?t=780)、[▶ 13:31](https://youtu.be/MsfaiLNKNiQ?t=811)）：預期是 $P = -\frac{dU_{EM}}{dt}$，推導出來卻多出一項，好像不符合預期。是孤立系統能量守恆出錯了嗎？沒有——背後的時間平移不變性檢討過沒問題，所以不要隨便懷疑能量守恆定律。

---

## 3. 打岔：中子衰變、微中子與吳健雄

[▶ 14:02](https://youtu.be/MsfaiLNKNiQ?t=842)

【口頭】**中子衰變的故事**（[▶ 14:02](https://youtu.be/MsfaiLNKNiQ?t=842)–[▶ 17:39](https://youtu.be/MsfaiLNKNiQ?t=1059)）：

- 原子核裡的中子是穩定的，自由中子不穩定，會衰變成質子＋電子＋反微中子：$n \to p + e^- + \bar{\nu}_e$。
- 講者說：西元 1950 年代，物理學家研究中子衰變時事先不知道有微中子，儀器也沒預期要測它，所以發現衰變過程能量、動量不守恆，引起一陣恐慌與討論。
- 講者說：居里夫人（兩次諾貝爾獎，一次物理、一次化學）提出的解釋是：也許在弱交互作用的過程中能量、動量不守恆。
- 更優秀的 Wolfgang Pauli（包立）則認為能量、動量依然守恆，衰變產物還有一個沒被找到——後來命名為**微中子**；它和其他物質的交互作用非常微弱，儀器沒探測到，少掉它就顯得不守恆，找到後重新計算就守恆了。
- 講者評論：兩人都是諾貝爾獎級，「對我林立來講，他們之間仍然可以分高下」——這顯示包立過人的物理洞見；居里夫人的解釋「實在是餿主意」。並聲明這個批評沒有任何性別歧視。

> ⚠️ 待確認：講者把「提出弱作用過程能量不守恆」歸給居里夫人，並把時間說成 1950 年代。課本（Griffiths）沒有這段歷史，無法用 BRIEF 指定的來源查證；一般物理史的說法是：β 衰變能量危機在 1920–30 年代，提出能量可能不守恆的是波耳（Niels Bohr），包立在 1930 年提出微中子假說，自由中子衰變到 1950 年前後才觀測到。此處依逐字稿照錄，史實待查。

【口頭】**最了不起的女性實驗物理學家**（[▶ 17:39](https://youtu.be/MsfaiLNKNiQ?t=1059)–[▶ 18:43](https://youtu.be/MsfaiLNKNiQ?t=1123)）：講者心目中第一把交椅是**吳健雄**。李政道、楊振寧提出弱交互作用中**宇稱不守恆**的大膽假設（論文發表於 1956 年），需要實驗驗證；吳健雄當年 10 月開始做實驗，一直做到 1957 年 2 月前後正式發表結果，震驚整個物理界，1957 年 10 月諾貝爾物理獎立刻頒給李、楊兩人。「打岔完畢。」

---

## 4. 重新詮釋：能流密度向量（Poynting 向量）

[▶ 19:15](https://youtu.be/MsfaiLNKNiQ?t=1155)

**Step 7：散度定理**（[▶ 19:15](https://youtu.be/MsfaiLNKNiQ?t=1155)）：

$$
P = -\frac{dU_{EM}}{dt} - \frac{1}{\mu_0}\oint_{\partial\Omega}\left(\vec{E}\times\vec{B}\right)\cdot d\vec{a}
$$

**重新解釋，能量仍然守恆**（[▶ 19:47](https://youtu.be/MsfaiLNKNiQ?t=1187)、[▶ 20:19](https://youtu.be/MsfaiLNKNiQ?t=1219)）：畫一個 $\Omega$，裡面有點電荷，系統是電磁場。電磁場的能量為什麼會減少？一方面電磁場對點電荷做正功，另一方面可能**有能量流出去**。所以面積分要解釋成電磁場的**能量流**（「量」字可省略，簡稱**能流**），記為

$$
\vec{S} \equiv \frac{1}{\mu_0}\vec{E}\times\vec{B}
$$

**凸顯能量守恆**（[▶ 20:19](https://youtu.be/MsfaiLNKNiQ?t=1219)、[▶ 20:54](https://youtu.be/MsfaiLNKNiQ?t=1254)）：把面積分搬到和功率同一側：

$$
-\frac{dU_{EM}}{dt} = P + \oint_{\partial\Omega}\vec{S}\cdot d\vec{a}
$$

電磁場對 $q$ 做正功、又有能流向外流（面積分為正），兩者都讓 $\frac{dU_{EM}}{dt}$ 為負：能量減少，全宇宙能量守恆仍然成立。

**量綱與名稱**（[▶ 21:26](https://youtu.be/MsfaiLNKNiQ?t=1286)–[▶ 23:28](https://youtu.be/MsfaiLNKNiQ?t=1408)）：講靜場時檢討過，$\epsilon_0E^2$ 與 $\frac{1}{\mu_0}B^2$ 的量綱都是能量密度，所以

$$
\left[\vec{S}\right] = \frac{\text{能量}}{\text{面積}\cdot\text{時間}} = \frac{\text{能量}}{\text{體積}}\cdot\frac{\text{長度}}{\text{時間}} = \text{能量密度}\times\text{速度}
$$

- 物理意義：**單位時間通過單位截面積的能量**。最正確的名稱是**能流密度向量**——「密度」是單位面積，又有「強度」的意義（單位時間）；也叫 **Poynting 向量**（坡印廷向量）。以後說 Poynting 向量，指的就是 $\frac{1}{\mu_0}\vec{E}\times\vec{B}$。
- 分子多乘一個長度、分母多除一個長度，就變成能量密度乘速度——那個速度應該是電磁波傳播的速度，光速 $c$。

從全宇宙能量守恆，一方面推出儲存在（可能時變的）電磁場中的能量，一方面得出 Poynting 向量；接下來講波導管、電磁輻射時會經常用到（[▶ 23:28](https://youtu.be/MsfaiLNKNiQ?t=1408)、[▶ 23:58](https://youtu.be/MsfaiLNKNiQ?t=1438)）。

【課本補充】Griffiths Eq. 8.9 稱為 **Poynting 定理**，是電動力學的「功—能定理」（p. 358）：電磁力對電荷做的功，等於場中儲存能量的減少，減去從表面流出的能量。微分形式（Eq. 8.12，$\vec{J}$ 處沒有功的區域）：$\frac{\partial u}{\partial t} = -\nabla\cdot\vec{S}$，和電荷的連續方程 $\frac{\partial\rho}{\partial t} = -\nabla\cdot\vec{J}$（Eq. 8.4）同形——能量守恆的局部形式。

---

## 5. 最簡單介質中的結果與替換規則

[▶ 23:58](https://youtu.be/MsfaiLNKNiQ?t=1438)

到此為止都在真空背景推導。若背景是**線性、均勻、各向同性**的介質（當然也包含真空，「真空也是最無聊的介質」），重新推導一次（[▶ 24:28](https://youtu.be/MsfaiLNKNiQ?t=1468)–[▶ 26:00](https://youtu.be/MsfaiLNKNiQ?t=1560)）：系統一樣是電磁場；受力的點電荷現在要考慮自由電荷 $q_f$。過程一樣，不再囉嗦，結果是

$$
P = -\frac{dU_{EM}}{dt} - \oint\vec{S}\cdot d\vec{a},\qquad
u_{EM} = \frac{1}{2}\left(\epsilon E^2 + \frac{1}{\mu}B^2\right),\qquad
\vec{S} = \frac{1}{\mu}\vec{E}\times\vec{B} = \vec{E}\times\vec{H}
$$

（最簡單介質中 $\frac{\vec{B}}{\mu} = \vec{H}$。）留給學生當簡單的習題重算一遍。

**用大腦做計算**（[▶ 26:00](https://youtu.be/MsfaiLNKNiQ?t=1560)–[▶ 27:34](https://youtu.be/MsfaiLNKNiQ?t=1654)）：不要機械化地再算一遍。先得到真空背景的結果後，要轉換成線性、均勻、各向同性介質的結果，只要

$$
\mu_0 \to \mu,\qquad \epsilon_0 \to \epsilon
$$

反過來，真空的 $\epsilon$ 就是 $\epsilon_0$、$\mu$ 就是 $\mu_0$，換回去就回到真空。以後推導時也許先講真空背景，再很快地做這個替換。

**本課程的聲明**（[▶ 27:34](https://youtu.be/MsfaiLNKNiQ?t=1654)、[▶ 28:04](https://youtu.be/MsfaiLNKNiQ?t=1684)）：電磁學（三）要講電磁波，有些數學比較複雜，所以一旦討論介質——不管是絕緣介質還是導體——**一律只講線性、均勻、各向同性的介質**，以免數學過程太複雜。

---

## 6. 靜場也有能量流：載流導線的例題

[▶ 28:04](https://youtu.be/MsfaiLNKNiQ?t=1684)

**整個推導對靜場仍然適用**（[▶ 28:36](https://youtu.be/MsfaiLNKNiQ?t=1716)–[▶ 29:36](https://youtu.be/MsfaiLNKNiQ?t=1776)）：剛好是靜場的特殊情況時，推導過程仍然適用，所以靜場中依然有 Poynting 向量 $\frac{1}{\mu_0}\vec{E}\times\vec{B}$（真空背景）。靜場中能量守恆三項裡 $\frac{dU_{EM}}{dt} = 0$，只剩兩項。差別只是：時變時 $\vec{S}$ 是 $\vec{r}$ 和 $t$ 的函數，靜場時是恆定場、不是 $t$ 的函數。

【口頭】時變情況有電磁場的能量流，一點都不奇怪；**靜場中也有能流密度向量，這反而是很多人忽略掉的**（[▶ 29:36](https://youtu.be/MsfaiLNKNiQ?t=1776)）。

**最無聊的靜場：單一靜止點電荷**（[▶ 30:06](https://youtu.be/MsfaiLNKNiQ?t=1806)、[▶ 30:37](https://youtu.be/MsfaiLNKNiQ?t=1837)）：整個空間只有一個相對實驗室靜止的點電荷，只有靜電場，$\vec{B} = \vec{0}$，$\vec{E}\times\vec{0} = \vec{0}$，沒有能量流，很合理。

**課本的例題：載流圓柱導線**（[▶ 30:37](https://youtu.be/MsfaiLNKNiQ?t=1837)–[▶ 32:12](https://youtu.be/MsfaiLNKNiQ?t=1932)）：

> 無限長圓柱形導體（導電介質，線性、均勻、各向同性，$\epsilon$、$\mu$、$\sigma_c$ 都是純常數），橫截面是半徑 $a$ 的正圓，沿軸線（取為 $z$ 軸）均勻通有穩恆電流，體電流密度 $\vec{J} = J\vec{e}_z$。

**Step 1：$\vec{B}$**（[▶ 31:40](https://youtu.be/MsfaiLNKNiQ?t=1900)–[▶ 32:44](https://youtu.be/MsfaiLNKNiQ?t=1964)）：用安培定律環路一算就看得出來；只看導體表面，靜磁場沿正圓圓周的切線方向。問題有圓柱對稱，選圓柱座標，$\vec{B} = B\vec{e}_\phi$。

**Step 2：$\vec{E}$**（[▶ 32:44](https://youtu.be/MsfaiLNKNiQ?t=1964)、[▶ 33:17](https://youtu.be/MsfaiLNKNiQ?t=1997)）：穩恆電流給出的磁場是靜磁；穩恆電流流動時不會改變空間的電荷密度分布，所以同時也是靜電情況。為什麼源源不斷有電流沿 $+z$ 流？因為外加了靜電場，透過歐姆定律造成 $\vec{J}$：

$$
\vec{J} = \sigma_c\vec{E}\quad\Rightarrow\quad\vec{E} = \frac{J}{\sigma_c}\vec{e}_z
$$

**Step 3：電源提供的功率**（[▶ 33:17](https://youtu.be/MsfaiLNKNiQ?t=1997)、[▶ 33:47](https://youtu.be/MsfaiLNKNiQ?t=2027)）：故意選長度 $L$ 的一段，兩端電壓 $\Delta V = EL$；電流強度 $I = J\pi a^2$。電流通過電壓 $\Delta V$，提供的功率是 $I\,\Delta V$。

**Step 4：Poynting 向量**（[▶ 33:47](https://youtu.be/MsfaiLNKNiQ?t=2027)–[▶ 34:47](https://youtu.be/MsfaiLNKNiQ?t=2087)）：和剛才最無聊的例子不同，現在 $\vec{B} \neq \vec{0}$，既有 $\vec{E}$ 又有 $\vec{B}$。$\vec{E}$ 沿 $+\vec{e}_z$，$\vec{B}$ 沿 $\vec{e}_\phi$，$\vec{e}_z\times\vec{e}_\phi = -\vec{e}_s$：Poynting 向量沿 $-\vec{e}_s$，在任何平行於 $xy$ 平面的平面中沿徑向、**向心指向 $z$ 軸**。

**Step 5：能量平衡**（[▶ 34:47](https://youtu.be/MsfaiLNKNiQ?t=2087)）：每單位時間輸進去的能量（只算大小）＝ $\left|\vec{S}\right|$ 乘表面積，剛好等於耗散，也就是跨越 $\Delta V$ 的電位差提供的功率。

> 以下**不是逐字稿內容**，是依本集 §5 的公式推論的計算（板書未念出；與 Griffiths Ex. 8.1 一致）：導體是最簡單介質，安培定律 $\oint\vec{H}\cdot d\vec{l} = I_f$ 給表面 $\vec{H} = \frac{I}{2\pi a}\vec{e}_\phi$。表面上
> $$
> \vec{S} = \vec{E}\times\vec{H} = -\frac{\Delta V}{L}\frac{I}{2\pi a}\vec{e}_s,\qquad
> \text{流入功率} = \left|\vec{S}\right|\cdot 2\pi aL = I\,\Delta V
> $$
> 又 $\Delta V = \frac{JL}{\sigma_c} = I\frac{L}{\sigma_c\pi a^2} = IR$，所以流入功率 $= I^2R$，正是焦耳熱。兩端截面上 $\vec{S}$ 沒有 $z$ 分量，沒有能量從端面流入。

**電器的能量是怎麼流進來的？**（[▶ 34:47](https://youtu.be/MsfaiLNKNiQ?t=2087)–[▶ 36:21](https://youtu.be/MsfaiLNKNiQ?t=2181)）【口頭】以前講靜場時這件事沒講清楚、被忽略了，很多人也忽略：電器使用時的能量是**沿徑向從導線外面流進來的**，提供跨越 $\Delta V$ 的功率。源源不斷有能量進來，背後一定有機制在提供——電器要一直用就得插插座，電是從發電廠經輸電線送過來的，所以最後背後源源不斷提供能量的是**發電廠**。

**收尾**（[▶ 36:21](https://youtu.be/MsfaiLNKNiQ?t=2181)、[▶ 36:51](https://youtu.be/MsfaiLNKNiQ?t=2211)）：這堂刻意講了以前被忽略的靜場情況；以後應用時會回到時變場，講電磁波、波導管、電磁輻射。下節課講動量和動量流，「學生要注意，小心接招」。

【課本補充】Griffiths Ex. 8.1（pp. 359–360）：雖然有更簡單的方法，但導線得到的能量功率可以用 Poynting 向量算：$S = \frac{1}{\mu_0}\frac{V}{L}\frac{\mu_0 I}{2\pi a} = \frac{VI}{2\pi aL}$，乘表面積 $2\pi aL$ 得 $VI = I^2R$。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 守恆律 ⇐ 不變性 | 能量⇐時間平移；動量⇐空間平移；角動量⇐空間轉動；電荷⇐規範 | 不變性是基本公設，可檢討 |
| 功率 | $P = \int\vec{E}\cdot\vec{J}\,d\tau$ | 磁力不做功 |
| 能量密度（真空） | $u_{EM} = \frac{1}{2}\left(\epsilon_0E^2 + \frac{1}{\mu_0}B^2\right)$ | $\vec{E}\cdot\partial_t\vec{E} = \frac{1}{2}\partial_tE^2$ |
| Poynting 向量 | $\vec{S} = \frac{1}{\mu_0}\vec{E}\times\vec{B}$ | $\vec{E}\cdot\left(\nabla\times\vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{E}\right) - \nabla\cdot\left(\vec{E}\times\vec{B}\right)$ |
| Poynting 定理 | $-\frac{dU_{EM}}{dt} = P + \oint\vec{S}\cdot d\vec{a}$ | 法拉第定律、散度定理 |
| 量綱 | $\left[S\right]$ = 能量／（面積·時間）＝能量密度×速度 | 速度 → $c$ |
| 最簡單介質 | $u = \frac{1}{2}\left(\epsilon E^2 + \frac{B^2}{\mu}\right)$，$\vec{S} = \frac{1}{\mu}\vec{E}\times\vec{B} = \vec{E}\times\vec{H}$ | $\epsilon_0 \to \epsilon$、$\mu_0 \to \mu$ |
| 靜場 | 也有 $\vec{S}$；靜止點電荷 $\vec{S} = \vec{0}$ | $\vec{B} = \vec{0}$ |
| 載流導線 | $\vec{S}$ 沿 $-\vec{e}_s$，流入功率 $= I\,\Delta V = I^2R$ | $\vec{e}_z\times\vec{e}_\phi = -\vec{e}_s$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 由守恆律推導場的量 | 第 103、104 集（電磁場的動量和動量流） |
| 規範不變性 ⇒ 電荷守恆 | 電磁學（三）講電磁輻射時 |
| Poynting 向量 | 電磁波、波導管、電磁輻射 |

---

## 附：本集一句話總結

> **把電磁場當系統、電荷當外界，從孤立系統能量守恆出發，用 Maxwell–安培定律、乘積法則與法拉第定律推得 Poynting 定理：場的能量減少＝對電荷做的功＋從表面流出的能流 $\oint\frac{1}{\mu_0}\left(\vec{E}\times\vec{B}\right)\cdot d\vec{a}$；這對靜場也成立，載流導線的能量正是從側面沿徑向流進來的。**

---

## ⚠️ 待確認清單

1. **§3 中子衰變的歷史**（[▶ 14:02](https://youtu.be/MsfaiLNKNiQ?t=842)–[▶ 17:39](https://youtu.be/MsfaiLNKNiQ?t=1059)）：講者說是 1950 年代、居里夫人提出能量不守恆；一般物理史記載提出者為波耳、時間在 1920–30 年代（包立 1930 年提出微中子假說）。BRIEF 指定來源無法查證，待確認。

（講者姓名見第 001 集；本集 `16:06` 字幕有講者自稱「我林立」，可作為第 001 集該待確認項的佐證。）

---

*筆記依據中興大學物理系「電磁學（三）」1-2 錄影逐字稿（whisper large-v3-turbo，37:08）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §8.1.2 整理。*
