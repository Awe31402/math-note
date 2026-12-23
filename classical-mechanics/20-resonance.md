---
course: 理論力學（一）（中興大學物理系，林立）
episode: 20
lecture: 7-1（共振）
date: —
video: https://youtu.be/CKnAZ0kUF14
notes: 課本 `Thornton & Marion` Ch. 3 §3.6 (pp. 118–123)
---

# 第 20 集 · 7-1：共振——勢能共振與動能共振 [▶ 影片](https://youtu.be/CKnAZ0kUF14)

← 上一集：[19](19-complex-method-fourier-driving-and-average-power.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[21](21-resonance-quality-factor.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 20 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（58:41，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.6, pp. 118–123
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「共振」聽成「共認／公正／共正／共鑑」、「勢能共振」聽成「適能控制／弒能共振／性能共鑑」、「振幅」聽成「正伏／政府／證詞／震幅」、「簡諧振子」聽成「減協症子／解切正子」、「簡諧振盪型」聽成「解析震盪型／減斜震盪型」、「量綱」聽成「量鋼／量缸」、「暫態解」聽成「戰態節」、「特解」聽成「側解／特性」、「驅迫力」聽成「驅擴力／去破率」、「阻尼」聽成「祖寧／阻名／祖宏／主」、「取巧」聽成「取笑」、「$\omega_R$（resonance）」聽成「ω2／歐米伽 2」、「$\omega_{\text{KE}}$」聽成「Omega K1／OmegaTe」、「峰值」聽成「風池／風遲」、「半寬度」聽成「半参度」、「奇次數」聽成「異次數」、「$\tan^{-1}$」聽成「Arctenium」、「縱軸」聽成「中轴」、「虛數」聽成「存區數」等。26:22–27:52、42:56–47:50、51:40–53:40 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 調整外力的角頻率 $\omega$，當它等於某個特定值時，振子的振幅最大，這就是**共振**。但要先問清楚「誰的振幅最大」：看勢能，共振在 $\omega_R = \sqrt{\omega_0^2 - 2\beta^2}$；看動能，共振在 $\omega_{\text{KE}} = \omega_0$。兩者不同，全是阻尼造成的。阻尼太大時，勢能共振會消失。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 上一集的收尾](#1-上一集的收尾)
- [2. 勢能共振](#2-勢能共振)
  - [2.1 找出共振角頻率](#21-找出共振角頻率)
  - [2.2 為什麼是這個根](#22-為什麼是這個根)
  - [2.3 阻尼的角色](#23-阻尼的角色)
- [3. 動能共振](#3-動能共振)
- [4. 用一張圖整理](#4-用一張圖整理)
- [5. 勢能共振時的振幅與相位差](#5-勢能共振時的振幅與相位差)
- [6. 預告：共振的品質](#6-預告共振的品質)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 平均功率、量綱檢查、初始條件 | [▶ 00:00](https://youtu.be/CKnAZ0kUF14?t=0) | 【口頭】 |
| 勢能共振 | [▶ 07:13](https://youtu.be/CKnAZ0kUF14?t=433) | Eq. (3.63) (p. 120) |
| 動能共振 | [▶ 21:16](https://youtu.be/CKnAZ0kUF14?t=1276) | Eqs. (3.66)–(3.72) (pp. 122–123) |
| 用一張圖整理 | [▶ 27:52](https://youtu.be/CKnAZ0kUF14?t=1672) | 【口頭】 |
| 共振時的振幅與相位差 | [▶ 47:50](https://youtu.be/CKnAZ0kUF14?t=2870) | p. 119 |
| 預告品質因子 | [▶ 53:40](https://youtu.be/CKnAZ0kUF14?t=3220) | p. 121 |

> 符號對照：課堂的 $\phi$、$\omega_{\text{KE}}$，在課本是 $\delta$、$\omega_E$。課堂說的「勢能共振」，課本稱為「振幅共振（amplitude resonance）」。

---

## 1. 上一集的收尾

[▶ 00:00](https://youtu.be/CKnAZ0kUF14?t=0)

外力 $F_0\cos\omega t$ 驅迫下的穩定解是

$$
x_{\text{特}}\left(t\right) = D\left(\omega\right)\cos\left(\omega t - \phi\right), \qquad D\left(\omega\right) = \frac{F_0/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}
$$

**外力功率的一週期平均**：把 $\sin\phi$ 裡藏著的 $\beta$、$\omega_0$、$\omega$ 也寫出來，才不會誤導自己：

$$
\overline{P}_{\text{外}} = \overline{F\left(t\right)\dot{x}} = \frac{F_0^2\,\omega}{2m\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\sin\phi = \frac{F_0^2\,\omega^2\beta}{m\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2\right]}
$$

因為 $\beta > 0$，平均功率是正的。外力不斷輸入能量，補上阻尼的損失，穩定解才會穩定。

**量綱檢查**（[▶ 02:04](https://youtu.be/CKnAZ0kUF14?t=124)）：
- $\frac{F_0}{m}$ 是加速度，$\frac{\text{長度}}{\text{時間}^2}$；分母是角頻率的平方，$\frac{1}{\text{時間}^2}$。相除得到長度，正確。
- 公式裡相加減的兩項，量綱一定要相同，否則公式就是錯的。
- $\sin$、$\cos$、$\exp$、$\ln$ 括號裡的量，一定**沒有量綱**。老師請學生想想為什麼。

> 以下**不是逐字稿內容**，是依級數展開推論的：$e^u = 1 + u + \frac{u^2}{2!} + \cdots$，每一項的量綱都要相同，而第一項 $1$ 沒有量綱，所以 $u$ 也不能有。$\sin$、$\cos$ 同理。

**初始條件**（[▶ 05:09](https://youtu.be/CKnAZ0kUF14?t=309)）：$c_1$、$c_2$ 只出現在暫態解，所以初始條件只影響暫態解，**影響不到穩定解**。

---

## 2. 勢能共振

### 2.1 找出共振角頻率

[▶ 07:13](https://youtu.be/CKnAZ0kUF14?t=433)

**共振（resonance）**：$\omega_0$ 和 $\beta$ 給定，而且 $\beta$ 夠小。調整外力的 $\omega$，當 $\omega$ 等於某個特定值時，振幅最大。

要先問：**誰的振幅？** 一般說的共振是看勢能（只看穩定解）：

$$
U = \frac{1}{2}m\omega_0^2x^2 = \frac{1}{2}m\omega_0^2D^2\left(\omega\right)\cos^2\left(\omega t - \phi\right)
$$

$\cos^2$ 在 $0$ 和 $1$ 之間振盪，$\omega_0$ 固定，所以勢能的振幅最大，就是 $D^2\left(\omega\right)$ 最大。

**取巧**：不必直接對 $D$ 微分。$D^2$ 最大，就是它的**分母最小**：

$$
\left.\frac{d}{d\omega}\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2\right]\right|_{\omega=\omega_R} = -4\omega_R\left(\omega_0^2 - \omega_R^2\right) + 8\omega_R\beta^2 = 0
$$

三個根是 $\omega_R = 0$、$\pm\sqrt{\omega_0^2 - 2\beta^2}$。取正的那個：

$$
\boxed{\omega_R = \sqrt{\omega_0^2 - 2\beta^2}}
$$

根號裡面要大於零，所以**有條件**：

$$
\beta < \frac{1}{\sqrt{2}}\omega_0 \approx 0.7\,\omega_0
$$

### 2.2 為什麼是這個根

[▶ 14:57](https://youtu.be/CKnAZ0kUF14?t=897)

- 負根不要，因為 $\omega > 0$。
- $\omega = 0$ 不是極大。老師建議自己選一個 $\omega_0$ 和小於 $0.7\,\omega_0$ 的 $\beta$，把曲線畫出來，馬上就看得出來。
- 也可以看分母：$\left(\omega_0^2 - \omega^2\right)^2$ 在 $\omega = \omega_0$ 時最小，所以 $\omega_0$ 附近一定是極大，不是極小。

> 以下**不是逐字稿內容**，是用二次微分補上的驗證。分母的二次微分是 $-4\omega_0^2 + 12\omega^2 + 8\beta^2$：
> - 在 $\omega = 0$：等於 $-4\left(\omega_0^2 - 2\beta^2\right) < 0$，分母是極大，所以 $D$ 是極小。
> - 在 $\omega = \omega_R$：等於 $8\left(\omega_0^2 - 2\beta^2\right) > 0$，分母是極小，所以 $D$ 是極大。

### 2.3 阻尼的角色

[▶ 18:04](https://youtu.be/CKnAZ0kUF14?t=1084)

- **共振不在 $\omega_0$，而是略小一點**，因為分母還有 $4\omega^2\beta^2$ 這一項。
- **曲線左右不完全對稱**，也是因為這一項。阻尼越小，看起來越對稱。
- **沒有阻尼時**（$\beta = 0$），共振剛好在 $\omega_0$，但振幅是無窮大。【口頭】收音機、電視機如果完全沒有電阻，一收到想聽的節目就會爆炸，所以要感謝阻尼。
- **阻尼太大時，勢能共振消失**。這是阻尼的第四個效應：製造衰減、殺掉振盪、製造相位差、**殺掉勢能共振**。

---

## 3. 動能共振

[▶ 21:16](https://youtu.be/CKnAZ0kUF14?t=1276)

改看動能的振幅：

$$
\text{KE} = \frac{1}{2}m\dot{x}^2 = \frac{1}{2}m\omega^2D^2\left(\omega\right)\sin^2\left(\omega t - \phi\right)
$$

比勢能多了一個 $\omega^2$，所以最大值的位置不同。要找 $\omega^2D^2\left(\omega\right)$ 的極大。

**又可以取巧**：分子分母同除以 $\omega^2$，

$$
\omega^2D^2\left(\omega\right) \propto \frac{\omega^2}{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2} = \frac{1}{\left(\dfrac{\omega_0^2}{\omega} - \omega\right)^2 + 4\beta^2}
$$

$4\beta^2$ 是常數，所以平方項等於零時最大，連微分都不用：

$$
\boxed{\omega_{\text{KE}} = \omega_0}
$$

| | 勢能共振 | 動能共振 |
|---|---|---|
| 發生在 | $\omega_R = \sqrt{\omega_0^2 - 2\beta^2}$ | $\omega_{\text{KE}} = \omega_0$ |
| 對 $\beta$ 的限制 | $\beta < \frac{1}{\sqrt{2}}\omega_0$ | 沒有 |

兩個不一樣，追根究柢是因為 $\beta \ne 0$。

> 【課本補充】課本 p. 123 的說法：動能和勢能在不同的角頻率共振，是因為有阻尼的振子不是保守系統，能量一直在和驅迫機制交換，也一直傳給阻尼介質。

---

## 4. 用一張圖整理

[▶ 27:52](https://youtu.be/CKnAZ0kUF14?t=1672)

$\omega_0$ 是振子的特性，一開始就固定。

**橫軸畫 $\beta$**。$\beta$ 的量綱和 $\omega_0$ 相同，都是 $\frac{1}{\text{時間}}$，所以可以在 $\beta$ 軸上標出 $\omega_0$，並分成三區：

$$
\underbrace{0 < \beta < \omega_0}_{\text{次阻尼}} \qquad \underbrace{\beta = \omega_0}_{\text{臨界阻尼}} \qquad \underbrace{\beta > \omega_0}_{\text{過阻尼}}
$$

**縱軸畫角頻率**。只有物理意義是角頻率的量才能畫在這裡，$\beta$ 不行。圖上有三條線：

| 線 | 公式 | 存在範圍 |
|---|---|---|
| 動能共振（水平線） | $\omega_{\text{KE}} = \omega_0$ | 所有 $\beta$ |
| 次阻尼的振盪角頻率（虛線） | $\omega_1 = \sqrt{\omega_0^2 - \beta^2}$ | $\beta < \omega_0$ |
| 勢能共振（實線） | $\omega_R = \sqrt{\omega_0^2 - 2\beta^2}$ | $\beta < \frac{1}{\sqrt{2}}\omega_0$ |

三條線都從 $\beta = 0$、角頻率 $\omega_0$ 出發。

**用法**：先選定 $\beta$，畫一條鉛直線，看它和三條線的交點：

| 選定的 $\beta$ | 勢能共振 $\omega_R$ | 振盪角頻率 $\omega_1$ | 動能共振 $\omega_{\text{KE}}$ |
|---|---|---|---|
| $0.2\,\omega_0$ | 有 | 有 | $\omega_0$ |
| $0.5\,\omega_0$ | 有 | 有 | $\omega_0$ |
| $0.8\,\omega_0$ | 無 | 有 | $\omega_0$ |
| $1.2\,\omega_0$ | 無 | 無 | $\omega_0$ |

接著選外力的 $\omega$，標在縱軸上，就看得出**有沒有共振、離共振多遠**。

> 以下**不是逐字稿內容**，是用公式算出的數值：$\beta = 0.2\,\omega_0$ 時 $\omega_R \approx 0.96\,\omega_0$、$\omega_1 \approx 0.98\,\omega_0$；$\beta = 0.5\,\omega_0$ 時 $\omega_R \approx 0.71\,\omega_0$、$\omega_1 \approx 0.87\,\omega_0$；$\beta = 0.8\,\omega_0$ 時 $\omega_1 = 0.6\,\omega_0$。

---

## 5. 勢能共振時的振幅與相位差

[▶ 47:50](https://youtu.be/CKnAZ0kUF14?t=2870)

**峰值**：把 $\omega_R^2 = \omega_0^2 - 2\beta^2$ 代入 $D$，記 $A_0 = \frac{F_0}{m}$：

$$
D\left(\omega_R\right) = \frac{A_0}{\sqrt{\left(2\beta^2\right)^2 + 4\left(\omega_0^2 - 2\beta^2\right)\beta^2}} = \frac{A_0}{\sqrt{4\omega_0^2\beta^2 - 4\beta^4}} = \frac{A_0}{2\beta\sqrt{\omega_0^2 - \beta^2}}
$$

分母有 $\beta$，所以 $\beta \to 0^+$ 時峰值趨近無窮大。

**相位差**：

$$
\phi_R = \tan^{-1}\left(\frac{2\omega_R\beta}{\omega_0^2 - \omega_R^2}\right) = \tan^{-1}\left(\frac{\sqrt{\omega_0^2 - 2\beta^2}}{\beta}\right) \xrightarrow{\ \beta \to 0^+\ } \frac{\pi}{2}
$$

而且是從比 $\frac{\pi}{2}$ 小的那一邊趨近。

---

## 6. 預告：共振的品質

[▶ 53:40](https://youtu.be/CKnAZ0kUF14?t=3220)

共振也有好壞之分。$D\left(\omega\right)$ 對 $\omega$ 的曲線叫**共振曲線**，比較不同的 $\beta$：

| | $\beta$ 較小（如 $0.2\,\omega_0$） | $\beta$ 較大（如 $0.5\,\omega_0$） |
|---|---|---|
| 峰值 | 高 | 低 |
| 寬度 | 瘦 | 胖 |
| 品質 | 較好 | 較差 |

直觀上，阻尼越小，共振品質越好。這一集算出了峰值，下一集要算**半寬度**，並定義**品質因子（quality factor）**。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 穩定解振幅 | $D\left(\omega\right) = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}$ | $A_0 = \frac{F_0}{m}$ |
| 外力平均功率 | $\frac{F_0^2\omega^2\beta}{m\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2\right]}$ | 恆正，補上阻尼的損失 |
| 勢能共振 | $\omega_R = \sqrt{\omega_0^2 - 2\beta^2}$ | $D^2$ 的分母最小 |
| 勢能共振的條件 | $\beta < \frac{1}{\sqrt{2}}\omega_0$ | 根號內要大於零 |
| 動能共振 | $\omega_{\text{KE}} = \omega_0$ | $\omega^2D^2$ 分子分母同除以 $\omega^2$ |
| 共振峰值 | $D\left(\omega_R\right) = \frac{A_0}{2\beta\sqrt{\omega_0^2 - \beta^2}}$ | $\beta \to 0^+$ 時發散 |
| 共振相位差 | $\phi_R = \tan^{-1}\frac{\sqrt{\omega_0^2 - 2\beta^2}}{\beta}$ | $\beta \to 0^+$ 時趨近 $\frac{\pi}{2}$ |
| 大小順序（$\beta > 0$） | $\omega_{\text{KE}} = \omega_0 > \omega_1 > \omega_R$ | 阻尼越大差越多 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 共振曲線的峰值與胖瘦 | 第 21 集（7-2）：共振的品質因子 |
| 收音機、電視機的例子 | 第 22 集（7-3）：共振的應用 |

---

## 附：本集一句話總結

> **共振就是外力的角頻率選得剛好，讓振幅最大：勢能共振在 $\sqrt{\omega_0^2 - 2\beta^2}$，動能共振在 $\omega_0$；阻尼越小，共振峰越高越瘦，阻尼超過 $\frac{1}{\sqrt{2}}\omega_0$ 就沒有勢能共振了。**

---

*筆記依據林立教授「理論力學（一）」7-1 錄影逐字稿（whisper large-v3-turbo，58:41）、黑板影格與 `Thornton & Marion`（5th ed.）§3.6 整理。*
