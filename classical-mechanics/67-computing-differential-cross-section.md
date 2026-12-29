---
course: 理論力學（二）（中興大學物理系，林立）
episode: 67
lecture: 7-2（微分散射截面之計算）
date: —
video: https://youtu.be/krZHLvZ_TV4
notes: 課本 `Thornton & Marion` Ch. 9 §9.9 (pp. 363–368)
---

# 第 67 集 · 7-2：微分散射截面之計算 [▶ 影片](https://youtu.be/krZHLvZ_TV4)

← 上一集：[66](66-cross-sections-in-reduced-mass-and-cm-frames.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[68](68-computing-differential-cross-section-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 67 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（56:43，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.9, pp. 363–368
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「散射截面」聽成「散射界面／散射節面／散射解面」、「聯心力」聽成「連心力／聯繫力」、「打靶」聽成「打把」、「$\psi$」聽成「普C／PuC／PUSI／普系／C」、「$\phi$」聽成「V／P／Fear／飛／C」、「$\sigma$」聽成「Sigma」、「$d\sigma$」聽成「D sigma」、「$d\Omega$」聽成「D omega」、「質心系」聽成「執行系／直心系／直信系／直星系」、「折合質量系」聽成「質合質量系」、「勞倫茲變換」聽成「羅倫茲變幻」、「伽利略變換」聽成「伽利略變幻」、「波函數／態函數」聽成「泰函數」、「某乙／某丙」聽成「某椅／某柄」、「絕對值」聽成「絕對峙」等。04:00–08:05、18:30–21:00、29:00–31:15、40:20–42:05、47:30–52:10 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集正式進入**微分散射截面的計算**。上半場假設散射力為**聯心力**，利用入射軸對稱把方位角 $\phi$ 積掉，從圓環粒子數守恆直接推出經典計算公式 $\sigma\left(\psi\right) = \frac{b}{\sin\psi}\left\lvert\frac{db}{d\psi}\right\rvert$，並指出散射力的動力學機制完全隱藏在 $b\left(\psi\right)$ 之中。下半場因直接在實驗室系求 $b\left(\psi\right)$ 不易，採「迂迴戰術」建立**實驗室系、質心系、折合質量系**三者之間的嚴格關係：由「物理客觀事實與參考系無關」證明三者的 $I$、總截面 $\sigma$ 與微分截面 $d\sigma$ 全都相等，進而導出 $\sigma\left(\psi, \phi\right) = \sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)\frac{d\Omega_{CM}}{d\Omega} = \sigma'\left(\theta', \phi'\right)\frac{d\Omega'}{d\Omega}$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 聯心力下的微分散射截面公式](#1-聯心力下的微分散射截面公式)
  - [1.1 立體角元素與軸對稱簡化](#11-立體角元素與軸對稱簡化)
  - [1.2 圓環粒子數守恆與核心公式](#12-圓環粒子數守恆與核心公式)
  - [1.3 動力學機制藏在哪裡](#13-動力學機制藏在哪裡)
- [2. 迂迴戰術：三個參考系散射截面的關係](#2-迂迴戰術三個參考系散射截面的關係)
  - [2.1 物理客觀事實與時間、面積、強度不變性](#21-物理客觀事實與時間面積強度不變性)
  - [2.2 總散射截面相等與質心系、折合質量系同向性](#22-總散射截面相等與質心系折合質量系同向性)
  - [2.3 微分截面相等與立體角換算關係](#23-微分截面相等與立體角換算關係)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 複習定義與軸對稱 | [▶ 00:00](https://youtu.be/krZHLvZ_TV4?t=0) | $d\sigma = \sigma\left(\psi, \phi\right)d\Omega$，$d\Omega = \sin\psi\,d\psi\,d\phi$；聯心力使結果與 $\phi$ 無關 | §9.9 Eqs. (9.116)–(9.117b) (p. 364) |
| 圓環面積與 $\sigma\left(\psi\right)$ 公式 | [▶ 08:37](https://youtu.be/krZHLvZ_TV4?t=517) | 排斥型聯心力圓環 $[b, b+db]$ 對應散射帶 $[\psi, \psi+d\psi]$，導出 $\sigma\left(\psi\right) = \frac{b}{\sin\psi}\left\lvert\frac{db}{d\psi}\right\rvert$ | §9.9 Eqs. (9.118)–(9.120) (p. 364), Fig. 9-21 (p. 365) |
| 三參考系的 $A, T, I$ 與總截面 | [▶ 26:55](https://youtu.be/krZHLvZ_TV4?t=1615) | 客觀粒子計數、伽利略 vs 勞倫茲變換；證 $I = I_{CM} = I'$ 與 $\sigma = \sigma_{CM} = \sigma'$ | §9.9 (p. 366) |
| $d\sigma$ 相等與立體角換算 | [▶ 43:10](https://youtu.be/krZHLvZ_TV4?t=2590) | 證 $\theta_{CM} = \theta', \phi_{CM} = \phi'$；由 $dn$ 相等得 $d\sigma = d\sigma' = d\sigma_{CM}$ 與 $\sigma\left(\psi, \phi\right) = \sigma'\frac{d\Omega'}{d\Omega}$ | §9.9 Eqs. (9.124)–(9.125) (p. 366) |

> **符號沿用[第 66 集](66-cross-sections-in-reduced-mass-and-cm-frames.md)**：無撇為**實驗室系**（$\psi, \phi, d\Omega, I, dn, d\sigma, \sigma$）；一撇 `'` 為**折合質量系**（$\theta', \phi', d\Omega', I', dn', d\sigma', \sigma'$）；下標 `CM` 為**質心系**（$\theta_{CM}, \phi_{CM}, d\Omega_{CM}, I_{CM}, dn_{CM}, d\sigma_{CM}, \sigma_{CM}$）。

---

## 1. 聯心力下的微分散射截面公式

### 1.1 立體角元素與軸對稱簡化

[▶ 00:00](https://youtu.be/krZHLvZ_TV4?t=0)

先回到**實驗室參考系**，以排斥型聯心力為例（吸引型聯心力的示意圖留給同學練習）。回顧上集的微分散射截面定義，並明確引進**單位立體角的微分散射截面** $\sigma\left(\psi, \phi\right)$：

$$
d\sigma\left(\psi, \phi\right) \equiv \frac{T\,dn\left(\psi, \phi\right)}{T\cdot I} \equiv \sigma\left(\psi, \phi\right)\,d\Omega
$$

在三維球座標系中，微小立體角元素 $d\Omega$ 有兩種等價寫法（若以 $\cos\psi$ 為變數，嚴格為 $-d\left(\cos\psi\right)d\phi$；黑板寫成 $d\cos\psi\,d\phi$，後面取絕對值確保正值）：

$$
d\Omega = \sin\psi\,d\psi\,d\phi = -d\left(\cos\psi\right)d\phi
$$

**軸對稱簡化**[▶ 02:20](https://youtu.be/krZHLvZ_TV4?t=140)：若散射力是**聯心力（central force）**，整個散射問題繞入射方向軸（過靶平行入射線的 $z$ 軸）具有**軸對稱性**，因此 $dn$、$d\sigma$ 與 $\sigma$ 全都**與方位角 $\phi$ 無關**：

$$
dn\left(\psi, \phi\right) = dn\left(\psi\right), \qquad \sigma\left(\psi, \phi\right) = \sigma\left(\psi\right)
$$

（若散射力不是聯心力，就失去軸對稱，計算會複雜許多。）

---

### 1.2 圓環粒子數守恆與核心公式

[▶ 08:37](https://youtu.be/krZHLvZ_TV4?t=517)

善用軸對稱，我們在垂直於入射方向的虛擬平面上，一次考慮撞擊參數落在 **$b$ 到 $b + db$** 之間的整個**細圓環**（繞 $\phi$ 轉滿 $0$ 到 $2\pi$ 一圈）：

- **入射進圓環的粒子數**：圓環面積為周長乘寬度 $2\pi b\,db$，在時段 $T$ 內以均勻強度 $I$ 入射的總子彈數為
  $$
  T\cdot I\cdot 2\pi b\,db
  $$
- **被排斥型聯心力散射後的去向**[▶ 13:09](https://youtu.be/krZHLvZ_TV4?t=789)：
  - 撞擊參數較小（$b$，離靶較近）的子彈受到較強排斥，散射角較大（$\psi$）；
  - 撞擊參數較大（$b + db$，$db > 0$，離靶較遠）的子彈偏折較弱，散射角較小（$\psi + d\psi$）。
  - 因此對排斥型聯心力，當 $db > 0$ 時必有 **$d\psi < 0$**！
- 圓環內所有子彈全部散射進極角介於 $\psi$ 與 $\psi + d\psi$ 之間、繞 $\phi \in \left[0, 2\pi\right]$ 一圈的立體角帶中。由粒子數守恆（對 $\phi$ 積分 $0 \to 2\pi$，因 $\sigma\left(\psi\right)$ 與 $\phi$ 無關直接提出）[▶ 15:11](https://youtu.be/krZHLvZ_TV4?t=911)：

$$
T\cdot I\cdot 2\pi b\,db = T\cdot I\int_0^{2\pi} \sigma\left(\psi\right)\sin\psi\,\lvert d\psi\rvert\,d\phi = T\cdot I\cdot 2\pi\,\sigma\left(\psi\right)\sin\psi\,\lvert d\psi\rvert
$$

> **為何必須加絕對值？**[▶ 17:12](https://youtu.be/krZHLvZ_TV4?t=1032) 等號左邊（$2\pi b\,db > 0$）是正數，且 $0 \le \psi \le \pi \implies \sin\psi \ge 0$、$\sigma\left(\psi\right) \ge 0$；但排斥力中 $db > 0$ 對應 $d\psi < 0$，因此必須對 $d\psi$（即 $\frac{db}{d\psi}$）取絕對值，才能保證等號兩邊同為正數！

兩邊消去 $T$、$I$、$2\pi$，立得聯心力下計算微分散射截面的核心公式（對應課本 §9.9 Eq. (9.120), p. 364）[▶ 21:06](https://youtu.be/krZHLvZ_TV4?t=1266)：

$$
\boxed{\sigma\left(\psi\right) \equiv \frac{d\sigma}{d\Omega} = \frac{b}{\sin\psi}\left\lvert\frac{db}{d\psi}\right\rvert}
$$

有了 $\sigma\left(\psi\right)$，將 $\sigma\left(\psi\right)\,d\Omega$ 對全空間立體角積分（$\int_0^{2\pi} d\phi\int_0^{\pi}\sigma\left(\psi\right)\sin\psi\,d\psi$），就得到總散射截面 $\sigma$！

---

### 1.3 動力學機制藏在哪裡

[▶ 24:47](https://youtu.be/krZHLvZ_TV4?t=1487)

老師用紅字特別標記在公式下方：**「散射力（為一聯心力）之動力學機制隱藏於此！！！」**——指的正是 **$b\left(\psi\right)$（撞擊參數與散射角的函數關係）**與導數 $\left\lvert\dfrac{db}{d\psi}\right\rvert$！
- 前幾集單憑動量與能量守恆律，只能處理運動學；要算出 $\sigma\left(\psi\right)$，必須真正用到動力學（由給定的聯心力 $F\left(r\right)$ 解軌道方程，找出 $b$ 與散射角的關係）。
- 【口頭】[▶ 25:21](https://youtu.be/krZHLvZ_TV4?t=1521) 同樣的思想在**量子力學散射理論**中也完全成立，只是改由薛丁格方程與波函數（機率密度）來呈現散射力的動力學機制。

---

## 2. 迂迴戰術：三個參考系散射截面的關係

[▶ 26:55](https://youtu.be/krZHLvZ_TV4?t=1615)

實驗量測到的畢竟是實驗室系的 $\sigma\left(\psi\right)$，但**直接在實驗室系求 $b\left(\psi\right)$ 並不方便**（靶會被撞走）。因此採取**迂迴前進**的策略：先轉到**折合質量系**（靶永遠靜止，直接套用第八章單體聯心力軌道方程）或**質心系**算出散射截面，再換算回實驗室系！

這迫使我們先釐清上集定義的三套量（實驗室系、質心系、折合質量系）之間的嚴格關係。

### 2.1 物理客觀事實與時間、面積、強度不變性

[▶ 31:50](https://youtu.be/krZHLvZ_TV4?t=1910)

一切推導立足於物理學最根本的原則：**「物理客觀事實與參考系的選取無關！」**

想像我（在實驗室系）、某乙（在質心系）、某丙（在折合質量系）三個人同時觀察同一場散射實驗：

1. **總入射子彈數相等**（大家一個一個數有幾顆粒子，客觀數目必相同）：
   $$
   T\cdot I\cdot A = T_{CM}\cdot I_{CM}\cdot A_{CM} = T'\cdot I'\cdot A'
   $$
2. **垂直於入射方向的截面積相等（$A = A_{CM} = A'$）**[▶ 34:30](https://youtu.be/krZHLvZ_TV4?t=2070)：
   - 本課程為古典力學（伽利略變換，時間絕對、長度絕對），故截面積自然相等。
   - 【口頭】[▶ 35:54](https://youtu.be/krZHLvZ_TV4?t=2154) 老師精彩補充：**即使進入愛因斯坦狹義相對論（勞倫茲變換）**，光速絕對而時間與沿運動方向的長度變為相對（會發生時間膨脹與長度收縮；注意「時間絕對」與「光速絕對」互斥，只能二擇一），但因為質心系與折合質量系的相對運動方向都**沿著入射線**，而截平面與運動方向**垂直**——狹義相對論中垂直於運動方向的橫向長度不收縮，所以 $A = A_{CM} = A'$ **在相對論中依然成立**！
   - 消去面積得 $T\cdot I = T_{CM}\cdot I_{CM} = T'\cdot I'$。
3. **觀測時段相等（$T = T_{CM} = T'$）**[▶ 38:30](https://youtu.be/krZHLvZ_TV4?t=2310)：
   - 此處真正用到了古典力學的**時間絕對性**（若是狹義相對論，不同慣性系的時間尺度會不同）。
4. **結論：三參考系的入射強度完全相等**：
   $$
   \boxed{I = I_{CM} = I'}
   $$

---

### 2.2 總散射截面相等與質心系、折合質量系同向性

[▶ 42:10](https://youtu.be/krZHLvZ_TV4?t=2530)

再看粒子數守恆式的等號右側：
- **未被散射的粒子數**：三個人一樣逐顆計數，客觀數目必同，故 $T N_0 = T_{CM} N_{0CM} = T' N_0'$，配合 $T = T_{CM} = T'$ 得 **$N_0 = N_{0CM} = N_0'$**。
- 因等號左側 $TIA$ 三者相等、右側第一項 $TN_0$ 三者相等，右側第二項 $TI\sigma$ 必相等，消去 $TI$ 立得**總散射截面在三個參考系完全相等**：
  $$
  \boxed{\sigma = \sigma_{CM} = \sigma'}
  $$

**關鍵幾何性質：質心系與折合質量系的觀測方向完全相同**[▶ 43:10](https://youtu.be/krZHLvZ_TV4?t=2590)：
畫出慣性系中的兩粒子 $m_1$（子彈）、$m_2$（靶）與質心 $CM$。因質心 $CM$ 永遠落在連接 $m_2$ 與 $m_1$ 的直線上，從 $CM$ 看向 $m_1$ 的方向（質心系）與從 $m_2$ 看向 $m_1$ 的方向（折合質量系）**是同一條射線的方向**！因此在兩個參考系中，子彈的兩個球座標角完全相等：

$$
\boxed{\theta_{CM} = \theta', \qquad \phi_{CM} = \phi' \quad\Longrightarrow\quad d\Omega_{CM} = d\Omega'}
$$

---

### 2.3 微分截面相等與立體角換算關係

[▶ 52:17](https://youtu.be/krZHLvZ_TV4?t=3137)

進一步把粒子計數原則套用到**同一個實體散射錐角內**的子彈粒子數：三人對同一束散射出的粒子逐顆累加，客觀數目同樣必等：

$$
dn\left(\psi, \phi\right) = dn'\left(\theta', \phi'\right) = dn_{CM}\left(\theta_{CM}, \phi_{CM}\right)
$$

除以相等的入射強度 $I = I' = I_{CM}$，得出一個非常強的結論——**三個參考系的微分散射截面 $d\sigma$ 全都相等**（課本 §9.9 Eq. (9.124), p. 366）：

$$
\boxed{d\sigma\left(\psi, \phi\right) = d\sigma'\left(\theta', \phi'\right) = d\sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)}
$$

將 $d\sigma = \sigma\,d\Omega$ 展開寫出：

$$
\sigma\left(\psi, \phi\right)d\Omega = \sigma'\left(\theta', \phi'\right)d\Omega' = \sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)d\Omega_{CM}
$$

由上式立刻得到兩條核心換算關係（課本 Eqs. (9.124)–(9.125), p. 366）[▶ 55:38](https://youtu.be/krZHLvZ_TV4?t=3338)：

1. **質心系與折合質量系的 $\sigma$ 完全相等**（因 $d\Omega' = d\Omega_{CM}$）：
   $$
   \boxed{\sigma'\left(\theta', \phi'\right) = \sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)}
   $$
   因此做理論計算時，折合質量系與質心系的微分散射截面完全不必區分！
2. **轉回實驗室系時，必須乘上立體角比值（Jacobian）**：
   $$
   \boxed{\sigma\left(\psi, \phi\right) = \sigma'\left(\theta', \phi'\right)\frac{d\Omega'}{d\Omega} = \sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)\frac{d\Omega_{CM}}{d\Omega}}
   $$
   雖然 $d\sigma$ 相等，但因為 $\psi \neq \theta_{CM}$，同一群粒子在不同參考系張開的立體角大小 $d\Omega \neq d\Omega_{CM}$ 不同，所以單位立體角的截面 $\sigma\left(\psi, \phi\right)$ 與 $\sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)$ **並不相等**！下一集將正式計算比值 $\dfrac{d\Omega_{CM}}{d\Omega}$。

---

## 3. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 立體角元素 | $d\Omega = \sin\psi\,d\psi\,d\phi = -d\left(\cos\psi\right)d\phi$ | 聯心力具入射軸對稱，與 $\phi$ 無關 |
| 聯心力微分散射截面 | $\sigma\left(\psi\right) \equiv \dfrac{d\sigma}{d\Omega} = \dfrac{b}{\sin\psi}\left\lvert\dfrac{db}{d\psi}\right\rvert$ | 圓環面積 $2\pi b\,db = 2\pi\sigma\left(\psi\right)\sin\psi\,\lvert d\psi\rvert$；動力學藏於 $b\left(\psi\right)$ |
| 三參考系不變量 | $A = A_{CM} = A'$，$T = T_{CM} = T'$，$I = I_{CM} = I'$ | 物理客觀粒子計數與古典時間／長度絕對性（橫向面積連相對論亦不變） |
| 總截面與 $d\sigma$ 不變 | $\sigma = \sigma_{CM} = \sigma'$，$d\sigma = d\sigma_{CM} = d\sigma'$ | 由 $N_0$ 與 $dn$ 客觀相等推得 |
| 質心系與折合質量系等價 | $\theta_{CM} = \theta'$，$\phi_{CM} = \phi'$ $\implies d\Omega_{CM} = d\Omega'$，$\sigma_{CM} = \sigma'$ | $CM$ 在 $m_1, m_2$ 連線上，觀測方向完全相同 |
| 實驗室系換算公式 | $\sigma\left(\psi, \phi\right) = \sigma'\left(\theta', \phi'\right)\dfrac{d\Omega'}{d\Omega} = \sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right)\dfrac{d\Omega_{CM}}{d\Omega}$ | $\psi \neq \theta_{CM}$ 導致 $d\Omega \neq d\Omega_{CM}$ |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 立體角換算比值 $\dfrac{d\Omega_{CM}}{d\Omega}$ 與 $\sigma'\left(\theta'\right) = \dfrac{b}{\sin\theta'}\left\lvert\dfrac{db}{d\theta'}\right\rvert$ | [第 68 集（7-3）](68-computing-differential-cross-section-continued.md)：微分散射截面之計算（續）——推導 $\frac{d\Omega_{CM}}{d\Omega}$、立體角換算公式 |
| 折合質量系散射計算流程 | 第 69–70 集（8-1、8-2）：拉塞福散射（庫侖反平方力的 $b\left(\theta'\right)$ 與微分散射截面） |

---

## 附：本集一句話總結

> **在聯心力軸對稱下，微分散射截面化為 $\sigma\left(\psi\right) = \frac{b}{\sin\psi}\left\lvert\frac{db}{d\psi}\right\rvert$（動力學全藏在 $b\left(\psi\right)$ 裡）；透過客觀粒子計數可證三個參考系的 $I$、$\sigma$、$d\sigma$ 皆相等且質心系與折合質量系 $\sigma_{CM} = \sigma'$，轉回實驗室系只需乘上立體角比值 $\frac{d\Omega_{CM}}{d\Omega}$。**

---

*筆記依據林立教授「理論力學（二）」7-2 錄影逐字稿（whisper large-v3-turbo，56:43）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§9.9 整理。*
