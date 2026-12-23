---
course: 理論力學（二）（中興大學物理系，林立）
episode: 71
lecture: 8-3（轉動參考系）
date: —
video: https://youtu.be/K5bg5KT0bTY
notes: 課本 `Thornton & Marion` Ch. 10 §§10.1–10.2 (pp. 387–391)
---

# 第 71 集 · 8-3：轉動參考系 [▶ 影片](https://youtu.be/K5bg5KT0bTY)

← 上一集：[70](70-rutherford-scattering-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[72](72-equation-of-motion-in-rotating-frame.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 71 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（49:46，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§10.1–10.2, pp. 387–391
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「非慣性系」聽成「飛觀星星／非慣性性」、「慣性系」聽成「冠信息／冠性系／管」、「剛體」聽成「鋼體」、「假想力」聽成「加強力」、「質點」聽成「指點／值點／直點／尺點」、「位移」聽成「畏意／位」、「趨近於零正」聽成「趨近於臨正」、「伽利略變換」聽成「伽利略變換式」、「$\Delta\vec R$」聽成「delta杆R／Delta大R」、「時變率」聽成「十變率」、「除以 $\Delta t$」聽成「撲上／處以 delta t」等。06:35–07:15、08:45–11:00、14:35–17:20、22:00–23:25、32:30–33:50、35:30–36:45、43:45–46:00 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 第九章碰撞散射結束，本集正式進入第十章**轉動參考系（rotating reference frames）**。先說明為何必須研究這個高度非慣性系（地表生活坐標與第十一章剛體轉動），再將一般參考系相對於慣性系的位移拆解為**純平移、純轉動、質點相對運動**三種基本情形；在極限 $\Delta t \to 0^+$ 與古典絕對時間假設下疊加並除以 $\Delta t$，導出速度變換公式 $\vec v_f = \dot{\vec R}_f + \vec v_{\text{rot}} + \vec\omega \times \vec r$，最後推廣到任意非位置向量 $\vec Q$ 的時間微分變換公式 $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{\text{rot}} + \vec\omega \times \vec Q$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 為何要研究高度非慣性的轉動參考系](#1-為何要研究高度非慣性的轉動參考系)
- [2. 三種基本運動情形的拆解](#2-三種基本運動情形的拆解)
  - [2.1 情況一：紅系純平移、質點相對紅系不動](#21-情況一紅系純平移質點相對紅系不動)
  - [2.2 情況二：紅系純轉動、質點相對紅系不動](#22-情況二紅系純轉動質點相對紅系不動)
  - [2.3 情況三：紅系靜止、質點相對紅系位移](#23-情況三紅系靜止質點相對紅系位移)
- [3. 一般情形的疊加與速度變換公式](#3-一般情形的疊加與速度變換公式)
  - [3.1 微小時段極限下的位移疊加](#31-微小時段極限下的位移疊加)
  - [3.2 古典絕對時間與速度變換](#32-古典絕對時間與速度變換)
- [4. 推廣至任意向量與課本符號約定](#4-推廣至任意向量與課本符號約定)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 為何研究轉動參考系 | [▶ 00:32](https://youtu.be/K5bg5KT0bTY?t=32) | 高度非慣性系與假想力；兩大動機（地表生活＋剛體轉動） | §10.1 (p. 387) |
| 符號約定與三種基本情況 | [▶ 07:15](https://youtu.be/K5bg5KT0bTY?t=435) | 採課本符號（慣性系有撇、紅系無撇）；拆解純平移、純轉動、質點相對運動 | §10.2 Fig. 10-1 (p. 388), Eqs. (10.1)–(10.5) (pp. 388–389) |
| 一般疊加與速度變換 | [▶ 25:30](https://youtu.be/K5bg5KT0bTY?t=1530) | $\Delta t \to 0^+$ 極限下疊加三項位移，除以絕對時間 $\Delta t$ 得速度變換式 | §10.2 Eqs. (10.6), (10.14)–(10.17) (pp. 389, 391) |
| 推廣至任意向量 $\vec Q$ | [▶ 46:00](https://youtu.be/K5bg5KT0bTY?t=2760) | 位置向量以外的任意向量無原點平移項 $\dot{\vec R}$，得通用微分算子式；改用 `rot` 與 `f` 下標 | §10.2 Eq. (10.12) (p. 390) |

> **⚠️ 本章符號大反轉（完全依課本第十章）**[▶ 11:01](https://youtu.be/K5bg5KT0bTY?t=661)：與第九章散射（實驗室慣性系無撇、折合質量系有撇）**正好相反**！第十章改採 `Thornton & Marion` 的約定：
>
> | 參考系 | 黑板顏色／簡記 | 位置向量 | 課本下標 |
> |---|---|---|---|
> | **慣性系（固定系）** | 藍系／「慣」→ 課尾改標 `f`（fixed） | **有一撇** $\vec r'$ | `fixed` 或 `f` |
> | **轉動參考系（一般系）** | 紅系／「紅」→ 課尾改標 `rot`（rotating） | **沒有一撇** $\vec r$ | `rotating` 或 `r` |
> | 紅系原點相對慣性系的位置 | $\vec R$（時間微分 $\vec V \equiv \dot{\vec R}_f$） | — | $\mathbf{R}$、$\mathbf{V}$ |
> | 紅系相對慣性系的轉動角速度 | $\vec\omega$ | — | $\boldsymbol{\omega}$ |

---

## 1. 為何要研究高度非慣性的轉動參考系

[▶ 00:32](https://youtu.be/K5bg5KT0bTY?t=32)

過去高中或大一普通物理談到**非慣性系（noninertial reference frame）**時，多半只考慮原點有平動加速度（沒有轉動）的參考系。而**轉動參考系**是指時時刻刻相對於某個慣性系在**轉動**的參考系——即使原點沒加速，光靠轉動就已是**高度的非慣性系**，若硬要在其中寫 $\vec F = m\vec a$，勢必會出現多項複雜的**假想力（fictitious / inertial forces）**。

既然慣性系裡運動方程簡單得多，為何還要自找麻煩？老師給出兩個根本原因 [▶ 02:50](https://youtu.be/K5bg5KT0bTY?t=170)：

1. **人類生活在地球表面**：除太空站太空人外，日常生活的坐標與語言（「從台中去台北、搭機去新加坡或舊金山」）全都建立在**地球表面參考系**上。然而地球不但有**自轉**與繞太陽的**公轉**，太陽系又繞銀河系中心公轉、銀河系又繞星系團中心運動，再加上地球並非剛體（地殼振動、地震），地表參考系是不折不扣的高度非慣性系。
2. **為第十一章剛體轉動鋪路**：分析**剛體（rigid body）**轉動動力學時，固定在剛體上的本體參考系正是轉動參考系，必須先掌握本套數學工具。

---

## 2. 三種基本運動情形的拆解

[▶ 07:15](https://youtu.be/K5bg5KT0bTY?t=435)

黑板上用**藍色**畫出慣性系（原點固定，座標有撇），用**紅色**畫出一般參考系（簡稱「紅系」，座標無撇，原點相對慣性系的位置向量記為 $\vec R$），觀察空間中某質點在時段 $\Delta t$ 內相對於慣性系的位移 $\left(\Delta\vec r'\right)_{\text{慣}}$。

任何一般運動都可先拆解成三種單純情況來理解：

### 2.1 情況一：紅系純平移、質點相對紅系不動

[▶ 07:46](https://youtu.be/K5bg5KT0bTY?t=466)

- 紅系相對於慣性系只做**純平移**（不論等速或加速，座標軸方向皆不變，故角速度 $\vec\omega = \vec 0$）。
- 質點相對於紅系固定不動，故 $\left(\Delta\vec r\right)_{\text{紅}} = \vec 0$。

在時段 $\Delta t$ 內，紅系原點移動了 $\left(\Delta\vec R\right)_{\text{慣}}$，整個紅系連同黏在上面的質點一起平移相同距離，因此（對任意有限 $\Delta t$ 皆嚴格成立）：

$$
\left(\Delta\vec r'\right)_{\text{慣}} = \left(\Delta\vec R\right)_{\text{慣}}
$$

---

### 2.2 情況二：紅系純轉動、質點相對紅系不動

[▶ 17:24](https://youtu.be/K5bg5KT0bTY?t=1044)

- 紅系原點相對於慣性系不動（無平移，$\left(\Delta\vec R\right)_{\text{慣}} = \vec 0$），僅繞空間某轉軸以角速度 $\vec\omega \neq \vec 0$ 做**純轉動**。
- 質點相對於紅系固定不動（$\left(\Delta\vec r\right)_{\text{紅}} = \vec 0$），完全被紅系帶著一起轉。

在**無窮小時段 $\Delta t \to 0^+$** 內，質點相對慣性系的位移為（對應課本 Eq. (10.2), p. 388）：

$$
\boxed{\left(\Delta\vec r'\right)_{\text{慣}} \stackrel{\Delta t \to 0^+}{=} \vec\omega\,\Delta t \times \vec r}
$$

> **極限條件提醒**[▶ 21:02](https://youtu.be/K5bg5KT0bTY?t=1262)：若 $\Delta t$ 只是有限小量而非趨近於 $0^+$，轉動走的是圓弧而非切線，等號只能寫成近似符號；唯有在 **$\Delta t \to 0^+$** 極限下等號才嚴格成立。

> 老師將驗證 $\left(\Delta\vec r'\right)_{\text{慣}} = \vec\omega\,\Delta t \times \vec r$ 留為小習題 [▶ 19:35](https://youtu.be/K5bg5KT0bTY?t=1175)。以下**不是逐字稿內容**，是依圓周運動的幾何推導的：
> 設位置向量 $\vec r$ 與轉軸（$\vec\omega$ 方向）夾角為 $\alpha$，則質點繞轉軸做半徑 $r\sin\alpha$ 的圓周運動。在極短時間 $\Delta t \to 0^+$ 內轉過微角 $\Delta\theta = \omega\,\Delta t$：
> - 位移**大小**為弧長 $\lvert\Delta\vec r'\rvert = \left(r\sin\alpha\right)\Delta\theta = \omega\,\Delta t\,r\sin\alpha = \lvert\vec\omega\,\Delta t \times \vec r\rvert$；
> - 位移**方向**沿圓周切線，由右手定則恰與 $\vec\omega \times \vec r$ 同向；
> 故在 $\Delta t \to 0^+$ 下嚴格有 $\Delta\vec r' = \vec\omega\,\Delta t \times \vec r$。

---

### 2.3 情況三：紅系靜止、質點相對紅系位移

[▶ 23:25](https://youtu.be/K5bg5KT0bTY?t=1405)

- 紅系相對於慣性系完全不動（無平移 $\left(\Delta\vec R\right)_{\text{慣}} = \vec 0$、無轉動 $\vec\omega = \vec 0$）。
- 質點相對於紅系產生位移 $\left(\Delta\vec r\right)_{\text{紅}} \neq \vec 0$。

此時兩個參考系相對靜止，質點相對於慣性系的位移就是它相對於紅系的位移（對任意 $\Delta t$ 皆成立）：

$$
\left(\Delta\vec r'\right)_{\text{慣}} = \left(\Delta\vec r\right)_{\text{紅}}
$$

---

## 3. 一般情形的疊加與速度變換公式

### 3.1 微小時段極限下的位移疊加

[▶ 25:30](https://youtu.be/K5bg5KT0bTY?t=1530)

在**一般情形**中，上述三種運動同時發生：紅系既平移又轉動，質點本身也在紅系內移動。老師特別強調一個核心觀念，並請同學自行思考原因：**只有在 $\Delta t \to 0^+$ 的無窮小極限下**，總位移才等於三種基本情形的線性疊加：

$$
\boxed{\left(\Delta\vec r'\right)_{\text{慣}} \stackrel{\Delta t \to 0^+}{=} \left(\Delta\vec R\right)_{\text{慣}} + \left(\Delta\vec r\right)_{\text{紅}} + \vec\omega\,\Delta t \times \vec r}
$$

> 以下**不是逐字稿內容**，是依微小時段幾何推論的：在有限時段 $\Delta t$ 內，紅系的轉動與質點相對紅系的位移會互相耦合（轉動會作用在正在移動中的 $\vec r + \Delta\vec r$ 上，先轉再移與先移再轉結果不同），差值為 $\vec\omega\,\Delta t \times \Delta\vec r = O\left(\Delta t^2\right)$；只有在 $\Delta t \to 0^+$ 極限下，這類二階以上高階小量才會消失，三項疊加等式才嚴格成立。

（若無平移則第一項為零、若質點相對紅系靜止則第二項為零、若無轉動則第三項為零，完整涵蓋所有特例。）

---

### 3.2 古典絕對時間與速度變換

[▶ 39:52](https://youtu.be/K5bg5KT0bTY?t=2392)

將上述位移疊加式兩邊同除以 $\Delta t$，並取 $\Delta t \to 0^+$ 的極限（求時變率）：

$$
\left.\frac{d\vec r'}{dt}\right\rvert_{\text{慣}} = \left.\frac{d\vec R}{dt}\right\rvert_{\text{慣}} + \left.\frac{d\vec r}{dt}\right\rvert_{\text{紅}} + \vec\omega \times \vec r
$$

> **古典力學的隱含假設**[▶ 41:45](https://youtu.be/K5bg5KT0bTY?t=2505)：老師提醒同學「老天爺保佑」我們在這裡教的是**古典力學**——依伽利略變換，**時間是絕對的**，所有慣性系與非慣性系（含轉動參考系）共用同一把時間尺 $\Delta t$，因此兩邊同除 $\Delta t$ 時不必區分「慣性系的 $\Delta t$」與「紅系的 $\Delta t$」！（在相對論力學中就不能這樣直接相除。）

將各導數改寫為速度符號（$\vec v_{\text{慣}} \equiv \left.\frac{d\vec r'}{dt}\right\rvert_{\text{慣}}$ 為質點相對慣性系的瞬時速度、$\dot{\vec R}_{\text{慣}} \equiv \left.\frac{d\vec R}{dt}\right\rvert_{\text{慣}}$ 為紅系原點相對慣性系的平移速度、$\vec v_{\text{紅}} \equiv \left.\frac{d\vec r}{dt}\right\rvert_{\text{紅}}$ 為質點相對紅系的瞬時速度），即得**轉動參考系速度變換公式**（對應課本 Eq. (10.17), p. 391）：

$$
\boxed{\vec v_{\text{慣}} = \dot{\vec R}_{\text{慣}} + \vec v_{\text{紅}} + \vec\omega \times \vec r}
$$

---

## 4. 推廣至任意向量與課本符號約定

[▶ 46:00](https://youtu.be/K5bg5KT0bTY?t=2760)

上述速度公式針對的是質點的**位置向量** $\vec r$。如果換成位置向量以外的**其他任意向量 $\vec Q$**（例如速度、動量、角動量、力、角速度等），差別在哪裡？

- **位置向量**必須相對於某個原點定義，因此兩參考系原點之間的相對位置向量 $\vec R$ 必然介入（產生 $\dot{\vec R}_{\text{慣}}$ 平移項）；
- **位置向量以外的任意向量 $\vec Q$** 屬於自由向量，**沒有原點平移的概念**（紅系原點如何平移都不會改變 $\vec Q$），因此少了 $\dot{\vec R}_{\text{慣}}$ 項，僅保留「在紅系內部的變化」與「隨紅系座標軸轉動帶來的變化」兩項！

同時，老師在課尾正式切換為課本第十章的簡潔下標（把筆畫多的「慣」改標為 **`f`**，取課本 fixed 固定／慣性系之意；把「紅」改標為 **`rot`**，代表 rotating 轉動參考系）[▶ 48:15](https://youtu.be/K5bg5KT0bTY?t=2895)，於是對任意非位置向量 $\vec Q$ 皆成立**向量微分算子變換公式**（對應課本 Eq. (10.12), p. 390）：

$$
\boxed{\left.\frac{d\vec Q}{dt}\right\rvert_f = \left.\frac{d\vec Q}{dt}\right\rvert_{\text{rot}} + \vec\omega \times \vec Q}
$$

> 【課本補充】課本 §10.2 Example 10.1, Eqs. (10.7)–(10.11) (pp. 389–390) 是對位置向量 $\vec r = \sum_i x_i \vec e_i$ 做基底單位向量展開來證明（對固定系求導時，除分量變化 $\sum_i \dot x_i \vec e_i = \left(\frac{d\vec r}{dt}\right)_{\text{rot}}$ 外，轉動基底向量滿足 $\dot{\vec e}_i = \vec\omega \times \vec e_i$），接著說明同一運算對任意向量 $\vec Q$ 皆成立，給出 Eq. (10.12) $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{\text{rot}} + \vec\omega \times \vec Q$。特別取 $\vec Q = \vec\omega$ 時，因 $\vec\omega \times \vec\omega = \vec 0$，角加速度在兩參考系中相等：$\left(\frac{d\vec\omega}{dt}\right)_f = \left(\frac{d\vec\omega}{dt}\right)_{\text{rot}} \equiv \dot{\vec\omega}$（Eq. (10.13)）。

---

## 5. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 第十章符號約定 | 慣性系：`f`、有撇 $\vec r'$；轉動系：`rot`、無撇 $\vec r$ | 與第九章相反；完全對齊 `Thornton & Marion` Ch. 10 |
| 三種基本位移 | ① 純平移 $\Delta\vec R$；② 純轉動 $\vec\omega\Delta t \times \vec r$；③ 相對位移 $\Delta\vec r_{\text{rot}}$ | 純轉動公式與三項線性疊加皆只在 $\Delta t \to 0^+$ 嚴格成立 |
| 位置向量的速度變換 | $\vec v_f = \dot{\vec R}_f + \vec v_{\text{rot}} + \vec\omega \times \vec r$ | 依古典絕對時間同除 $\Delta t$ 取極限（課本 Eq. 10.17） |
| 任意向量 $\vec Q$ 的微分變換 | $\left.\dfrac{d\vec Q}{dt}\right\rvert_f = \left.\dfrac{d\vec Q}{dt}\right\rvert_{\text{rot}} + \vec\omega \times \vec Q$ | 非位置向量無原點平移項 $\dot{\vec R}_f$（課本 Eq. 10.12） |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 速度變換式與任意向量微分公式 $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{\text{rot}} + \vec\omega \times \vec Q$ | [第 72 集（9-1）](72-equation-of-motion-in-rotating-frame.md)：對 $\vec v_f$ 再微分一次，正式導出轉動參考系的運動方程（含離心力、柯氏力、歐拉假想力） |
| 轉動參考系微分算子 | 第 73–79 集（地表運動、柯氏力效應與傅科擺）、第 93–97 集（第十一章剛體歐拉方程） |

---

## 附：本集一句話總結

> **在 $\Delta t \to 0^+$ 與古典絕對時間下，把一般運動拆解為原點平移、純轉動與質點相對運動三項疊加，即得速度變換式 $\vec v_f = \dot{\vec R}_f + \vec v_{\text{rot}} + \vec\omega \times \vec r$，以及對任意非位置向量 $\vec Q$ 皆成立的核心微分算子公式 $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{\text{rot}} + \vec\omega \times \vec Q$。**

---

*筆記依據林立教授「理論力學（二）」8-3 錄影逐字稿（whisper large-v3-turbo，49:46）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§10.1–10.2 整理。*
